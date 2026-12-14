"""Draft receipt checks bind the criteria without certifying acceptance."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from test_research import ROOT, validator


class InclusionReceiptTests(unittest.TestCase):
    def test_borderline_and_unavailable_controls_through_validator(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (*validator.MATERIAL_ROOTS, 'schemas'):
                shutil.copytree(ROOT / name, root / name)
            path = root / 'evidence/work-packages/PAPER-01.03.json'
            receipt = json.loads(path.read_text())
            cases = {case['id']: case['observed'] for case in receipt['evaluation']['cases']}
            for case_id in ('interdisciplinary-inspectable', 'interdisciplinary-title', 'workshop-abstract'):
                self.assertEqual(cases[case_id], 'undecided')
            self.assertEqual(validator.validate(root)[0], [])
            # The real validator rejects a malformed disposition, rather than treating
            # its structural validation as an independent policy decision.
            receipt['evaluation']['cases'][2]['observed'] = 'unknown'
            path.write_text(json.dumps(receipt))
            self.assertTrue(validator.validate(root)[0])

    def test_draft_and_rejections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (*validator.MATERIAL_ROOTS, 'schemas'):
                shutil.copytree(ROOT / name, root / name)
            path = root / 'evidence/work-packages/PAPER-01.03.json'
            receipt = json.loads(path.read_text())
            self.assertEqual(validator.validate(root)[0], [])
            receipt['state'] = 'reviewed_accepted'
            path.write_text(json.dumps(receipt))
            self.assertTrue(any('state: wrong constant' in e for e in validator.validate(root)[0]))
            receipt['state'] = 'draft_pending_independent_review'
            path.write_text(json.dumps(receipt))
            (root / receipt['deliverable']['path']).write_text('changed')
            self.assertTrue(any('deliverable SHA256 mismatch' in e for e in validator.validate(root)[0]))
