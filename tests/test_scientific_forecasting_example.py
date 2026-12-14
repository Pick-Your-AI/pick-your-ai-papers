"""Checks for a fictional forecasting classification and temporal boundary."""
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

    def test_future_observations_are_blocked(self):
        example = self.example
        visible = available_at_origin(example["observations"], example["forecast_origin"])
        self.assertEqual([1, 3], [row["time"] for row in visible])
        self.assertEqual("blocked", example["evaluation"]["future_observations"])
        self.assertEqual(visible, available_at_origin(example["observations"] + [{"time": 100, "value": -1}], example["forecast_origin"]))


if __name__ == "__main__":
    unittest.main()
