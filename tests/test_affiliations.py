"""Checks on fictional publication-time affiliation assertions."""
import copy
import json
from pathlib import Path
import unittest

from scripts.validate_research import schema_errors

ROOT = Path(__file__).resolve().parents[1]


def validate(data):
    schema = json.loads((ROOT / 'schemas/affiliation-assertions.schema.json').read_text())
    errors = schema_errors(data, schema, '')
    sources = {s['id']: s for s in data['sources']}
    for edge in data['assertions']:
        if edge['source'] not in sources:
            errors.append('unknown source')
        if edge['source'] in sources and any(d is not None and d != sources[edge['source']]['publication_date'] for d in (edge['valid_from'], edge['valid_until'])):
            errors.append('point scope lacks publication-date evidence')
        if edge['valid_from'] and edge['valid_until'] and edge['valid_from'] > edge['valid_until']:
            errors.append('inverted interval')
    if any(f['source'] not in sources for f in data['funding']):
        errors.append('unknown funding source')
    return errors



class AffiliationTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'tests/fixtures/paper-04-04/affiliations.json').read_text())

    def test_fixture_and_boundaries(self):
        self.assertEqual(validate(self.data), [])
        edges = self.data['assertions']
        self.assertEqual(len([e for e in edges if e['source'] == 'fiction:paper:v1' and e['author'] == 'author-a']), 2)
        self.assertIn('visiting', {e['role'] for e in edges})
        self.assertEqual(edges[0]['organization'], edges[2]['organization'])
        self.assertNotEqual(edges[0]['affiliation_text'], edges[2]['affiliation_text'])
        moved = [e for e in edges if e['author'] == 'author-b']
        self.assertEqual([e['organization'] for e in moved], ['org:host-a', 'org:host-b'])
        self.assertLess(moved[0]['valid_until'], moved[1]['valid_from'])
        self.assertNotIn('author', self.data['funding'][0])

    def test_invalid_source_interval_and_current_scope(self):
        for change in ({'source': 'missing'}, {'valid_from': '2024-01-01'}, {'scope': 'current'}):
            data = copy.deepcopy(self.data)
            data['assertions'][0].update(change)
            self.assertTrue(validate(data))


if __name__ == '__main__':
    unittest.main()
