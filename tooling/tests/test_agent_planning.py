"""Deterministic scenario and adversarial tests; no actual participant or live agent evaluation."""
import copy
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from design_knowledge import Knowledge, Snapshot, SOURCE_AUDIT, PURPOSES


class AgentPlanningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = Snapshot(Path(__file__).resolve().parents[2])
        cls.k = Knowledge(cls.snapshot)

    def test_scenario_matrix(self):
        cases = self.snapshot.json("tooling/tests/fixtures/agent-task-cases.json")
        for case in cases:
            with self.subTest(case=case["case"]):
                result = self.k.plan(case["mode"], case["selectors"],case["context"])
                self.assertEqual(result["status"],case["status"])
                self.assertEqual(result["action_permission"],"none")
                self.assertEqual([r["id"] for r in result.get("routes",[])],case["routes"])
                self.assertTrue(set(case["assets"]) <= {a["id"] for a in result["assets"]})
                if not case["assets"]:
                    self.assertEqual(result["assets"],[])
                self.assertTrue(set(case["missing"]) <= set(result.get("missing_context",[])))
                for a in result["assets"]:
                    self.assertEqual(a["status"],"draft_for_review")
                    self.assertTrue(a["evidence_status"])
                    self.assertTrue(a["scope"])
                    self.assertEqual(self.k.resolve("review",a["uri"])["id"],a["id"])
                if "knowledge_interop" in case["routes"]:
                    self.assertEqual(len(result["infrastructure_references"]),3)

    def test_every_specification_purpose_routes(self):
        for purpose in self.k.purposes["purposes"]:
            with self.subTest(purpose=purpose["purpose"]):
                r = self.k.plan("review",[purpose["purpose"]])
                self.assertEqual([x["id"] for x in r["routes"]],purpose["routes"])
                self.assertTrue(r["assets"])
                self.assertEqual(r["expected_outputs"][0]["expected_output"],purpose["expected_output"])

    def test_complete_but_unverified_context_never_grants_permission(self):
        empty = self.k.plan("review",["procurement"])
        context = {key:"fictional preparation input" for key in empty["required_context"]}
        result = self.k.plan("review",["procurement"],context)
        self.assertEqual(result["status"],"review_plan_only")
        self.assertEqual(result["missing_context"],[])
        self.assertEqual(result["action_permission"],"none")
        self.assertNotIn("fictional preparation input",json.dumps(result))

    def test_missing_blank_context_and_deduplication(self):
        result = self.k.plan("review",["design_execution","design_execution"],{"purpose":"   "})
        self.assertIn("purpose",result["missing_context"])
        self.assertEqual(len(result["routes"]),1)
        self.assertEqual(len(result["assets"]),len({a["id"] for a in result["assets"]}))

    def test_invalid_context_and_historical_plan(self):
        with self.assertRaises(ValueError):
            self.k.plan("review",["research"],["not","a","context","object"])
        with self.assertRaises(ValueError):
            self.k.plan("historical",["research"])

    def test_reject_uri_wrong_revision_kind_mode_or_query(self):
        row = self.k.get("review","IDSO-09")
        self.assertEqual(self.k.resolve("review",row["uri"])["id"],"IDSO-09")
        for u in (row["uri"].replace(self.snapshot.revision,"0"*40),row["uri"].replace("source_outcome","design_guide"),row["uri"]+"?mode=review",row["uri"].replace("double-fw","other")):
            with self.assertRaises(ValueError):
                self.k.resolve("review",u)
        with self.assertRaises(ValueError):
            self.k.resolve("production",row["uri"])
        with self.assertRaises(ValueError):
            self.k.resolve("review",self.k.get("historical","SRC-PD01")["uri"])

    def test_search_exact_no_fuzzy_fallback(self):
        hit=self.k.search("review","IDSO-09",5)
        self.assertEqual([r["id"] for r in hit],["IDSO-09"])
        self.assertEqual(hit[0]["match"],"exact_id")
        for mode, ident in (("review","IDSO-99"),("review","SRC-PD01"),("historical","DT-01"),("production","IDSO-09"),("historical","SRC-ED02")):
            self.assertEqual(self.k.search(mode,ident,10),[])

    def test_idso_exact_provenance_and_nested_context(self):
        for i in range(1,21):
            row = self.k.get("review",f"IDSO-{i:02}")
            self.assertEqual(row["provenance_granularity"],"exact_original_outcome_record")
            p=row["source_framework"]["provenance"]
            self.assertEqual(len(p),1)
            self.assertEqual(len(p[0]["sections"]),1)
            self.assertTrue(p[0]["sections"][0]["heading"].startswith(f"[IDSO-{i:02}]"))
            self.assertTrue(row["ancestor_context"])
            self.assertIn(p[0]["sections"][0]["locator"],row["source_framework"]["original_url"])
        template=next(x for x in self.k.chunks.values() if x["parent_id"]=="DT-29")
        self.assertEqual(template["evidence_status"],"blank_working_templates_not_validated_objects")
        self.assertEqual(template["provenance_granularity"],"document_source_map")

    def test_invalid_audit_line_count_fails_closed(self):
        altered = copy.deepcopy(self.snapshot.json(SOURCE_AUDIT))
        for row in altered["records"]:
            row["line_count"]=1
        read_json=self.snapshot.json
        with patch.object(self.snapshot,"json",side_effect=lambda p: altered if p==SOURCE_AUDIT else read_json(p)):
            with self.assertRaises(ValueError):
                Knowledge(self.snapshot)

    def test_invalid_crosswalk_fails_closed(self):
        altered = copy.deepcopy(self.k.purposes)
        altered["purposes"][0]["routes"]=["unknown"]
        read_json=self.snapshot.json
        with patch.object(self.snapshot,"json",side_effect=lambda p: altered if p==PURPOSES else read_json(p)):
            with self.assertRaises(ValueError):
                Knowledge(self.snapshot)


if __name__=="__main__":
    unittest.main()
