"""A bounded synthetic classification and discovery example for #40."""
import json
from pathlib import Path
import unittest


class SymbolicFixtureTests(unittest.TestCase):
    def setUp(self):
        self.case = json.loads((Path(__file__).parent / "fixtures/paper-05-02/symbolic.json").read_text())

    def test_planning_discovery_without_neural_terms(self):
        case = self.case
        self.assertTrue(case["fictional"])
        self.assertIn("planning", case["classification"]["task"])
        self.assertIn("symbolic reasoning", case["classification"]["method"])
        self.assertEqual(case["classification"]["modality"], ["unknown"])
        self.assertNotIn("neural", case["description"].lower())
        self.assertNotIn("llm", case["description"].lower())
        self.assertEqual(case["method_identity"]["id"], "algorithm:fictional-planner")
        self.assertEqual(case["method_identity"]["kind"], "algorithm")
        self.assertTrue(case["method_identity"]["evidence"].startswith(case["revision"] + "#"))

    def test_classifications_have_fictional_provenance(self):
        provenance = self.case["classification_provenance"]
        self.assertEqual(provenance["taxonomy_version"], "v0.1")
        self.assertEqual(provenance["annotator"], "fictional-preparer")
        self.assertEqual(provenance["inspected_revision"], self.case["revision"])
        assertions = provenance["assertions"]
        pairs = [(a["axis"], a["label"]) for a in assertions]
        expected = [(axis, label) for axis, labels in self.case["classification"].items() for label in labels]
        self.assertCountEqual(pairs, expected)
        for assertion in assertions:
            self.assertTrue(assertion["evidence"].startswith(self.case["revision"] + "#"))
            self.assertTrue(assertion["evidence"].split("#", 1)[1])
            self.assertTrue(assertion["confidence"])
            if assertion["label"] == "unknown":
                self.assertTrue(assertion["reason"].strip())
            else:
                self.assertTrue(assertion["source_wording"].strip())

    def test_formal_and_benchmark_claims_remain_separate(self):
        claims = {claim["kind"]: claim for claim in self.case["claims"]}
        self.assertEqual(set(claims), {"formal", "benchmark"})
        self.assertNotEqual(claims["formal"]["evidence"], claims["benchmark"]["evidence"])
        for claim in claims.values():
            self.assertTrue(claim["evidence"].startswith(self.case["revision"] + "#"))


if __name__ == "__main__":
    unittest.main()
