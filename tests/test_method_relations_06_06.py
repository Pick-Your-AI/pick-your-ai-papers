"""Bounded checks for an invented relation exercise, not a literature validator."""
import json
import unittest
from pathlib import Path


class RelationFixtureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent / "fixtures/paper-06-06/relations.json").read_text())

    def test_edges_have_revision_scoped_evidence_and_attribution(self):
        observations = {(s["revision"], s["locator"], s["observation"]) for s in self.data["sources"]}
        for edge in self.data["relations"]:
            self.assertTrue(edge["attribution"])
            self.assertIn((edge["revision"], edge["locator"], edge["evidence"]), observations)
            if edge["kind"] == "explicit_derivation":
                self.assertEqual(edge["evidence"], "derivation")
            if edge["kind"] == "cited_inspiration":
                self.assertEqual(edge["evidence"], "inspiration")
        citation = next(e for e in self.data["relations"] if e["evidence"] == "citation")
        self.assertEqual(citation["kind"], "reviewer_inference")

    def test_claim_and_counterevidence_coexist_without_priority_winner(self):
        claim, counter = self.data["claim"], self.data["counterevidence"]
        self.assertEqual(claim["feature"], counter["feature"])
        self.assertNotEqual(claim["revision"], counter["revision"])
        self.assertEqual(claim["status"], "claimed")
        self.assertEqual(self.data["priority"], "disputed")
        observations = {(s["revision"], s["locator"], s["observation"]) for s in self.data["sources"]}
        self.assertIn((claim["revision"], claim["locator"], "novelty claim"), observations)
        self.assertIn((counter["revision"], counter["locator"], "counterevidence"), observations)
        self.assertTrue(claim["attribution"] and counter["attribution"] and claim["time_scope"])
