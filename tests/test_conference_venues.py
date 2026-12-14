"""Boundary checks for fictional venue examples; not a real intake validator."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).parent / 'fixtures/conference_venues/synthetic.json'


class ConferenceVenueExamples(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding='utf-8'))
        self.records = {record['id']: record for record in self.data['records']}

    def test_edition_and_container_are_distinct(self):
        edition = self.data['edition']
        self.assertTrue(self.data['synthetic'])
        self.assertNotEqual(edition['event_id'], edition['edition_id'])
        container = self.data['proceedings']
        self.assertNotEqual(edition['edition_id'], container['container_id'])
        self.assertEqual((edition['event_year'], container['publication_year']), (2024, 2025))
        self.assertEqual(container['proceedings_identifiers'][0]['namespace'], 'example')
        for record in self.records.values():
            self.assertEqual(record['edition_id'], edition['edition_id'])
            if record['id'] in ('demo', 'challenge'):
                self.assertEqual(record['proceedings_container_id'], container['container_id'])
            else:
                self.assertIsNone(record['proceedings_container_id'])

    def test_track_and_status_are_independent(self):
        self.assertEqual({r['track_kind'] for r in self.records.values()},
                         {'main', 'workshop', 'demonstration', 'challenge'})
        for name in ('submission', 'withdrawn'):
            self.assertTrue(self.records[name]['anonymous'])
            self.assertEqual(self.records[name]['acceptance_status'], 'unknown')
            self.assertEqual(self.records[name]['presentation_status'], 'unknown')
        self.assertEqual(self.records['submission']['submission_status'], 'submitted')
        self.assertEqual(self.records['withdrawn']['submission_status'], 'withdrawn')
        self.assertEqual(self.records['demo']['submission_status'], 'unknown')
        self.assertEqual(tuple(self.records['challenge'][key] for key in
                               ('submission_status', 'acceptance_status', 'presentation_status')),
                         ('unknown', 'unknown', 'presented'))
        self.assertEqual(self.records['demo']['acceptance_status'], 'accepted')
        self.assertEqual(self.records['demo']['presentation_status'], 'unknown')

    def test_relations_remain_unresolved_and_reference_records(self):
        self.assertEqual({r['kind'] for r in self.data['relations']},
                         {'possible_duplicate_listing', 'workshop_conference_extension'})
        for relation in self.data['relations']:
            self.assertIn(relation['from'], self.records)
            self.assertIn(relation['to'], self.records)
            self.assertEqual(relation['identity'], 'unresolved')


if __name__ == '__main__':
    unittest.main()
