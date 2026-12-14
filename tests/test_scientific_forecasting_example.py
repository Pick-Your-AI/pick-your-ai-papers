"""Checks for a fictional forecasting classification and temporal boundary."""
import copy
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def available_at_origin(observations, origin):
    """The toy feature boundary excludes observations after the forecast origin."""
    return [observation for observation in observations if observation["time"] <= origin]


class ScientificForecastingExampleTests(unittest.TestCase):
    def setUp(self):
        self.example = json.loads((ROOT / "tests/fixtures/research/scientific-forecasting/forecast.json").read_text())

    def test_classification_and_uncertainty_are_separate(self):
        example = self.example
        self.assertIs(example["fictional"], True)
        self.assertEqual(["prediction"], example["classification"]["task"]["labels"])
        for axis in ("domain", "modality", "method"):
            self.assertEqual([], example["classification"][axis]["labels"])
            self.assertTrue(example["classification"][axis]["unknown"])
        self.assertTrue(example["uncertainty"]["classification"])
        self.assertTrue(example["uncertainty"]["evaluation"])
        self.assertEqual("unknown", example["unit"])

    def assert_study_context(self, example):
        self.assertIs(example["fictional"], True)
        self.assertEqual("unknown", example["unit"])
        self.assertEqual("simulation", example["evaluation"]["environment"])
        self.assertEqual("chronological", example["evaluation"]["split"])
        self.assertIsNone(example["classification"]["task"]["unknown"])
        self.assertTrue(any(row["time"] > example["forecast_origin"] for row in example["observations"]))

    def test_study_context_and_negative_cases(self):
        self.assert_study_context(self.example)
        mutations = (
            ("fictional", False), ("unit", 0),
            ("environment", "real_world"), ("split", "random"),
            ("task_unknown", "unresolved"), ("future_row", None),
        )
        for field, value in mutations:
            with self.subTest(field=field):
                example = copy.deepcopy(self.example)
                if field in ("environment", "split"):
                    example["evaluation"][field] = value
                elif field == "task_unknown":
                    example["classification"]["task"]["unknown"] = value
                elif field == "future_row":
                    example["observations"] = [row for row in example["observations"] if row["time"] <= example["forecast_origin"]]
                else:
                    example[field] = value
                with self.assertRaises(AssertionError):
                    self.assert_study_context(example)

    def test_future_observations_are_blocked(self):
        example = self.example
        visible = available_at_origin(example["observations"], example["forecast_origin"])
        self.assertEqual([1, 3], [row["time"] for row in visible])
        self.assertEqual("blocked", example["evaluation"]["future_observations"])
        self.assertEqual(visible, available_at_origin(example["observations"] + [{"time": 100, "value": -1}], example["forecast_origin"]))


if __name__ == "__main__":
    unittest.main()
