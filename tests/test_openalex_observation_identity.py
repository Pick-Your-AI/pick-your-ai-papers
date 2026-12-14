"""Validate fictional observations only; this is not a source-intake contract."""
import copy
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests/fixtures/openalex_observations"
SPEC = importlib.util.spec_from_file_location("papers_research_validation", ROOT / "scripts/validate_research.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ObservationFixtureTests(unittest.TestCase):
    def setUp(self):
        self.schema = validator.load_json(FIXTURES / "schema.json")
        self.data = validator.load_json(FIXTURES / "observations.json")

    def errors(self, data):
        return validator.schema_errors(data, self.schema, "fixture")

    def test_fixture_contract_and_identity_examples(self):
        self.assertEqual(validator.schema_keywords(self.schema), [])
        self.assertEqual(self.errors(self.data), [])
        rows = self.data["observations"]
        a = [r for r in rows if r.get("work_id") == "fixture:openalex:work-a"]
        self.assertEqual([(r["edition"], r["observed_at"]) for r in a],
                         [("snapshot-1", "2042-01-03T08:00:00Z"), ("snapshot-2", "2042-02-07T12:00:00Z")])
        self.assertEqual(rows[2]["observed_at"], rows[0]["observed_at"])
        self.assertNotEqual(rows[2]["work_id"], rows[0]["work_id"])
        self.assertNotIn("work_id", rows[3])
        self.assertIsNone(rows[4]["work_id"])

    def test_rejects_nonfictional_or_unattributed_provenance(self):
        for field, value in [("type", "direct_author_evidence"), ("type", ""),
                             ("source", "openalex"), ("transformation_revision", ""),
                             ("transformation_revision", "v1"),
                             ("transformation_revision", "fixture-v1\n")]:
            with self.subTest(field=field, value=value):
                data = copy.deepcopy(self.data)
                data["observations"][0]["provenance"][field] = value
                self.assertTrue(self.errors(data))
        for field in ("type", "source", "transformation_revision"):
            data = copy.deepcopy(self.data)
            del data["observations"][0]["provenance"][field]
            self.assertTrue(self.errors(data), field)
        for marker in (False, None, "true"):
            data = copy.deepcopy(self.data)
            data["fictional"] = marker
            self.assertTrue(self.errors(data))

    def test_rejects_malformed_work_identifiers(self):
        for value in ("", "fixture:openalex:work-", "fixture:openalex:work- ",
                      "fixture:openalex:work-a ", "fixture:openalex:work-a\n", " work-a", 7):
            with self.subTest(value=value):
                data = copy.deepcopy(self.data)
                data["observations"][0]["work_id"] = value
                self.assertTrue(self.errors(data))


if __name__ == "__main__":
    unittest.main()
