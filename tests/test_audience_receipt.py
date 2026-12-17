"""Reject PAPER-01.01 audience receipts whose counts, states or fields disagree."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from test_research import ROOT, validator

PATH = validator.AUDIENCE_RECEIPT_PATH


class AudienceReceiptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='papers-audience-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in (*validator.MATERIAL_ROOTS, 'schemas'):
            shutil.copytree(ROOT / name, self.root / name)
        self.receipt = json.loads((self.root / PATH).read_text())

    def errors_after(self, change):
        change(self.receipt)
        (self.root / PATH).write_text(json.dumps(self.receipt) + '\n')
        errors, _ = validator.validate(self.root)
        return errors

    def rejected(self, change, text):
        errors = self.errors_after(change)
        self.assertTrue(any(text in error for error in errors), errors)

    def test_committed_receipt_passes(self):
        self.assertEqual(self.errors_after(lambda r: None), [])

    def test_changed_deliverable_bytes_are_rejected(self):
        charter = self.root / self.receipt['deliverable']['path']
        charter.write_bytes(charter.read_bytes() + b'\n')
        self.rejected(lambda r: None, 'deliverable SHA256 mismatch')

    def test_committed_references_exist(self):
        for reference in self.receipt['references']:
            self.assertTrue((ROOT / reference['path']).is_file(), reference['path'])

    def test_traceability_counts_must_match_cases(self):
        for count in ('eligible_tasks', 'resolved_tasks', 'documented_unavailable_tasks'):
            with self.subTest(count=count):
                self.setUp()
                self.rejected(lambda r: r['evaluation']['traceability'].__setitem__(
                    count, r['evaluation']['traceability'][count] + 1), 'traceability ' + count + ' differs')

    def test_walkthrough_passed_must_match_cases(self):
        self.rejected(lambda r: r['evaluation'].__setitem__('prepared_walkthrough_passed', 1),
                      'walkthrough counts differ')

    def test_duplicate_traceability_ids_are_rejected(self):
        def change(r):
            cases = r['evaluation']['traceability']['cases']
            cases[1]['id'] = cases[0]['id']
        self.rejected(change, 'requires distinct traceability task IDs')

    def test_both_reader_kinds_are_required(self):
        self.rejected(lambda r: r['evaluation']['cases'][1].__setitem__('reader', 'novice'),
                      'both novice and specialist readers')

    def test_failure_reason_must_match_walkthrough_outcome(self):
        self.rejected(lambda r: r['evaluation'].__setitem__('failure_reason', 'none failed'),
                      'failure_reason must be null')

    def test_failed_walkthrough_needs_failure_reason(self):
        def change(r):
            r['evaluation']['cases'][0]['boundary_checks_passed'] = False
            r['evaluation']['prepared_walkthrough_passed'] = 1
        self.rejected(change, 'failure_reason must be null')

    def test_failed_walkthrough_with_reason_passes(self):
        def change(r):
            r['evaluation']['cases'][0]['boundary_checks_passed'] = False
            r['evaluation']['prepared_walkthrough_passed'] = 1
            r['evaluation']['failure_reason'] = 'Synthetic failure for the test.'
        self.assertEqual(self.errors_after(change), [])

    def test_impossible_timestamp_is_rejected(self):
        self.rejected(lambda r: r.__setitem__('observed_utc', '2026-13-45T99:99:99Z'),
                      'observed_utc is not a real calendar timestamp')

    def test_duplicate_reference_is_rejected(self):
        self.rejected(lambda r: r['references'].append(dict(r['references'][0])), 'duplicate list item')

    def test_review_promotion_is_rejected(self):
        self.rejected(lambda r: r.__setitem__('state', 'reviewed_accepted'), 'state: wrong constant')

    def test_reviewer_in_draft_receipt_is_rejected(self):
        self.rejected(lambda r: r.__setitem__('reviewer', 'someone'), 'reviewer: expected null')


if __name__ == '__main__':
    unittest.main()
