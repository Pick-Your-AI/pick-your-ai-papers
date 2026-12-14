"""Boundaries of one invented speech/text case, not scientific validation."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("research_validator", ROOT / "scripts/validate_research.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class LanguageAudioFixtureTests(unittest.TestCase):
    def test_separate_axes_and_study_context(self):
        case = json.loads((ROOT / "tests/fixtures/research/language-audio/speech-text.json").read_text())
        schema = json.loads((ROOT / "schemas/study-design-fixture.schema.json").read_text())
        self.assertTrue(case["fictional"])
        self.assertEqual([], validator.schema_errors(case["study_design"], schema, "study_design"))
        self.assertEqual(["speech recognition"], case["classification"]["task"]["labels"])
        self.assertEqual(["audio"], case["classification"]["modality"]["input"])
        self.assertEqual(["text"], case["classification"]["modality"]["output"])
        self.assertEqual("unknown", case["classification"]["method"]["status"])
        self.assertEqual({"reported": ["English"], "other_languages": "unknown"}, case["evaluation_languages"])
        self.assertEqual("speech recognition", case["study_design"]["task"]["value"])
        bad = deepcopy(case["study_design"])
        bad["split"] = {"status": "unknown", "value": "none"}
        self.assertTrue(validator.schema_errors(bad, schema, "study_design"))


if __name__ == "__main__":
    unittest.main()
