"""Deterministic, local-only Design Thinking draft retrieval. No network or actions."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote

import yaml
from jsonschema import Draft202012Validator, ValidationError

REGISTRY = "knowledge/registry/task-routing.json"
LEGACY = "sources/legacy-routing.json"
ARCHIVE = "historical-reference/edit-register.json"
LOCK = "knowledge/schemas/constitutional-lock.json"
MODES = ("production", "review", "historical")
SHA = re.compile(r"[0-9a-f]{40}")
LIMIT = "Draft reference only; not approved guidance, applicability, evidence, conformance or permission. Consult the owning document and pinned sources."
HIST_LIMIT = "Historical article; not current guidance or participant evidence. Read original and edit register."


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


class Snapshot:
    def __init__(self, root, revision=None):
        self.root = Path(root).resolve()
        self.revision = self.git("rev-parse", "HEAD").decode().strip()
        require(SHA.fullmatch(self.revision), "No full Git commit SHA")
        require(revision is None or revision == self.revision, "Requested revision must equal checked-out HEAD")
        self.paths = set(self.git("ls-tree", "-r", "--name-only", "-z", self.revision).decode().split("\0"))

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], stderr=subprocess.PIPE)

    def read(self, path):
        require(path in self.paths and not PurePosixPath(path).is_absolute() and ".." not in PurePosixPath(path).parts, f"Unlisted snapshot path: {path}")
        return self.git("show", f"{self.revision}:{path}")

    def json(self, path):
        return json.loads(self.read(path))

    def url(self, path, start=None, end=None):
        return f"https://github.com/Double-FW/Design_Thinking/blob/{self.revision}/{quote(path)}" + (f"#L{start}-L{end}" if start else "")


def frontmatter(text):
    require(text.startswith("---\n"), "Missing frontmatter")
    parts = text.split("\n---\n", 1)
    require(len(parts) == 2, "Unclosed frontmatter")
    return yaml.safe_load(parts[0][4:])


def validate_schema(snapshot, name, value):
    Draft202012Validator(snapshot.json(f"knowledge/schemas/{name}.schema.json")).validate(value)


def replay(record, archive_text):
    """Reverse the exact ordered transformation, checking original blob."""
    text = archive_text
    for edit in reversed(record["changes"]):
        old, new = edit["original"], edit["replacement"]
        if edit.get("position") == "start":
            require(text.startswith(new), "Archive prepend mismatch")
            text = old + text[len(new):]
        else:
            require(new and text.count(new) == edit["occurrences"], "Archive replacement mismatch")
            text = text.replace(new, old, edit["occurrences"])
    require(git_blob(text.encode()) == record["original_git_blob_sha"], f"Original blob mismatch: {record['source_id']}")
    return text


def validate_constitution(snapshot, root):
    root = Path(root).resolve()
    lock = snapshot.json(LOCK)
    if (root / ".git").exists():
        require(Snapshot(root).revision == lock["revision"], "Constitution checkout revision mismatch")
    for item in lock["files"]:
        data = (root / item["path"]).read_bytes()
        require(git_blob(data) == item["git_blob_sha"] and hashlib.sha256(data).hexdigest() == item["sha256"], f"Constitution lock mismatch: {item['path']}")
    known = {obj["id"] for obj in json.loads((root / "governance/principles.json").read_text())["objects"]}
    for asset in snapshot.json(REGISTRY)["assets"]:
        require(set(asset["principle_refs"]) <= known, f"Unknown principle: {asset['asset_id']}")
    with tempfile.TemporaryDirectory() as dirname:
        temp = Path(dirname)
        for name, path in (("repository.yaml", "repository.yaml"), ("bundle.json", "knowledge/objects/metadata-only.json")):
            (temp / name).write_bytes(snapshot.read(path))
        subprocess.run([sys.executable, str(root / "scripts/check_constitution.py"), "--manifest", str(temp / "repository.yaml"), "--bundle", str(temp / "bundle.json")], check=True, capture_output=True, text=True)
    return {"revision": lock["revision"], "locked_files": len(lock["files"]), "upstream_validator": "passed", "principles": len(known)}


def slug(heading):
    return re.sub(r"[^\w-]", "", re.sub(r"\s+", "-", heading.strip().lower())) or "section"


def sections(text):
    """Markdown ATX boundaries, ignoring headings inside fenced examples."""
    stack, starts, fence = [], [], None
    lines = text.splitlines()
    for index, line in enumerate(lines):
        marker = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if marker:
            char = marker[1][0]
            if fence is None:
                fence = (char, len(marker[1]))
            elif char == fence[0] and len(marker[1]) >= fence[1]:
                fence = None
            continue
        if fence:
            continue
        match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        level, title = len(match[1]), match[2]
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack.append((level, title))
        if level >= 2:
            starts.append((index, title, [item[1] for item in stack]))
    for n, (start, heading, crumbs) in enumerate(starts):
        end = starts[n + 1][0] if n + 1 < len(starts) else len(lines)
        yield start + 1, end, heading, crumbs, "\n".join(lines[start:end]) + "\n"


class Knowledge:
    def __init__(self, snapshot):
        self.snapshot = snapshot
        self.registry = snapshot.json(REGISTRY)
        self.legacy = snapshot.json(LEGACY)["records"]
        self.archive = snapshot.json(ARCHIVE)["records"]
        self.docs, self.chunks, self.historical = {}, {}, {}
        self._load()

    def _load(self):
        s = self.snapshot
        validate_schema(s, "task-routing", self.registry)
        assets = self.registry["assets"]
        ids = {a["asset_id"] for a in assets}
        require(len(assets) == 34 and ids == {f"DT-{i:02}" for i in range(1, 35)}, "Expected exactly 34 draft IDs")
        routes = self.registry["routes"]
        route_ids = {r["id"] for r in routes}
        require(len(routes) == len(route_ids), "Duplicate route ID")
        for r in routes:
            require(set(r["asset_ids"]) <= ids, "Unknown route target")
        inventory = {r["id"]: r for r in s.json("planning/source_inventory.json")["records"]}
        for a in assets:
            ident, path = a["asset_id"], a["path"]
            require(not path.startswith(("historical-reference/", "sources/", "planning/")), "Non-guide path")
            require(set(a["route_ids"]) == {r["id"] for r in routes if ident in r["asset_ids"]}, f"Route inverse mismatch: {ident}")
            raw = s.read(path)
            content = raw.decode()
            meta = frontmatter(content)
            require(meta["asset_id"] == ident and meta["status"] == "draft_for_review" and meta["default_retrieval"] is False, f"Guide status/ID mismatch: {ident}")
            require(meta["owner"] and meta["scope"] and meta["evidence_status"] and meta["version"], "Missing scope/status/owner")
            mappings = [r for r in s.json(a["source_map"])["records"] if r["asset_id"] == ident]
            require(len(mappings) == 1 and mappings[0]["path"] == path and mappings[0]["status"] == "draft_for_review", "Missing or mismatched source map")
            provenance = mappings[0]["source_mappings"]
            require(set(meta["source_ids"]) == {r["source_id"] for r in provenance}, f"Provenance IDs mismatch {ident}")
            for source in provenance:
                require(SHA.fullmatch(source["revision"]) and SHA.fullmatch(source["git_blob_sha"]), "Unpinned source")
                if source["source_id"] in inventory:
                    found = inventory[source["source_id"]]
                    require(all(source[k] == found[k] for k in ("repository", "revision", "path", "git_blob_sha")), "Inventory source mismatch")
                for sec in source["sections"]:
                    require(1 <= sec["start_line"] <= sec["end_line"] and sec["locator"] == f"#L{sec['start_line']}-L{sec['end_line']}", "Invalid source locator")
            document = {"id": ident, "kind": "design_guide", "revision": s.revision, "uri": f"dfw://double-fw/design-thinking/{s.revision}/design_guide/{ident}", "path": path, "url": s.url(path), "metadata": meta, "registry": a, "source_map": a["source_map"], "provenance": provenance, "limitation": LIMIT, "text": content}
            self.docs[ident] = document
            used = set()
            first = next(iter(sections(content)), None)
            context = "\n".join(content.splitlines()[:first[0]-1]) if first else content
            for start, end, heading, crumbs, body in sections(content):
                match = re.match(r"\[(IDSO-\d\d)\]", heading) if ident == "DT-20" else None
                key = match[1] if match else f"{ident}--{slug(heading)}"
                base, suffix = key, 2
                while key in used:
                    key = f"{base}-{suffix}"
                    suffix += 1
                used.add(key)
                kind = "source_outcome" if match else "design_section"
                row = {"id": key, "kind": kind, "revision": s.revision, "uri": f"dfw://double-fw/design-thinking/{s.revision}/{kind}/{quote(key)}", "parent_id": ident, "path": path, "url": s.url(path, start, end), "heading": heading, "breadcrumbs": crumbs, "start_line": start, "end_line": end, "status": meta["status"], "default_retrieval": False, "scope": meta["scope"], "version": meta["version"], "source_map": a["source_map"], "limitation": LIMIT, "parent_context": context, "text": body}
                if match:
                    row["source_framework"] = {"id": key, "version": meta["source_framework_version"], "status": meta["source_framework_status"], "provenance": [p for p in provenance if p["source_id"] == "SRC-ED14"]}
                validate_schema(s, "section", row)
                require(key not in self.chunks, "Duplicate section ID")
                self.chunks[key] = row
        require({k for k in self.chunks if k.startswith("IDSO-")} == {f"IDSO-{i:02}" for i in range(1,21)}, "Missing exact IDSO record")
        require(len(self.legacy) == 40 and len({r["id"] for r in self.legacy}) == 40, "Expected 40 legacy routes")
        require(len(self.archive) == 26 and len({r["source_id"] for r in self.archive}) == 26, "Expected 26 unique archives")
        by_legacy = {r["id"]: r for r in self.legacy}
        for r in self.legacy:
            require(r["scope"] in {"routing_only", "historical_reference"} and (r["scope"] != "routing_only" or r["archive_path"] is None), "Invalid legacy record scope")
            require(r["default_retrieval"] is False and r["cutover_status"] == "not_approved_not_migrated" and set(r["proposed_asset_ids"]) <= ids, "Invalid legacy scope or cutover")
            require(all(r[k] == inventory[r["id"]][k] for k in ("repository","revision","path","git_blob_sha")), "Legacy source changed")
        for r in self.archive:
            ident, path = r["source_id"], r["archive_path"]
            lr = by_legacy[ident]
            require(lr["archive_path"] == path and lr["scope"] == "historical_reference" and lr["git_blob_sha"] == r["original_git_blob_sha"], "Archive route mismatch")
            data = s.read(path)
            require(git_blob(data) == r["archive_git_blob_sha"] and r["default_retrieval"] is False, "Archive blob or status mismatch")
            content = data.decode()
            m = frontmatter(content)
            require(m["historical_reference"] is True and m["default_retrieval"] is False, "Archive wrapper mismatch")
            replay(r, content)
            self.historical[ident] = {"id": ident, "kind": "historical_article", "revision": s.revision, "uri": f"dfw://double-fw/design-thinking/{s.revision}/historical_article/{ident}", "path": path, "url": s.url(path), "provenance": r, "limitation": HIST_LIMIT, "text": content}
        require({r["id"] for r in self.legacy if r["scope"] == "historical_reference"} == set(self.historical), "Legacy coverage mismatch")
        require(s.json("knowledge/objects/metadata-only.json") == {"objects": []}, "No approved constitutional objects in this release")

    def records(self, mode):
        require(mode in MODES, "Invalid retrieval mode")
        if mode == "production":
            return {}
        if mode == "historical":
            return self.historical
        return {**self.docs, **self.chunks}

    def get(self, mode, ident):
        result = self.records(mode).get(ident)
        require(result is not None, f"ID unavailable in {mode} mode: {ident}")
        if result.get("parent_id"):
            return {**result, "parent_provenance": self.docs[result["parent_id"]]["provenance"]}
        return result

    def route(self, mode, query):
        require(mode in MODES, "Invalid retrieval mode")
        require(mode != "historical", "Historical mode uses exact SRC IDs or explicit search, not current task routes")
        q = query.strip().casefold()
        matches = [r for r in self.registry["routes"] if q == r["id"].casefold() or q in [a.casefold() for a in r["aliases"]]]
        if len(matches) != 1:
            return {"mode": mode, "status": "clarification_required" if matches else "no_exact_route", "options": [r["id"] for r in matches], "assets": []}
        route = matches[0]
        return {"mode": mode, "status": "draft_review_only" if mode == "review" else "no_approved_guidance", "route": {k:v for k,v in route.items() if k != "asset_ids"}, "assets": [{"id": i, "uri": self.docs[i]["uri"], "status": "draft_for_review"} for i in route["asset_ids"]] if mode == "review" else [], "limitation": LIMIT}

    def search(self, mode, query, limit):
        require(1 <= limit <= 50, "Limit must be 1–50")
        terms = set(re.findall(r"\w+", query.casefold()))
        require(terms, "Search query cannot be empty")
        matches = []
        for ident, row in self.records(mode).items():
            words = set(re.findall(r"\w+", (ident + " " + row["text"]).casefold()))
            score = len(terms & words)
            if score:
                matches.append((score, ident))
        return [{"id": ident, "score": score, "kind": self.records(mode)[ident]["kind"], "url": self.records(mode)[ident]["url"], "uri": self.records(mode)[ident]["uri"], "limitation": self.records(mode)[ident]["limitation"]} for score, ident in sorted(matches, key=lambda x: (-x[0], x[1]))[:limit]]

    def build(self, mode):
        return {"revision": self.snapshot.revision, "mode": mode, "records": [self.get(mode, k) for k in sorted(self.records(mode))], "limitation": HIST_LIMIT if mode == "historical" else LIMIT}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--revision")
    parser.add_argument("--mode", choices=MODES, default="production")
    parser.add_argument("--constitution", type=Path, help="Optional hash-verified pinned upstream dependency for validate")
    parser.add_argument("--originals", type=Path, help="Optional pinned original SRC-ID.md files for byte-exact comparison")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("validate")
    sub.add_parser("build")
    for action in ("get", "route", "search", "legacy"):
        p = sub.add_parser(action)
        p.add_argument("query")
        if action == "search":
            p.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    try:
        s = Snapshot(args.repo, args.revision)
        k = Knowledge(s)
        if args.action == "validate":
            result = {"status": "local_validation_passed", "revision": s.revision, "guides": len(k.docs), "sections": len(k.chunks), "historical": len(k.historical), "legacy": len(k.legacy), "production_records": len(k.records("production")), "constitution": "not_run"}
            if args.constitution:
                result["constitution"] = validate_constitution(s, args.constitution)
            if args.originals:
                for r in k.archive:
                    require(replay(r, s.read(r["archive_path"]).decode()).encode() == (args.originals / (r["source_id"] + ".md")).read_bytes(), "Original source bytes mismatch")
                result["originals_compared"] = len(k.archive)
        elif args.action == "build":
            result = k.build(args.mode)
        elif args.action == "get":
            result = k.get(args.mode, args.query)
        elif args.action == "route":
            result = k.route(args.mode, args.query)
        elif args.action == "search":
            result = k.search(args.mode, args.query, args.limit)
        else:
            result = next((r for r in k.legacy if r["id"] == args.query), None)
            require(result is not None, "Unknown legacy source ID")
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError, ValidationError) as exc:
        print(f"Validation/retrieval refused: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
