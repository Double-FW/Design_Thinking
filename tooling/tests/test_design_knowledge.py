"""Desk tests for isolation, exact lookup, provenance and deterministic retrieval."""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from design_knowledge import Knowledge, Snapshot, frontmatter, replay, sections, REGISTRY, ARCHIVE


class KnowledgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = Snapshot(Path(__file__).resolve().parents[2])
        cls.k = Knowledge(cls.s)

    def test_production_empty(self):
        self.assertEqual(self.k.build("production")["records"], [])
        self.assertEqual(self.k.search("production", "brand", 10), [])
        self.assertEqual(self.k.route("production", "brand")["assets"], [])

    def test_production_refuses_exact_draft(self):
        with self.assertRaises(ValueError):
            self.k.get("production", "DT-01")
        with self.assertRaises(ValueError):
            self.k.get("production", "IDSO-09")

    def test_review_structure(self):
        self.assertEqual(len(self.k.docs), 34)
        self.assertGreater(len(self.k.chunks), 300)
        self.assertTrue(all(row["metadata"]["default_retrieval"] is False for row in self.k.docs.values()))

    def test_exact_outcomes(self):
        for i in range(1,21):
            ident = f"IDSO-{i:02}"
            row = self.k.get("review", ident)
            self.assertEqual(row["source_framework"]["id"], ident)
            self.assertEqual(row["parent_id"], "DT-20")
            self.assertIn(ident, row["text"])
            self.assertTrue(row["parent_provenance"])
            self.assertIn("source_framework", row)
        with self.assertRaises(ValueError):
            self.k.get("review", "IDSO-21")

    def test_historical_separation(self):
        self.assertEqual(len(self.k.records("historical")), 26)
        self.assertTrue(all(row["kind"] == "historical_article" for row in self.k.records("historical").values()))
        for mode, ident in [("review","SRC-PD01"),("historical","DT-01"),("production","SRC-PD01"),("historical","SRC-ED02")]:
            with self.assertRaises(ValueError):
                self.k.get(mode, ident)

    def test_pointer_only(self):
        self.assertEqual(sum(row["scope"] == "routing_only" for row in self.k.legacy), 14)
        self.assertFalse(any(row["id"].startswith("SRC-") for row in self.k.records("review").values()))

    def test_ambiguous_route(self):
        r = self.k.route("review", "DESIGN")
        self.assertEqual(r["status"], "clarification_required")
        self.assertFalse(r["assets"])

    def test_unknown_route(self):
        self.assertEqual(self.k.route("review", "nonexistent invented route")["status"], "no_exact_route")

    def test_brand_route(self):
        self.assertIn("DT-10", {i["id"] for i in self.k.route("review", "brand")["assets"]})

    def test_retrieval_is_deterministic(self):
        self.assertEqual(self.k.build("review"), self.k.build("review"))
        self.assertEqual(self.k.search("review", "navigation task", 6), self.k.search("review", "navigation task", 6))
        self.assertTrue(self.k.search("review", "navigation", 6))

    def test_exact_snapshot(self):
        with self.assertRaises(ValueError):
            Snapshot(self.s.root, "0" * 40)
        with self.assertRaises(ValueError):
            self.s.read("../README.md")

    def test_archive_replay(self):
        for row in self.k.archive:
            original = replay(row, self.s.read(row["archive_path"]).decode())
            self.assertTrue(original)

    def test_tampered_archive(self):
        row = self.k.archive[0]
        with self.assertRaises(ValueError):
            replay(row, self.s.read(row["archive_path"]).decode() + "changed")

    def test_tampered_registry(self):
        from jsonschema import ValidationError
        altered = copy.deepcopy(self.k.registry)
        altered["assets"][0]["default_retrieval"] = True
        original = self.s.json
        with patch.object(self.s, "json", side_effect=lambda path: altered if path == REGISTRY else original(path)):
            with self.assertRaises(ValidationError):
                Knowledge(self.s)

    def test_tampered_guide_status(self):
        original = self.s.read
        path = self.k.registry["assets"][0]["path"]
        with patch.object(self.s, "read", side_effect=lambda p: original(p).replace(b"draft_for_review", b"approved", 1) if p == path else original(p)):
            with self.assertRaises(ValueError):
                Knowledge(self.s)

    def test_section_fenced_heading_ignored(self):
        input_text = "# Title\n## One\n```md\n## not heading\n```\n### Two\n"
        self.assertEqual([x[2] for x in sections(input_text)], ["One","Two"])

    def test_section_qualifiers(self):
        row = next(iter(self.k.chunks.values()))
        self.assertTrue(row["scope"])
        self.assertTrue(row["parent_context"])
        self.assertFalse(row["default_retrieval"])
        self.assertIn(self.s.revision, row["url"])
        self.assertIn("Draft reference only", row["limitation"])


if __name__ == "__main__":
    unittest.main()
