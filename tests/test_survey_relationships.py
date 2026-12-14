"""Consistency checks for invented review relationships, not scientific acceptance."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SurveyRelationships(unittest.TestCase):
    def test_attribution_and_experiment_overlap(self):
        data = json.loads((ROOT / 'tests/fixtures/research/survey-relationships/cases.json').read_text())
        self.assertTrue(data['fictional'])
        methods = {m['id']: m['kind'] for m in data['methods']}
        studies = {s['id'] + '@' + s['revision']: s for s in data['studies']}
        self.assertEqual(len(studies), len(data['studies']))
        for study in studies.values():
            self.assertEqual(methods[study['method']], 'algorithm')
            self.assertTrue(study['author'].startswith('fictional:'))
            self.assertTrue(study['locator'] and study['result'])
        reviews = {r['type']: r for r in data['reviews']}
        self.assertEqual(set(reviews), {'narrative survey', 'systematic review', 'meta-analysis'})
        for review in reviews.values():
            for field in ('author', 'revision', 'locator', 'cutoff', 'scope', 'conclusion', 'limitation'):
                self.assertTrue(review[field])
            self.assertTrue(all(ref in studies for ref in review['included']))
            self.assertNotIn(review['conclusion'], {s['result'] for s in studies.values()})
        survey = reviews['narrative survey']
        runs = {studies[ref]['experiment'] for ref in survey['included']}
        self.assertEqual(len(runs), 2)
        self.assertEqual(len(survey['included']), 3)
        self.assertEqual(survey['citation_count'], 100)
        overlap = {studies[ref]['experiment'] for ref in reviews['systematic review']['included']} & runs
        self.assertEqual(overlap, {'fictional:run-a'})
        self.assertIsNone(data['historical_taxonomy']['resolved'])
        self.assertEqual(len(data['historical_taxonomy']['candidates']), 2)


if __name__ == '__main__':
    unittest.main()
