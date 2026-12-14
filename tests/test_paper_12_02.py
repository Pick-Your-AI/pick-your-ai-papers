import copy
import json
from pathlib import Path
import tempfile
import unittest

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
        with self.assertRaises(ValueError):
            self.validate(data)

    def test_missing_alternate_locator_rejected(self):
        data = copy.deepcopy(check(FIXTURE))
        data["events"][0]["alternate_locator"] = ""
        with self.assertRaises(ValueError):
            self.validate(data)
