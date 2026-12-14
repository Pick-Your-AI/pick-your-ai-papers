"""Checks fictional records against the two draft predecessor fixtures."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from coverage_denominator import reconcile


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


class RepresentationFixtureTests(unittest.TestCase):
    def test_records_and_boundaries(self):
        data = load('tests/fixtures/paper-18-03/representation.json')
        cohort = load(data['cohort'])
        organizations = load(data['organizations'])
        self.assertTrue(data['synthetic'] and organizations['synthetic'])
        reconcile(cohort['scope'], cohort['fixture'], cohort['case'])
        works = {w['id']: w for w in cohort['scope']['candidate_roster']}
        orgs = {o['id']: o for o in organizations['entities']}
        records = data['records']
        self.assertEqual({r['work_id'] for r in records}, set(works))
        self.assertEqual(len(records), len(works))
        for record in records:
            work = works[record['work_id']]
            self.assertEqual(record['language'], work['language'])
            self.assertIn(record['source'], cohort['scope']['expected_sources'])
            self.assertEqual(record['affiliation_country'], orgs[record['affiliation_org']]['country'])
            self.assertEqual(set(record), {'work_id', 'language', 'affiliation_org', 'affiliation_country', 'sampling_area', 'source'})
            area = record['sampling_area']
            if area['state'] == 'unknown':
                self.assertIsNone(area['value'])
            else:
                self.assertEqual(area['state'], 'observed')
                self.assertIn(area['value'], data['area_comparison'])
        observed, unknown = [r['sampling_area'] for r in records]
        self.assertNotEqual(observed['value'], records[0]['affiliation_country'])
        self.assertIsNone(unknown['value'])
        comparison = data['area_comparison'][observed['value']]
        self.assertEqual(comparison['observed_count'], sum(r['sampling_area']['value'] == observed['value'] for r in records))
        self.assertIn('prespecified target', comparison['benchmark_basis'])
        self.assertLess(comparison['observed_count'], comparison['comparison_count'])
        self.assertEqual(comparison['classification'], 'underrepresented')


if __name__ == '__main__':
    unittest.main()
