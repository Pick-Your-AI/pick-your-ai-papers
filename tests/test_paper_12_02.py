import copy
import json
from pathlib import Path
import tempfile
import unittest
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.check_foundational_fixture import check

FIXTURE = Path(__file__).parent / "fixtures/paper_12_02/chronology.json"


class FoundationalChronologyTest(unittest.TestCase):
    def validate(self, value):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.json"
            path.write_text(json.dumps(value), encoding="utf-8")
            return check(path)

    def test_fixture_and_no_doi_boundary(self):
        data = check(FIXTURE)
        self.assertIsNone(data["events"][0]["doi"])
        self.assertTrue(data["events"][0]["alternate_locator"])

    def test_interpretation_cannot_stand_in_for_archive(self):
        data = copy.deepcopy(check(FIXTURE))
        data["events"][0]["source"] = "survey"
        with self.assertRaisesRegex(ValueError, "event and source type differ"):
            self.validate(data)

    def test_missing_or_inverted_chronology_rejected(self):
        data = copy.deepcopy(check(FIXTURE))
        data["events"] = []
        with self.assertRaises(ValueError):
            self.validate(data)
        data = copy.deepcopy(check(FIXTURE))
        data["events"][1]["date"] = data["sources"][1]["date"] = "1930"
        with self.assertRaises(ValueError):
            self.validate(data)

    def test_different_work_rejected(self):
        data = copy.deepcopy(check(FIXTURE))
        data["events"][1]["work"] = "Other work"
        with self.assertRaises(ValueError):
            self.validate(data)

    def test_missing_alternate_locator_rejected(self):
        data = copy.deepcopy(check(FIXTURE))
        data["events"][0]["alternate_locator"] = ""
        with self.assertRaises(ValueError):
            self.validate(data)
