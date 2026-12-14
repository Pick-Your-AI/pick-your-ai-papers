"""Editorial checks on invented classifications; no inference is executed."""
import json
from pathlib import Path
import unittest


class TaxonomyFixtureTest(unittest.TestCase):
    def test_scope_and_distinct_protocols(self):
        data = json.loads((Path(__file__).parent / 'fixtures/paper-06-05/taxonomy.json').read_text())
        self.assertTrue(data['fictional'])
        cases = data['cases']
        self.assertEqual({c['category'] for c in cases},
                         {'decoding', 'search', 'retrieval', 'tool use', 'memory', 'planning'})
        reasoning = [c for c in cases if c['label'] == 'reasoning']
        self.assertEqual({c['category'] for c in reasoning}, {'search', 'planning'})
        self.assertEqual(len({c['architecture'] for c in cases}), 1)
        for case in cases:
            for key in ('protocol', 'architecture', 'prompt', 'environment', 'origin', 'revision', 'locator'):
                self.assertTrue(case[key], (case, key))
            self.assertIn(case['origin'], {'author', 'independent'})
        retrieval = next(c for c in cases if c['category'] == 'retrieval')
        self.assertTrue(retrieval['corpus'])
        self.assertTrue(retrieval['tool'])

    def test_conditions_and_origin_do_not_transfer(self):
        data = json.loads((Path(__file__).parent / 'fixtures/paper-06-05/taxonomy.json').read_text())
        source = next(c for c in data['cases'] if c['category'] == 'retrieval')
        keys = ('revision', 'protocol', 'prompt', 'corpus', 'tool', 'environment', 'origin')
        def same_scope(candidate):
            return all(candidate[k] == source[k] for k in keys)
        self.assertTrue(same_scope(dict(source)))
        for key in keys:
            changed = dict(source, **{key: 'different'})
            with self.subTest(key=key):
                self.assertFalse(same_scope(changed))


if __name__ == '__main__':
    unittest.main()
