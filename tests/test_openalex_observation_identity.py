"""Fictional observation identity controls; no source access or corpus intake."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).parent / "fixtures/openalex_observations/observations.json"


def group_observations(rows):
    """Group only exact, nonempty fixture work IDs; retain every unresolved row."""
    grouped, unresolved = {}, []
    for row in rows:
        work_id = row.get("work_id")
        if not isinstance(work_id, str) or not work_id.startswith("fixture:openalex:work-") or not work_id.removeprefix("fixture:openalex:work-"):
            unresolved.append(row)
        else:
            grouped.setdefault(work_id, []).append(row)
    return grouped, unresolved


class ObservationIdentityTests(unittest.TestCase):
    def setUp(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertIs(data["fictional"], True)
        self.rows = data["observations"]

    def test_exact_id_preserves_editions_and_observation_times(self):
        grouped, _ = group_observations(self.rows)
        self.assertEqual([(r["edition"], r["observed_at"]) for r in grouped["fixture:openalex:work-a"]],
                         [("snapshot-1", "2042-01-03T08:00:00Z"), ("snapshot-2", "2042-02-07T12:00:00Z")])
        self.assertEqual([r["row"] for r in grouped["fixture:openalex:work-b"]], ["three"])

    def test_missing_null_and_invalid_ids_remain_distinct_unresolved_rows(self):
        invalid = [dict(self.rows[0], row="bad-" + str(i), work_id=value) for i, value in enumerate(["", "fixture:openalex:work-", " work-a", 7])]
        grouped, unresolved = group_observations(self.rows + invalid)
        self.assertEqual([r["row"] for r in unresolved], ["missing", "null", "bad-0", "bad-1", "bad-2", "bad-3"])
        self.assertNotIn("work_id", unresolved[0])
        self.assertIsNone(unresolved[1]["work_id"])
        self.assertEqual(len(grouped), 2)

    def test_typed_provenance_survives_json_and_grouping(self):
        rows = json.loads(json.dumps(self.rows))
        grouped, unresolved = group_observations(rows)
        self.assertEqual(grouped["fixture:openalex:work-a"][0]["provenance"], {"type": "provider_inference", "source": "fictional-openalex", "transformation_revision": "fixture-v1"})
        self.assertEqual([r["provenance"]["type"] for r in unresolved], ["unknown", "unknown"])
        self.assertNotIn("direct_author_evidence", {r["provenance"]["type"] for r in rows})


if __name__ == "__main__":
    unittest.main()
