"""Consistency checks for fictional examples, not scientific acceptance."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def fixture_errors(data):
    errors = []
    if data.get("fictional") is not True or not isinstance(data.get("examples"), list):
        return ["fixture must be fictional and contain examples"]
    ids = set()
    for case in data["examples"]:
        required = ("id", "domain", "task", "output", "temporal_scope", "dataset", "environment", "controls")
        if any(not isinstance(case.get(k), str) or not case[k].strip() for k in required):
            errors.append("missing field")
        if case.get("id") in ids:
            errors.append("duplicate id")
        ids.add(case.get("id"))
        modalities = case.get("input_modalities")
        if not isinstance(modalities, list) or not modalities or any(m not in {"image", "text", "video", "audio", "physical action"} for m in modalities):
            errors.append("invalid input modalities")
        evaluation = case.get("evaluation", {})
        if any(not isinstance(evaluation.get(k), str) or not evaluation[k].strip() for k in ("kind", "observation", "downstream_usefulness")):
            errors.append("missing evaluation")
        if case.get("temporal_scope") == "short clip" and "video" not in (modalities or []):
            errors.append("clip evidence needs video input")
    return errors


class VisionMultimodalTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "tests/fixtures/research/vision-multimodal/examples.json").read_text())

    def test_fixture_and_coverage(self):
        self.assertEqual([], fixture_errors(self.data))
        cases = self.data["examples"]
        self.assertTrue({"recognition", "segmentation", "geometry estimation", "multimodal grounding", "document understanding", "graphics generation", "3D generation"} <= {c["task"] for c in cases})
        self.assertTrue(any(c["domain"] == "robotics" and c["environment"] == "simulation" for c in cases))
        still = cases[0]
        self.assertEqual(["image"], still["input_modalities"])
        self.assertEqual("single still image", still["temporal_scope"])
        self.assertEqual("unknown", still["evaluation"]["downstream_usefulness"])

    def test_rejects_image_as_video_evidence_and_missing_evaluation(self):
        case = self.data["examples"][0]
        case["temporal_scope"] = "short clip"
        case["evaluation"].pop("observation")
        self.assertIn("clip evidence needs video input", fixture_errors(self.data))
        self.assertIn("missing evaluation", fixture_errors(self.data))


if __name__ == "__main__":
    unittest.main()
