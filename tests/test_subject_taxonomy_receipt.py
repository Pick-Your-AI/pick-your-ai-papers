"""The draft receipt cannot self-certify acceptance or drift from its deliverable."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from test_research import ROOT, validator


class TaxonomyReceiptTests(unittest.TestCase):
    def test_draft_receipt_and_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (*validator.MATERIAL_ROOTS, 'schemas'):
                shutil.copytree(ROOT / name, root / name)
            path = root / 'evidence/work-packages/PAPER-01.05.json'
            receipt = json.loads(path.read_text())
            self.assertEqual(validator.validate(root)[0], [])
            receipt['state'] = 'reviewed_accepted'
            path.write_text(json.dumps(receipt))
            self.assertTrue(any('state: wrong constant' in e for e in validator.validate(root)[0]))
            receipt['state'] = 'draft_pending_independent_review'
            path.write_text(json.dumps(receipt))
            (root / receipt['deliverable']['path']).write_text('changed')
            self.assertTrue(any('deliverable SHA256 mismatch' in e for e in validator.validate(root)[0]))
