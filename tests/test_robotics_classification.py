"""Boundary controls for one invented source, not a general research validator."""
import copy
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).parent / "fixtures/research/robotics/control-method.json"
SOURCE = "synthetic:tabletop-sorter:v1:scenario"


def validate(case):
    """Validate the exact fictional source and the scope it actually supplies."""
    if not isinstance(case, dict):
        return ["record required"]
    errors = []
    if case.get("fictional") is not True:
        errors.append("fictional marker required")
    if (case.get("work_id"), case.get("revision_id"), case.get("manifestation_id"),
            case.get("source_reference"), case.get("source_locator")) != (
            "synthetic:tabletop-sorter", "v1", SOURCE, SOURCE, "scenario / controller"):
        errors.append("source identity mismatch")
    if case.get("taxonomy_version") != "proposed-v0.1" or case.get("axes") != {
            "domain": ["robotics"], "task": ["sorting"],
            "modality": ["simulated position", "simulated action"], "method": ["control"]}:
        errors.append("unsupported classification")
    if case.get("classification_provenance") != {
            "source_wording": "Fictional controller sorts objects using simulated position and action.",
            "locator": "scenario / controller", "attribution": "fictional author report"}:
        errors.append("classification provenance mismatch")
    if case.get("context") != {"simulator": "fictional tabletop simulator v1",
            "robot_platform": "unknown", "sensors": "simulated position",
            "interaction_budget": "20 simulated episodes"}:
        errors.append("context mismatch")
    observations = case.get("observations")
    expected = [
        {"revision_id": "v1", "kind": "simulated", "statement": "The fictional controller sorted objects in simulation.", "attribution": "fictional author report", "source_reference": SOURCE, "locator": "scenario / simulation", "conditions": "fictional tabletop simulator v1; 20 simulated episodes"},
        {"revision_id": "v1", "kind": "transfer_hypothesis", "statement": "The controller might transfer to a physical tabletop robot.", "attribution": "fictional author report", "source_reference": SOURCE, "locator": "scenario / hypothesis", "conditions": "untested; physical platform unknown"},
    ]
    if observations != expected:
        errors.append("observation scope or provenance mismatch")
    if case.get("physical_reproduction") != "unknown":
        errors.append("physical reproduction unsupported")
    return errors


class RoboticsClassificationTests(unittest.TestCase):
    def setUp(self):
        self.case = json.loads(FIXTURE.read_text())

    def test_fictional_case(self):
        self.assertEqual([], validate(self.case))

    def test_simulation_cannot_be_promoted(self):
        self.case["observations"][0]["kind"] = "physical"
        self.case["physical_reproduction"] = "reproduced"
        self.assertIn("observation scope or provenance mismatch", validate(self.case))
        self.assertIn("physical reproduction unsupported", validate(self.case))

    def test_whole_record_revision_transfer_is_rejected(self):
        self.case["revision_id"] = "v2"
        for observation in self.case["observations"]:
            observation["revision_id"] = "v2"
        self.assertIn("source identity mismatch", validate(self.case))
        self.assertIn("observation scope or provenance mismatch", validate(self.case))

    def test_split_revision_and_provenance_are_rejected(self):
        self.case["observations"][0]["revision_id"] = "v2"
        self.case["classification_provenance"].pop("source_wording")
        self.case["observations"][1].pop("conditions")
        self.assertIn("classification provenance mismatch", validate(self.case))
        self.assertIn("observation scope or provenance mismatch", validate(self.case))

    def test_missing_identity_and_unknown_cannot_be_rewritten(self):
        self.case.pop("manifestation_id")
        self.case["physical_reproduction"] = "failed"
        self.assertIn("source identity mismatch", validate(self.case))
        self.assertIn("physical reproduction unsupported", validate(self.case))

    def test_malformed_and_nonfictional_rejected(self):
        self.assertTrue(validate(None))
        self.case["fictional"] = False
        self.case["observations"] = [None]
        self.assertIn("fictional marker required", validate(self.case))
        self.assertIn("observation scope or provenance mismatch", validate(self.case))
