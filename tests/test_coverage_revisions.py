"""Fictional revision checks independent of the PAPER-01.07 scenarios."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from coverage_denominator import scope_sha256
from coverage_revisions import compare

FIXTURES = ROOT / 'tests/fixtures/paper-18.01'


def load(name):
    return json.loads((FIXTURES / name).read_text(encoding='utf-8'))


class RevisionTests(unittest.TestCase):
    def test_same_scope_different_observations(self):
        result = compare(load('v1.json'), load('same-scope.json'))
        self.assertFalse(result['scope_changed'])
        self.assertFalse(result['denominator_changed'])
        self.assertEqual([(r['observed'], r['denominator']) for r in result['revisions']], [(1, 1), (0, 1)])
        self.assertIsNone(result['revisions'][1]['global_denominator'])

    def test_changed_denominator_and_reverse(self):
        a, b = load('v1.json'), load('v2.json')
        result = compare(a, b)
        self.assertTrue(result['scope_changed'])
        self.assertTrue(result['denominator_changed'])
        self.assertEqual(result['added_candidate_ids'], ['fixture:b'])
        self.assertEqual(compare(b, a)['removed_candidate_ids'], ['fixture:b'])
        self.assertEqual([r['denominator'] for r in result['revisions']], [1, 2])

    def test_equal_size_membership_change_is_a_changed_denominator(self):
        a = load('v1.json'); b = copy.deepcopy(a)
        b['scope']['version'] = 'fictional-v2'
        b['scope']['candidate_roster'][0]['id'] = 'fixture:b'
        b['fixture']['scope_version'] = 'fictional-v2'
        b['fixture']['scope_sha256'] = scope_sha256(b['scope'])
        b['fixture']['captures']['capture']['records'][0]['work_id'] = 'fixture:b'
        self.assertTrue(compare(a, b)['denominator_changed'])

    def test_reject_stale_and_reused_versions(self):
        a, b = load('v1.json'), load('v2.json')
        b['fixture']['scope_sha256'] = a['fixture']['scope_sha256']
        with self.assertRaises(ValueError): compare(a, b)
        b = load('v2.json'); b['scope']['version'] = a['scope']['version']
        b['fixture']['scope_version'] = b['scope']['version']
        b['fixture']['scope_sha256'] = scope_sha256(b['scope'])
        with self.assertRaisesRegex(ValueError, 'new version'): compare(a, b)

    def test_scope_change_without_roster_change(self):
        a = load('v1.json'); b = copy.deepcopy(a)
        b['scope']['version'] = 'fictional-v2'; b['scope']['boundary']['languages'].append('fr')
        b['fixture']['scope_version'] = 'fictional-v2'; b['fixture']['scope_sha256'] = scope_sha256(b['scope'])
        result = compare(a, b)
        self.assertTrue(result['scope_changed']); self.assertFalse(result['denominator_changed'])


if __name__ == '__main__': unittest.main()
