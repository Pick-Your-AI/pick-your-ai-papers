"""Fictional study-context shape and deliberately narrow transfer controls."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

import importlib.util

SPEC = importlib.util.spec_from_file_location("research_validator", Path(__file__).resolve().parents[1] / "scripts/validate_research.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

ROOT = Path(__file__).resolve().parents[1]


def toy_transfer(observed, target):
    """Only exact, reported fixture scope can pass; this does not prove support."""
    for key in ("population", "time_window", "distribution"):
        field = observed[key]
        if field["status"] != "reported" or field["value"] != target[key]:
            return "unsupported"
    return "scope_match_only"


class StudyDesignTests(unittest.TestCase):
    def setUp(self):
        self.schema = json.loads((ROOT / "schemas/study-design-fixture.schema.json").read_text())
        self.context = json.loads((ROOT / "tests/fixtures/research/study-design/context.json").read_text())
        self.ledger = json.loads((ROOT / "tests/fixtures/research/claim-attribution/observations.json").read_text())

    def test_fixture_and_reference(self):
        self.assertEqual([], validator.schema_keywords(self.schema))
        self.assertEqual([], validator.schema_errors(self.context, self.schema, "context"))
        self.assertEqual(self.context["claim_ref"], {k: self.ledger[k] for k in self.context["claim_ref"]})
        self.assertEqual("unresolved", self.ledger["qualification"]["claim_support"])
        non_fictional = deepcopy(self.context)
        non_fictional["fictional"] = False
        self.assertTrue(validator.schema_errors(non_fictional, self.schema, "context"))
        bad = deepcopy(self.context)
        bad["split"] = {"status": "unknown", "value": "none"}
        self.assertTrue(validator.schema_errors(bad, self.schema, "context"))

    def test_transfer_boundaries(self):
        self.assertEqual("unsupported", toy_transfer(self.context["observed_scope"],
                         {"population": "new cohort", "time_window": "later", "distribution": "shifted"}))
        scope = {k: {"status": "reported", "value": v} for k, v in
                 {"population": "cohort A", "time_window": "window 1", "distribution": "trace A"}.items()}
        target = {k: v["value"] for k, v in scope.items()}
        self.assertEqual("scope_match_only", toy_transfer(scope, target))
        for key, value in (("population", "cohort B"), ("time_window", "window 2"), ("distribution", "trace B")):
            with self.subTest(key=key):
                self.assertEqual("unsupported", toy_transfer(scope, {**target, key: value}))

    def test_unknown_transfer_dimensions_independently(self):
        cases = json.loads((ROOT / "tests/fixtures/research/study-design/unknown-transfer-cases.json").read_text())
        for case in cases:
            with self.subTest(case=case["name"]):
                self.assertEqual("unsupported", toy_transfer(case["observed"], case["target"]))


if __name__ == "__main__":
    unittest.main()
