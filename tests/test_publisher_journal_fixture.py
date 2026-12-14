"""Behavioral controls for fictional publisher access observations."""

from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import unittest

SOURCE = Path(__file__).parent / "fixtures/publisher-journal/observations.json"
LEAD = "fixture:record:unresolved-lead"
UNKNOWN_FIELDS = ("publisher_version", "event_date", "work_key", "revision_key",
                  "prior_record_key", "article_identifier", "journal_identifier")


def validate_inaccessible_lead(record):
    """Reject a lead without a bounded, explicitly fictional access observation."""
    access = record.get("access_observation")
    if not isinstance(access, dict) or access.get("outcome") != "inaccessible":
        raise ValueError("inaccessible access outcome required")
    for field in ("observed_on", "channel", "evidence_key", "reason"):
        if not isinstance(access.get(field), str) or not access[field].strip():
            raise ValueError(f"access {field} required")
    try:
        date.fromisoformat(access["observed_on"])
    except ValueError as exc:
        raise ValueError("access observed_on must be an ISO date") from exc
    if access["channel"] != "fictional_landing_page" or not access["evidence_key"].startswith("fixture:access-observation:"):
        raise ValueError("access provenance must be fictional")
    for field in UNKNOWN_FIELDS:
        if field not in record or record[field] is not None:
            raise ValueError(f"{field} must remain explicitly unknown")


class PublisherJournalFixtureTest(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads(SOURCE.read_text())
        self.lead = self.fixture["records"][LEAD]

    def test_inaccessible_lead_has_access_provenance(self):
        self.assertIs(self.fixture["synthetic"], True)
        validate_inaccessible_lead(self.lead)

    def test_missing_or_invalid_access_provenance_is_rejected(self):
        for field in ("outcome", "observed_on", "channel", "evidence_key", "reason"):
            with self.subTest(field=field):
                lead = deepcopy(self.lead)
                del lead["access_observation"][field]
                with self.assertRaises(ValueError):
                    validate_inaccessible_lead(lead)
        for field, value in (("observed_on", "not-a-date"), ("outcome", "accessible"),
                             ("channel", "real"), ("evidence_key", "real")):
            with self.subTest(field=field, value=value):
                lead = deepcopy(self.lead)
                lead["access_observation"][field] = value
                with self.assertRaises(ValueError):
                    validate_inaccessible_lead(lead)
        lead = deepcopy(self.lead)
        del lead["access_observation"]
        with self.assertRaises(ValueError):
            validate_inaccessible_lead(lead)

    def test_unknown_fields_cannot_be_filled_or_omitted(self):
        for field in UNKNOWN_FIELDS:
            for value in ("invented", ...):
                with self.subTest(field=field, value=value):
                    lead = deepcopy(self.lead)
                    if value is ...:
                        del lead[field]
                    else:
                        lead[field] = value
                    with self.assertRaises(ValueError):
                        validate_inaccessible_lead(lead)


if __name__ == "__main__":
    unittest.main()
