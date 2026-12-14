"""Fictional editorial exercise; this is not a scientific inference engine."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
METHODS = {"experiment", "observation", "survey", "case_study", "theory", "qualitative", "systematic_review"}


def toy_disposition(case):
    """Route a claim for review, never certify its validity."""
    if not case["components"] or not set(case["components"]) <= METHODS:
        raise ValueError("unknown method component")
    if case["claim"] == "causal":
        return "review_assumptions" if case["identification_reported"] else "hold_causal"
    if case["claim"] == "prediction":
        return "predictive_only"
    if case["claim"] in {"association", "description"}:
        return "descriptive_only"
    raise ValueError("unknown claim type")


class MethodClassificationTests(unittest.TestCase):
    def test_fictional_cases(self):
        data = json.loads((ROOT / "tests/fixtures/research/method-classification/cases.json").read_text())
        self.assertIs(data["fictional"], True)
        self.assertEqual(len(data["cases"]), len({case["id"] for case in data["cases"]}))
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(case["expected"], toy_disposition(case))
        by_id = {case["id"]: case for case in data["cases"]}
        self.assertIn("associated with", by_id["observed"]["text"])
        self.assertIn("caused", by_id["observed-cause"]["text"])
        self.assertEqual("descriptive_only", toy_disposition(by_id["observed"]))
        self.assertEqual("hold_causal", toy_disposition(by_id["observed-cause"]))
        mixed = by_id["mixed"]
        self.assertIn("interviews", mixed["text"])
        self.assertIn("benchmark experiment", mixed["text"])
        self.assertEqual(["qualitative", "experiment"], mixed["components"])

    def test_unknowns_are_not_silently_classified(self):
        with self.assertRaises(ValueError):
            toy_disposition({"components": ["unknown"], "claim": "description", "identification_reported": False})
        with self.assertRaises(ValueError):
            toy_disposition({"components": ["survey"], "claim": "unknown", "identification_reported": False})


if __name__ == "__main__":
    unittest.main()
