"""Schema boundaries for the pending fictional affiliation receipt."""
import copy
import json
from pathlib import Path
import unittest

from scripts.validate_research import schema_errors

ROOT = Path(__file__).resolve().parents[1]


class AffiliationReceiptTests(unittest.TestCase):
    def setUp(self):
        self.schema = json.loads((ROOT / 'schemas/work-package-04.04.schema.json').read_text())
        self.receipt = json.loads((ROOT / 'evidence/work-packages/PAPER-04.04.json').read_text())

    def test_receipt_and_deliverable_binding(self):
        self.assertEqual(schema_errors(self.receipt, self.schema, ''), [])
        for path in ('research/people/organizations.md', 'research/people/affiliations.md\n'):
            receipt = copy.deepcopy(self.receipt)
            receipt['deliverable']['path'] = path
            self.assertTrue(schema_errors(receipt, self.schema, ''))

    def test_digest_and_dependency_head_lengths(self):
        for section, field in (('deliverable', 'sha256'), ('artifacts', 'sha256'), ('dependencies', 'head')):
            for suffix in ('\n', 'a'):
                receipt = copy.deepcopy(self.receipt)
                entry = receipt[section] if section == 'deliverable' else receipt[section][0]
                entry[field] += suffix
                self.assertTrue(schema_errors(receipt, self.schema, ''), (section, suffix))


if __name__ == '__main__':
    unittest.main()
