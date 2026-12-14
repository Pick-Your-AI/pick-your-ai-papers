"""Check fictional comparison records, not scientific claims."""
import json
from pathlib import Path
import unittest


class ComparisonExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent / "fixtures/research/comparison-examples/examples.json").read_text())
        cls.rows = {row["id"]: row for row in cls.data["comparisons"]}
        cls.ref = cls.data["reference"]

    def test_null_is_retained_without_equivalence(self):
        row = self.rows["control-null"]
        self.assertTrue(self.data["synthetic"])
        self.assertEqual((row["status"], row["outcome"]), ("reported", "null"))
        self.assertFalse(row["equivalence_supported"])

    def test_ablation_records_exact_changed_factors(self):
        for key in ("ablation-negative", "ablation-failed"):
            row = self.rows[key]
            self.assertEqual(row["reference_version"], self.ref["version"])
            changed = {k for k in self.ref["factors"] if self.ref["factors"][k] != row["factors"][k]}
            self.assertEqual(changed, set(row["changed_factors"]))
        self.assertEqual(self.rows["ablation-negative"]["outcome"], "negative")
        self.assertEqual(self.rows["ablation-failed"]["status"], "failed")
        self.assertIsNone(self.rows["ablation-failed"]["outcome"])

    def test_fairness_mismatches_remain_visible(self):
        matched = self.rows["control-null"]
        for field in ("budget_trials", "tuning", "data"):
            self.assertEqual(matched[field], self.ref[field])
        self.assertNotEqual(self.rows["unequal-budget"]["budget_trials"], self.ref["budget_trials"])
        self.assertNotEqual(self.rows["different-data"]["data"], self.ref["data"])

    def test_omissions_and_unavailable_are_not_results(self):
        for key, status in (("omitted-control", "omitted"), ("unavailable-ablation", "unavailable")):
            self.assertEqual(self.rows[key]["status"], status)
            self.assertIsNone(self.rows[key]["outcome"])
            self.assertIsNone(self.rows[key]["version"])


if __name__ == "__main__":
    unittest.main()
