"""Check a fictional comparison boundary, not real research findings."""
import json
from pathlib import Path
import unittest


class SynthesisComparison(unittest.TestCase):
    def test_distinct_cohorts_are_visible_and_not_pooled(self):
        path = Path(__file__).parent / "fixtures/research/synthesis-comparison/cases.json"
        data = json.loads(path.read_text())
        self.assertTrue(data["synthetic"])
        rows = data["sources"]
        self.assertEqual(len(rows), 2)
        for field in ("id", "claim", "context", "endpoint"):
            self.assertEqual(len({row[field] for row in rows}), 2)
        for row in rows:
            self.assertTrue(row["limitation"])
            self.assertTrue(row["claim"].startswith("fictional:"))
        table = (Path(__file__).parents[1] / "research/evidence/systematic-synthesis.md").read_text()
        for row in rows:
            for field in ("id", "claim", "context", "endpoint", "limitation"):
                self.assertIn(row[field], table)
            self.assertIn(str(row["result"]), table)
        self.assertIsNone(data["pooling"])
        self.assertIsNone(data["ranking"])
        self.assertTrue(data["reason"])


if __name__ == "__main__":
    unittest.main()
