"""Checked fictional arithmetic and interpretation boundaries, not research evidence."""
import json
from decimal import Decimal
from pathlib import Path
import unittest


class MetricExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).parent / "fixtures/research/metric-examples/examples.json"
        cls.data = json.loads(path.read_text(encoding="utf-8"))

    def test_percentage_points_and_relative_percent(self):
        levels = self.data["levels"]
        base, candidate = map(Decimal, (levels["baseline_percent"], levels["candidate_percent"]))
        self.assertEqual(Decimal(levels["baseline_proportion"]) * 100, base)
        self.assertEqual(candidate - base, Decimal("2"))  # percentage points
        self.assertEqual((candidate - base) / base * 100, Decimal("2.5"))  # percent

    def test_macro_and_micro_are_distinct(self):
        groups = self.data["groups"]
        macro = sum(Decimal(g["correct"]) / g["total"] for g in groups) / len(groups)
        micro = Decimal(sum(g["correct"] for g in groups)) / sum(g["total"] for g in groups)
        self.assertEqual(macro, Decimal("0.7"))
        self.assertEqual(micro, Decimal("0.54"))

    def test_same_name_does_not_make_definitions_comparable(self):
        a, b = self.data["custom_metrics"]
        self.assertEqual(a["name"], b["name"])
        self.assertNotEqual(a["definition"], b["definition"])
        # The values must remain separately labeled, despite identical names and units.
        self.assertNotEqual((a["name"], a["definition"]), (b["name"], b["definition"]))

    def test_intervals_keep_kind_target_and_method(self):
        confidence, prediction = self.data["intervals"]
        self.assertEqual((confidence["lower"], confidence["upper"]), (prediction["lower"], prediction["upper"]))
        self.assertNotEqual(confidence["kind"], prediction["kind"])
        self.assertNotEqual(confidence["target"], prediction["target"])
        self.assertNotEqual(confidence["method"], prediction["method"])
        for interval in (confidence, prediction):
            self.assertLess(Decimal(interval["lower"]), Decimal(interval["upper"]))
            self.assertEqual(interval["level_percent"], 95)
            self.assertEqual(interval["unit"], "proportion")

    def test_unavailable_is_not_zero(self):
        zero, unknown = self.data["zero_observation"], self.data["unknown_observation"]
        self.assertEqual(Decimal(zero["value"]), 0)
        self.assertEqual(Decimal(zero["variance"]), 0)
        self.assertIsNone(unknown["value"])
        self.assertIsNone(unknown["variance"])
        stats = self.data["uncertainty"]["statistical"]
        self.assertIn(0, stats["seeds"])
        self.assertIsNone(stats["variance"])
        self.assertIsNone(self.data["uncertainty"]["measurement"])
        self.assertIsNone(self.data["uncertainty"]["model"])


if __name__ == "__main__":
    unittest.main()
