"""Deterministic, local-only Design Thinking draft retrieval. No network or actions."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote, urlsplit

import yaml
from jsonschema import Draft202012Validator, ValidationError

REGISTRY = "knowledge/registry/task-routing.json"
PURPOSES = "knowledge/registry/purpose-index.json"
SOURCE_AUDIT = "sources/source-snapshot-audit.json"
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
        self.purposes = snapshot.json(PURPOSES)
        self.source_audit = snapshot.json(SOURCE_AUDIT)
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
        rows = self.purposes["purposes"]
        require(self.purposes["status"] == "draft_for_review" and self.purposes["default_retrieval"] is False, "Purpose crosswalk not a draft")
        spec = s.read("SPECIFICATION.md").decode().split("## 3. Purposes and intended uses", 1)[1].split("## 4. Conceptual architecture", 1)[0]
        expected_purposes = [row.split("|")[1].strip() for row in spec.splitlines() if row.startswith("| ") and not row.startswith("| Purpose ")]
        require(len(rows) == 23 and [r["purpose"] for r in rows] == expected_purposes, "Purpose crosswalk does not match specification")
        require(all(r["expected_output"] and isinstance(r["additional_required_context"], list) and all(isinstance(key, str) and key for key in r["additional_required_context"]) and r["routes"] and len(r["routes"]) == len(set(r["routes"])) and set(r["routes"]) <= route_ids for r in rows), "Invalid purpose route")
        self.source_paths = {(r["repository"], r["revision"], r["path"]): r for r in self.source_audit["records"]}
        require(self.source_audit["status"] == "draft_review_verification_not_claim_validation" and len(self.source_paths) == self.source_audit["source_count"] == len(self.source_audit["records"]), "Source snapshot audit invalid")
        used_source_paths = set()
        locator_count = 0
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
                require(unquote(source["source_url"]) == f"https://github.com/{source['repository']}/blob/{source['revision']}/{source['path']}", "Source URL does not resolve exact pinned path")
                if source["source_id"] in inventory:
                    found = inventory[source["source_id"]]
                    require(all(source[k] == found[k] for k in ("repository", "revision", "path", "git_blob_sha")), "Inventory source mismatch")
                key = (source["repository"], source["revision"], source["path"])
                audited = self.source_paths.get(key)
                require(audited is not None and audited["git_blob_sha"] == source["git_blob_sha"], "Source absent from verified snapshot")
                used_source_paths.add(key)
                for sec in source["sections"]:
                    locator_count += 1
                    require(1 <= sec["start_line"] <= sec["end_line"] <= audited["line_count"] and sec["locator"] == f"#L{sec['start_line']}-L{sec['end_line']}", "Invalid source locator or audited line bounds")
            document = {"id": ident, "kind": "design_guide", "revision": s.revision, "uri": f"dfw://double-fw/design-thinking/{s.revision}/design_guide/{ident}", "path": path, "url": s.url(path), "metadata": meta, "registry": a, "source_map": a["source_map"], "provenance": provenance, "limitation": LIMIT, "text": content}
            self.docs[ident] = document
            used = set()
            first = next(iter(sections(content)), None)
            context = "\n".join(content.splitlines()[:first[0]-1]) if first else content
            ancestor_bodies = {}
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
                row["evidence_status"] = meta["evidence_status"]
                row["provenance_granularity"] = "document_source_map"
                row["ancestor_context"] = [ancestor_bodies[tuple(crumbs[:n])] for n in range(2, len(crumbs)) if tuple(crumbs[:n]) in ancestor_bodies]
                ancestor_bodies[tuple(crumbs)] = body
                if match:
                    original = next(p for p in provenance if p["source_id"] == "SRC-ED14")
                    exact = [sec for sec in original["sections"] if sec["heading"] == heading]
                    require(len(exact) == 1, f"Original IDSO locator not unique: {key}")
                    row["provenance_granularity"] = "exact_original_outcome_record"
                    row["source_framework"] = {"id": key, "version": meta["source_framework_version"], "status": meta["source_framework_status"], "provenance": [{**original, "sections": exact}], "original_url": original["source_url"] + exact[0]["locator"]}
                validate_schema(s, "section", row)
                require(key not in self.chunks, "Duplicate section ID")
                self.chunks[key] = row
        require(used_source_paths == set(self.source_paths) and locator_count == self.source_audit["locator_count"], "Source audit coverage or range count mismatch")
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

    def resolve(self, mode, uri):
        """Resolve one exact local revision-qualified URI; no URI normalisation or network access."""
        parsed = urlsplit(uri)
        parts = parsed.path.split("/")
        require(parsed.scheme == "dfw" and parsed.netloc == "double-fw" and not parsed.query and not parsed.fragment and len(parts) == 5 and parts[1] == "design-thinking", "Invalid local resource URI")
        require(parts[2] == self.snapshot.revision, "Resource revision unavailable in this snapshot")
        row = self.get(mode, unquote(parts[4]))
        require(row["uri"] == uri and row["kind"] == parts[3], "Resource kind or exact URI mismatch")
        return row

    def route(self, mode, query):
        require(mode in MODES, "Invalid retrieval mode")
        require(mode != "historical", "Historical mode uses exact SRC IDs or explicit search, not current task routes")
        q = query.strip().casefold()
        matches = [r for r in self.registry["routes"] if q == r["id"].casefold() or q in [a.casefold() for a in r["aliases"]]]
        if len(matches) != 1:
            return {"mode": mode, "status": "clarification_required" if matches else "no_exact_route", "options": [r["id"] for r in matches], "assets": []}
        route = matches[0]
        return {"mode": mode, "status": "draft_review_only" if mode == "review" else "no_approved_guidance", "route": {k:v for k,v in route.items() if k != "asset_ids"}, "assets": [{"id": i, "uri": self.docs[i]["uri"], "status": "draft_for_review"} for i in route["asset_ids"]] if mode == "review" else [], "limitation": LIMIT}

    def plan(self, mode, selectors, context=None):
        """Prepare a read-only review packet for explicit routes or specification purposes."""
        require(mode in MODES and mode != "historical", "Planning is not a historical retrieval function")
        require(selectors and all(isinstance(q, str) and q.strip() for q in selectors), "Supply at least one exact route or purpose")
        require(len(selectors) <= 12, "Limit planning to 12 selectors")
        context = {} if context is None else context
        require(isinstance(context, dict), "Context must be a JSON object")
        if mode == "production":
            return {"mode": mode, "status": "no_approved_guidance", "assets": [], "limitation": LIMIT, "action_permission": "none"}
        routes = {r["id"]: r for r in self.registry["routes"]}
        purpose_by = {r["purpose"].casefold(): r for r in self.purposes["purposes"]}
        chosen, requested_outputs, unresolved, purpose_required = [], [], [], []
        for selector in selectors:
            query = selector.strip().casefold()
            if query in purpose_by:
                purpose = purpose_by[query]
                chosen.extend(purpose["routes"])
                purpose_required.extend(purpose["additional_required_context"])
                requested_outputs.append({"purpose": purpose["purpose"], "expected_output": purpose["expected_output"]})
            else:
                route = self.route("review", selector)
                if route["status"] == "draft_review_only":
                    chosen.append(route["route"]["id"])
                else:
                    unresolved.append({"selector": selector, "status": route["status"], "options": route["options"]})
        if unresolved:
            return {"mode": mode, "status": "clarification_required", "unresolved": unresolved, "assets": [], "action_permission": "none", "limitation": LIMIT}
        chosen = list(dict.fromkeys(chosen))
        required = list(dict.fromkeys([key for i in chosen for key in routes[i]["required_context"]] + purpose_required))
        # Presence checks only: they cannot authenticate, establish sufficiency, or approve use.
        def present(key):
            val = context.get(key)
            return val is not None and (not isinstance(val, (str, list, dict)) or bool(val.strip() if isinstance(val, str) else val))
        missing = [key for key in required if not present(key)]
        ids = list(dict.fromkeys(asset_id for i in chosen for asset_id in routes[i]["asset_ids"]))
        return {"mode": mode, "status": "context_required" if missing else "review_plan_only",
                "revision": self.snapshot.revision, "routes": [dict(id=i, purpose=routes[i]["purpose"], boundary=routes[i]["boundary"]) for i in chosen],
                "expected_outputs": requested_outputs, "required_context": required, "missing_context": missing,
                "context_present_unverified": [key for key in required if present(key)],
                "assets": [{"id": i, "uri": self.docs[i]["uri"], "url": self.docs[i]["url"], "title": self.docs[i]["metadata"]["title"], "status": self.docs[i]["metadata"]["status"], "evidence_status": self.docs[i]["metadata"]["evidence_status"], "scope": self.docs[i]["metadata"]["scope"]} for i in ids],
                "infrastructure_references": [dict(path=p, url=self.snapshot.url(p), status="draft_for_review") for p in ("knowledge/README.md", "knowledge/schemas/README.md", "tooling/README.md")] if "knowledge_interop" in chosen else [],
                "action_permission": "none", "limitation": LIMIT + " Context presence is not verified sufficiency, applicability or authorisation; resolve missing or conflicting inputs and consult exact records before proposing action. No evidence or decision is produced."}

    def verify_source_blobs(self, root):
        """Verify exact bytes, original headings and line ranges; do not fetch or execute source."""
        root = Path(root)
        lines_by_sha = {}
        for source in self.source_paths.values():
            sha = source["git_blob_sha"]
            if sha not in lines_by_sha:
                data = (root / sha).read_bytes()
                require(git_blob(data) == sha, f"Pinned source blob mismatch: {sha}")
                lines = data.decode().split("\n")
                if lines and lines[-1] == "":
                    lines.pop()
                lines_by_sha[sha] = lines
            require(len(lines_by_sha[sha]) == source["line_count"], f"Source line count mismatch: {sha}")
        for doc in self.docs.values():
            for source in doc["provenance"]:
                lines = lines_by_sha[source["git_blob_sha"]]
                for sec in source["sections"]:
                    require(not sec["heading"] or lines[sec["start_line"]-1].strip("# ").strip() == sec["heading"].strip(), f"Source heading mismatch: {source['path']} {sec['locator']}")
        for key, row in self.chunks.items():
            if row["kind"] == "source_outcome":
                source = row["source_framework"]["provenance"][0]
                sec = source["sections"][0]
                exact = "\n".join(lines_by_sha[source["git_blob_sha"]][sec["start_line"]-1:sec["end_line"]]) + "\n"
                require(exact == row["text"], f"Original outcome record differs: {key}")
        return {"source_paths": len(self.source_paths), "unique_blobs": len(lines_by_sha), "locators": self.source_audit["locator_count"], "exact_idso_records": 20}

    def search(self, mode, query, limit):
        require(1 <= limit <= 50, "Limit must be 1–50")
        records = self.records(mode)
        identifier = query.strip()
        # Exact identifier query: never guess a nearby record, including in another mode.
        if identifier in records or re.fullmatch(r"(?:DT-\d{2}(?:--\S+)?|IDSO-\d{2}|SRC-[A-Z0-9]+)", identifier, re.IGNORECASE):
            if identifier not in records:
                return []
            row = records[identifier]
            return [{"id": identifier, "match": "exact_id", "kind": row["kind"], "url": row["url"], "uri": row["uri"], "limitation": row["limitation"]}]
        terms = set(re.findall(r"\w+", query.casefold()))
        require(terms, "Search query cannot be empty")
        matches = []
        for ident, row in records.items():
            words = set(re.findall(r"\w+", (ident + " " + row["text"]).casefold()))
            score = len(terms & words)
            if score:
                matches.append((score, ident))
        return [{"id": ident, "match": "lexical", "score": score, "kind": records[ident]["kind"], "url": records[ident]["url"], "uri": records[ident]["uri"], "limitation": records[ident]["limitation"]} for score, ident in sorted(matches, key=lambda x: (-x[0], x[1]))[:limit]]

    def build(self, mode):
        return {"revision": self.snapshot.revision, "mode": mode, "records": [self.get(mode, k) for k in sorted(self.records(mode))], "limitation": HIST_LIMIT if mode == "historical" else LIMIT}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--revision")
    parser.add_argument("--mode", choices=MODES, default="production")
    parser.add_argument("--constitution", type=Path, help="Optional hash-verified pinned upstream dependency for validate")
    parser.add_argument("--originals", type=Path, help="Optional pinned original SRC-ID.md files for byte-exact comparison")
    parser.add_argument("--source-blobs", type=Path, help="Optional directory of independently retrieved pinned raw files named by Git blob SHA for validate")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("validate")
    sub.add_parser("build")
    plan = sub.add_parser("plan")
    plan.add_argument("selectors", nargs="+")
    plan.add_argument("--context", type=Path, help="Optional local JSON object; only context-key presence is returned")
    for action in ("get", "resolve", "route", "search", "legacy"):
        p = sub.add_parser(action)
        p.add_argument("query")
        if action == "search":
            p.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    try:
        s = Snapshot(args.repo, args.revision)
        k = Knowledge(s)
        if args.action == "validate":
            result = {"status": "local_validation_passed", "revision": s.revision, "guides": len(k.docs), "sections": len(k.chunks), "historical": len(k.historical), "legacy": len(k.legacy), "production_records": len(k.records("production")), "constitution": "not_run", "purposes": len(k.purposes["purposes"]), "routes": len(k.registry["routes"]), "source_audit_paths": len(k.source_paths), "source_audit_locators": k.source_audit["locator_count"], "source_blobs": "not_run"}
            if args.constitution:
                result["constitution"] = validate_constitution(s, args.constitution)
            if args.source_blobs:
                result["source_blobs"] = k.verify_source_blobs(args.source_blobs)
            if args.originals:
                for r in k.archive:
                    require(replay(r, s.read(r["archive_path"]).decode()).encode() == (args.originals / (r["source_id"] + ".md")).read_bytes(), "Original source bytes mismatch")
                result["originals_compared"] = len(k.archive)
        elif args.action == "build":
            result = k.build(args.mode)
        elif args.action == "plan":
            context = json.loads(args.context.read_text()) if args.context else {}
            result = k.plan(args.mode, args.selectors, context)
        elif args.action == "get":
            result = k.get(args.mode, args.query)
        elif args.action == "resolve":
            result = k.resolve(args.mode, args.query)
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
