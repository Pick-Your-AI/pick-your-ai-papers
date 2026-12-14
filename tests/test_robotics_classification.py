"""Boundary controls for an invented robotics classification, not a real result."""
import copy
import json
from pathlib import Path
import unittest


FIXTURE = Path(__file__).parent / "fixtures/research/robotics/control-method.json"


def validate(case):
    errors = []
    if case.get("fictional") is not True:
        errors.append("fictional marker required")
    if not all(case.get(k) for k in ("work_id", "revision_id", "source_locator", "taxonomy_version")):
        errors.append("source identity required")
    axes = case.get("axes", {})
    if axes != {"domain": ["robotics"], "task": ["sorting"],
                "modality": ["physical action"], "method": ["control"]}:
        errors.append("unsupported classification")
    if any(not case.get("context", {}).get(k) for k in
           ("simulator", "robot_platform", "sensors", "interaction_budget")):
        errors.append("context required")
    observations = case.get("observations", [])
    if any(o.get("revision_id") != case.get("revision_id") for o in observations):
        errors.append("revision mismatch")
    # The fixture source supplies only these two statements. A changed kind or
    # text cannot turn a simulated statement into an observed hardware trial.
    expected = [("simulated", "The fictional controller sorted objects in simulation."),
                ("transfer_hypothesis", "The controller might transfer to a physical tabletop robot.")]
    if [(o.get("kind"), o.get("statement")) for o in observations] != expected:
        errors.append("source scope mismatch")
    if case.get("physical_reproduction") != "unknown":
        errors.append("physical reproduction unsupported")
    return errors


class RoboticsClassificationTests(unittest.TestCase):
    def setUp(self):
        self.case = json.loads(FIXTURE.read_text())

    def test_fictional_case(self):
        self.assertEqual([], validate(self.case))

    def test_simulation_cannot_be_promoted(self):
        case = copy.deepcopy(self.case)
        case["observations"][0]["kind"] = "physical"
        case["physical_reproduction"] = "reproduced"
        self.assertIn("source scope mismatch", validate(case))
        self.assertIn("physical reproduction unsupported", validate(case))

    def test_revision_and_axes_do_not_transfer(self):
        case = copy.deepcopy(self.case)
        case["revision_id"] = "v2"
        case["axes"]["method"] = ["reinforcement learning"]
        self.assertIn("revision mismatch", validate(case))
        self.assertIn("unsupported classification", validate(case))
