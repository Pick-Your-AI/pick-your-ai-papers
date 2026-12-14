"""Boundary observations for fictional author identity assertions."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class AuthorIdentityFixtureTests(unittest.TestCase):
    def test_collision_decisions(self):
        data = json.loads((ROOT / 'tests/fixtures/paper-04-01/collisions.json').read_text())
        self.assertIs(data['fictional'], True)
        cases = {case['id']: case for case in data['cases']}
        self.assertEqual(len(cases), 5)
        for case in cases.values():
            self.assertNotEqual(case['left'], case['right'])
        for name in ('homonym-topic', 'transliteration', 'changed-name'):
            self.assertEqual(cases[name]['decision'], 'unresolved')
        self.assertEqual(cases['homonym-topic']['names'][0], cases['homonym-topic']['names'][1])
        self.assertEqual(cases['transliteration']['names'], ['Мира Зорин', 'Mira Zorin'])
        self.assertEqual(cases['self-asserted']['decision'], 'propose_review')
        self.assertTrue(cases['self-asserted']['source'].startswith('https://example.invalid/'))
        self.assertEqual(cases['collective']['decision'], 'distinct')

    def test_receipt_binds_draft(self):
        receipt = json.loads((ROOT / 'evidence/work-packages/PAPER-04.01.json').read_text())
        self.assertEqual(receipt['deliverable']['sha256'], hashlib.sha256((ROOT / receipt['deliverable']['path']).read_bytes()).hexdigest())
        self.assertIsNone(receipt['reviewer'])
        self.assertIsNone(receipt['reviewed_commit'])

if __name__ == '__main__':
    unittest.main()
