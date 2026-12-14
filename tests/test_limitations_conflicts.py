"""Check the fictional limitation and contradiction exercise."""
import json
from pathlib import Path
import unittest


class LimitationsConflicts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).parent / "fixtures/research/limitations-conflicts/case.json"
        cls.data = json.loads(path.read_text())
        cls.rows = {row["id"]: row for row in cls.data["observations"]}

    def test_conflict_retains_both_exact_versions_in_same_context(self):
        claim = self.data["claim"]
        self.assertTrue(self.data["synthetic"])
        comparable = [r for r in self.rows.values() if r["setting"] == claim["setting"]
                      and r["outcome"] == claim["outcome"] and r["result"] is not None]
        self.assertEqual({(r["version"], r["result"]) for r in comparable},
                         {("v1", "support"), ("v2", "negative")})
        self.assertEqual(claim["assessment"], "disputed")
        self.assertNotEqual(self.rows["fixture:obs-3"]["setting"], claim["setting"])

    def test_limitations_have_distinct_origins_and_evidence(self):
        limitations = {r["kind"]: r for r in self.data["limitations"]}
        self.assertEqual(set(limitations), {"author-listed", "reviewer-observed"})
        for row in limitations.values():
            self.assertIn(row["basis"], self.rows)
        self.assertEqual(self.rows[limitations["reviewer-observed"]["basis"]]["protocol"], "unknown")

    def test_unknown_is_not_negative_or_failed_reproduction(self):
        self.assertIsNone(self.rows["fixture:obs-4"]["result"])
        self.assertEqual(self.rows["fixture:obs-2"]["result"], "negative")
        self.assertEqual(self.rows["fixture:obs-2"]["protocol"], "unknown")
        self.assertEqual(self.data["reproduction"], "not_attempted")


if __name__ == "__main__":
    unittest.main()
