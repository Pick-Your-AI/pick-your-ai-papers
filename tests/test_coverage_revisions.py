"""Fictional revision checks independent of the PAPER-01.07 scenarios."""
import copy
import json
from pathlib import Path
import sys
import subprocess
import tempfile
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
        result = compare(a, b)
        self.assertTrue(result['denominator_changed'])
        self.assertEqual(result['added_candidate_ids'], ['fixture:b'])
        self.assertEqual(result['removed_candidate_ids'], ['fixture:a'])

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
        self.assertTrue(result['scope_changed']); self.assertTrue(result['denominator_changed']); self.assertFalse(result['candidate_membership_changed'])


    def test_empty_outage_missing_and_unresolved_remain_distinct(self):
        baseline = load('v1.json')
        variants = []
        for kind in ('empty', 'outage', 'missing', 'unresolved'):
            item = copy.deepcopy(baseline)
            capture = item['fixture']['captures']['capture']
            if kind == 'empty':
                capture['records'] = []
            elif kind == 'outage':
                capture.update(status='unavailable', records=None, reason='fictional outage')
            elif kind == 'missing':
                item['fixture']['cases']['batch'] = []
            else:
                capture['records'] = [{'observation_id': 'row-unknown', 'work_id': None,
                                       'unresolved_reason': 'classification pending'}]
            variants.append(compare(baseline, item)['revisions'][1])
        empty, outage, missing, unresolved = variants
        self.assertEqual([r['observed'] for r in variants], [0, 0, 0, 0])
        self.assertEqual([(r['sources']['fixture:source']['status'],
                           r['sources']['fixture:source']['observed_rows']) for r in variants],
                         [('available', 0), ('unavailable', None), ('missing', None), ('available', 1)])
        self.assertEqual(unresolved['unresolved'][0]['reason'], 'classification pending')
        self.assertEqual(unresolved['unresolved'][0]['observation_id'], 'row-unknown')
        self.assertIn('unavailable_sources', outage['claims']['bounded-complete']['reasons'])
        self.assertIn('missing_source_captures', missing['claims']['bounded-complete']['reasons'])
        self.assertIn('unresolved_observations', unresolved['claims']['bounded-complete']['reasons'])
        self.assertNotIn('unavailable_sources', empty['claims']['bounded-complete']['reasons'])

    def test_equal_observation_counts_preserve_unobserved_membership(self):
        a = load('v2.json'); b = copy.deepcopy(a)
        a['fixture']['captures']['capture']['records'] = [a['fixture']['captures']['capture']['records'][0]]
        b['fixture']['captures']['capture']['records'] = [b['fixture']['captures']['capture']['records'][1]]
        revisions = compare(a, b)['revisions']
        self.assertEqual([r['observed'] for r in revisions], [1, 1])
        self.assertEqual([r['known_unobserved'] for r in revisions], [['fixture:b'], ['fixture:a']])
        self.assertEqual(revisions[0]['counts']['raw_discoveries'], 1)

    def test_cli_outputs_json_and_rejects_invalid_revision(self):
        command = [sys.executable, str(ROOT / 'scripts/coverage_revisions.py')]
        result = subprocess.run(command + [str(FIXTURES / 'v1.json'), str(FIXTURES / 'v2.json')],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)['synthetic'])
        with tempfile.TemporaryDirectory() as directory:
            invalid = Path(directory) / 'invalid.json'
            invalid.write_text('{}', encoding='utf-8')
            result = subprocess.run(command + [str(FIXTURES / 'v1.json'), str(invalid)],
                                    capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn('invalid revision:', result.stderr)
        self.assertEqual(result.stdout, '')

    def test_unchanged_scope_requires_same_version(self):
        a = load('v1.json'); b = copy.deepcopy(a)
        b['scope']['version'] = 'fictional-v2'
        b['fixture']['scope_version'] = 'fictional-v2'
        b['fixture']['scope_sha256'] = scope_sha256(b['scope'])
        with self.assertRaisesRegex(ValueError, 'retain its version'): compare(a, b)


if __name__ == '__main__': unittest.main()
