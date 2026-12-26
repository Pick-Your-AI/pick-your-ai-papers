"""Exercise pending receipt intake without promoting observations to acceptance."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from test_research import ROOT, validator


class WorkPackageReceiptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='papers-receipts-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in (*validator.MATERIAL_ROOTS, 'schemas'):
            shutil.copytree(ROOT / name, self.root / name)
        self.paths = []
        for package, binding in [('01.02', 'crosswalk'), ('19.02', 'deliverable'), ('19.03', 'deliverable')]:
            path = f'evidence/work-packages/PAPER-{package}.json'
            receipt = json.loads((ROOT / 'tests/fixtures/work-packages' / Path(path).name).read_text())
            target = self.root / receipt[binding]['path']
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b'SYNTHETIC TEST ONLY\n')
            self.write(path, receipt)
            self.paths.append(path)

    def write(self, path, value):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(value) + '\n')

    def read(self, path):
        return json.loads((self.root / path).read_text())

    def rejected(self, text):
        errors, _ = validator.validate(self.root)
        self.assertTrue(any(text in error for error in errors), errors)

    def test_pending_receipts_pass_without_affecting_publication_statistics(self):
        errors, stats = validator.validate(self.root)
        self.assertEqual(errors, [])
        self.assertEqual((stats['checks'], stats['experiments'], stats['eligible_records'], stats['published_records']), (4, 0, 0, 0))

    def test_public_cli_accepts_pending_receipts_with_root_override(self):
        result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_research.py'), '--root', str(self.root)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'], 'passed')

    def test_publication_still_rejects_withheld_records(self):
        errors, stats = validator.validate(self.root, publication=True)
        self.assertTrue(errors)
        self.assertEqual(stats['eligible_records'], 0)
        self.assertFalse(any('work-packages' in error for error in errors), errors)

    def test_unknown_receipt_path_is_rejected(self):
        self.write('evidence/work-packages/PAPER-99.99.json', self.read(self.paths[0]))
        self.rejected('PAPER-99.99.json: unregistered JSON artifact')

    def test_empty_registered_receipt_is_rejected(self):
        self.write(self.paths[0], {})
        self.rejected('missing required field work_package')

    def test_wrong_package_identity_is_rejected(self):
        data = self.read(self.paths[0])
        data['work_package'] = 'PAPER-19.02'
        self.write(self.paths[0], data)
        self.rejected('work_package: wrong constant')

    def test_historical_git_identifiers_reject_terminal_newlines(self):
        fields = [
            (self.paths[0], ['base', 'commit']),
            (self.paths[0], ['synthetic_test', 'input', 'decisions', 0, 'source_pointer', 'commit']),
            (self.paths[1], ['source', 'commit']),
            (self.paths[1], ['source', 'tree']),
        ]
        fields.extend((self.paths[1], ['source', 'git_blob_ids', name])
                      for name in self.read(self.paths[1])['source']['git_blob_ids'])
        for path, parts in fields:
            with self.subTest(receipt=path, field=parts):
                original = self.read(path)
                changed = self.read(path)
                target = changed
                for part in parts[:-1]:
                    target = target[part]
                target[parts[-1]] += '\n'
                self.write(path, changed)
                try:
                    errors, _ = validator.validate(self.root)
                    location = path + '/' + '/'.join(map(str, parts))
                    self.assertTrue(any(error.startswith(location + ': invalid string length')
                                        for error in errors), errors)
                finally:
                    self.write(path, original)

    def test_public_cli_rejects_commit_with_terminal_newline(self):
        receipt = self.read(self.paths[0])
        receipt['base']['commit'] += '\n'
        self.write(self.paths[0], receipt)
        result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_research.py'), '--root', str(self.root)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'], 'failed')

    def test_extra_nested_receipt_field_is_rejected(self):
        data = self.read(self.paths[1])
        data['source']['unregistered'] = 'SYNTHETIC'
        self.write(self.paths[1], data)
        self.rejected('unexpected field unregistered')

    def test_empty_checks_are_rejected(self):
        data = self.read(self.paths[0])
        data['checks'] = []
        self.write(self.paths[0], data)
        self.rejected('checks: too few items')

    def test_review_promotion_is_rejected(self):
        data = self.read(self.paths[0])
        data['review']['disposition'] = 'accepted'
        self.write(self.paths[0], data)
        self.rejected('review/disposition: wrong constant')

    def test_reviewer_in_pending_receipt_is_rejected(self):
        for path in (self.paths[1], self.paths[2]):
            with self.subTest(receipt=path):
                data = self.read(path)
                data['independent_review']['reviewer'] = 'synthetic:reviewer'
                self.write(path, data)
                self.rejected('reviewer: expected null')
                data = self.read(path)
                data['independent_review']['reviewer'] = None
                self.write(path, data)

    def test_unsafe_deliverable_path_is_rejected(self):
        data = self.read(self.paths[0])
        data['crosswalk']['path'] = '../outside.md'
        self.write(self.paths[0], data)
        self.rejected('crosswalk/path: wrong constant')

    def test_changed_deliverable_bytes_are_rejected(self):
        (self.root / 'research/scope/ownership-crosswalk.md').write_text('SYNTHETIC CHANGED\n')
        self.rejected('deliverable SHA256 mismatch')

    def test_missing_deliverable_is_rejected(self):
        (self.root / 'research/engineering/planning-validation.md').unlink()
        self.rejected('deliverable unavailable')

    def test_symlink_loop_is_rejected_without_crashing(self):
        target = self.root / 'research/scope/ownership-crosswalk.md'
        target.unlink()
        target.symlink_to(target.name)
        self.rejected('deliverable unavailable')

    def test_missing_contract_fails_closed(self):
        (self.root / 'schemas/work-package-19.02.schema.json').unlink()
        self.rejected('schemas/work-package-19.02.schema.json:')

    def test_boolean_exit_code_is_rejected(self):
        data = self.read(self.paths[0])
        data['checks'][0]['exit_code'] = True
        self.write(self.paths[0], data)
        self.rejected('checks/0: does not match an allowed shape')

    def test_modified_synthetic_input_invalidates_digest(self):
        data = self.read(self.paths[0])
        data['synthetic_test']['input']['papers_work_ids'].append('synthetic:changed')
        self.write(self.paths[0], data)
        self.rejected('synthetic input SHA256 mismatch')

    def test_invalid_timestamp_is_rejected(self):
        data = self.read(self.paths[0])
        data['recorded_at'] = '2000-02-30T00:00:00Z'
        self.write(self.paths[0], data)
        self.rejected('invalid timestamp')

    def test_naive_timestamp_is_rejected(self):
        data = self.read(self.paths[0])
        data['recorded_at'] = '2000-01-01T00:00:00'
        self.write(self.paths[0], data)
        self.rejected('invalid timestamp')

    def test_out_of_range_timezone_minutes_are_rejected(self):
        data = self.read(self.paths[0])
        data['recorded_at'] = '2000-01-01T00:00:00+00:60'
        self.write(self.paths[0], data)
        self.rejected('invalid timestamp')

    def test_duplicate_json_keys_are_rejected(self):
        (self.root / self.paths[0]).write_text('{"work_package":"PAPER-01.02","work_package":"PAPER-19.02"}')
        self.rejected('duplicate JSON key')

    def test_restricted_material_remains_rejected(self):
        data = self.read(self.paths[1])
        data['source']['raw_dataset'] = 'SYNTHETIC'
        self.write(self.paths[1], data)
        self.rejected('restricted material field raw_dataset')

    def test_malformed_receipt_fails_public_cli(self):
        self.write(self.paths[1], {})
        result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_research.py'), '--root', str(self.root)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)['status'], 'failed')
