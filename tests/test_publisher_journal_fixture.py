"""Run the fictional publisher and journal metadata checks for PAPER-02.04."""

from hashlib import sha256
import json
from pathlib import Path
import unittest


EDITION = "PAPER-02.04-d29-fictional-v1"
SOURCE_KEY = "fixture:source:publisher-journal-observations"
SOURCE_SHA256 = "ec9f831a1fb45c807e93b9e00d7cb9f093ea37bcfb5e18472f9430679c3fde0e"
SOURCE = Path(__file__).parent / "fixtures/publisher-journal/observations.json"

EARLY = "fixture:record:early-online"
ISSUE = "fixture:record:issue-assignment"
CORRECTED = "fixture:record:corrected-article"
LEAD = "fixture:record:unresolved-lead"


class PublisherJournalFixtureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source_bytes = SOURCE.read_bytes()
        cls.fixture = json.loads(cls.source_bytes)
        cls.records = cls.fixture["records"]

    def test_source_is_the_pinned_fictional_edition(self):
        self.assertEqual(sha256(self.source_bytes).hexdigest(), SOURCE_SHA256)
        self.assertEqual(self.fixture["edition"], EDITION)
        self.assertEqual(self.fixture["source_key"], SOURCE_KEY)
        self.assertIs(self.fixture["synthetic"], True)
        self.assertEqual(set(self.records), {EARLY, ISSUE, CORRECTED, LEAD})

    def test_publisher_versions_keep_their_own_dated_events(self):
        expected = {
            EARLY: ("early_online", "2032-01-10"),
            ISSUE: ("issue_assignment", "2032-03-15"),
            CORRECTED: ("corrected_article", "2032-04-08"),
        }
        for record_key, (version, date) in expected.items():
            with self.subTest(record_key=record_key):
                record = self.records[record_key]
                self.assertEqual(record["publisher_version"], version)
                self.assertEqual(record["event_date"], date)

    def test_issue_assignment_and_correction_keep_explicit_lineage(self):
        early = self.records[EARLY]
        issue = self.records[ISSUE]
        corrected = self.records[CORRECTED]
        for record in (early, issue, corrected):
            self.assertEqual(record["work_key"], "fixture:work:glass-orbits")
            self.assertEqual(record["journal_key"], "fixture:journal:glass-series")
            self.assertEqual(record["publisher_key"], "fixture:publisher:glass-press")
        self.assertEqual(early["revision_key"], "fixture:revision:glass-orbits:v1")
        self.assertEqual(issue["revision_key"], early["revision_key"])
        self.assertEqual(corrected["revision_key"], "fixture:revision:glass-orbits:v2")
        self.assertIsNone(early["prior_record_key"])
        self.assertEqual(issue["prior_record_key"], EARLY)
        self.assertEqual(corrected["prior_record_key"], ISSUE)

    def test_identifiers_are_observations_for_each_version(self):
        early = self.records[EARLY]
        issue = self.records[ISSUE]
        corrected = self.records[CORRECTED]
        self.assertEqual(early["article_identifier"], "fixture:article-id:orbits")
        self.assertEqual(issue["article_identifier"], early["article_identifier"])
        self.assertIsNone(corrected["article_identifier"])
        self.assertEqual(issue["journal_identifier"], "fixture:journal-id:glass-series")
        self.assertIsNone(early["journal_identifier"])
        self.assertIsNone(corrected["journal_identifier"])

    def test_metadata_lead_keeps_unknown_identifiers_dates_and_links(self):
        lead = self.records[LEAD]
        self.assertEqual(lead["journal_key"], self.records[ISSUE]["journal_key"])
        self.assertEqual(lead["publisher_key"], self.records[ISSUE]["publisher_key"])
        for field in (
            "article_identifier",
            "journal_identifier",
            "publisher_version",
            "event_date",
            "work_key",
            "revision_key",
            "prior_record_key",
        ):
            with self.subTest(field=field):
                self.assertIsNone(lead[field])


if __name__ == "__main__":
    unittest.main()
