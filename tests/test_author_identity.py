"""Boundary observations for fictional author identity assertions."""
import hashlib
import json
from pathlib import Path
import unittest
import shutil
import tempfile
from test_research import validator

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


    def test_fixture_binding_and_ids(self):
        receipt = json.loads((ROOT / 'evidence/work-packages/PAPER-04.01.json').read_text())
        fixture = receipt['evaluation']['fixture']
        content = (ROOT / fixture['path']).read_bytes()
        self.assertEqual(hashlib.sha256(content).hexdigest(), fixture['sha256'])
        ids = [case['id'] for case in receipt['evaluation']['cases']]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertCountEqual(ids, [case['id'] for case in json.loads(content)['cases']])

    def test_validator_rejects_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (*validator.MATERIAL_ROOTS, 'schemas'):
                shutil.copytree(ROOT / name, root / name)
            path = root / 'evidence/work-packages/PAPER-04.01.json'
            original = json.loads(path.read_text())
            self.assertEqual(validator.validate(root)[0], [])
            for field, value in [('state', 'reviewed_accepted'), ('reviewer', 'someone'),
                                 ('observed_utc', '2026-02-30T99:99:99Z')]:
                changed = dict(original)
                changed[field] = value
                path.write_text(json.dumps(changed))
                self.assertTrue(validator.validate(root)[0], field)
            path.write_text(json.dumps(original))
            (root / original['deliverable']['path']).write_text('changed')
            self.assertTrue(any('deliverable SHA256 mismatch' in e for e in validator.validate(root)[0]))

if __name__ == '__main__':
    unittest.main()
