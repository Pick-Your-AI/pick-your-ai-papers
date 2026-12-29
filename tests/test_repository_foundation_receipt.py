"""Check the proposed foundation receipt with fictional evidence."""
from hashlib import sha256
from pathlib import Path
import tempfile
import unittest

from test_research import ROOT, validator


FIXTURE = ROOT / 'tests/fixtures/work-packages/PAPER-19.01'


class RepositoryFoundationReceiptTests(unittest.TestCase):
    def setUp(self):
        self.schema = validator.load_json(FIXTURE / 'receipt.schema.json')
        self.packet = validator.load_json(FIXTURE / 'packet.json')
        self.assertEqual(validator.schema_keywords(self.schema), [])
        self.assertEqual(self.packet['fixture'], 'SYNTHETIC TEST ONLY')

        checkout = tempfile.TemporaryDirectory(prefix='papers-foundation-test-')
        self.addCleanup(checkout.cleanup)
        self.deliverable = Path(checkout.name) / 'research/engineering/repository-foundation.md'
        self.deliverable.parent.mkdir(parents=True)
        self.deliverable.write_bytes(self.packet['deliverable_text'].encode('utf-8'))

    def receipt_errors(self):
        receipt = self.packet['receipt']
        errors = validator.schema_errors(receipt, self.schema, 'receipt')
        if errors:
            return errors

        if receipt['review']['reviewed_commit'] != receipt['deliverable']['commit']:
            errors.append('receipt/review/reviewed_commit: does not match deliverable commit')

        if sha256(self.deliverable.read_bytes()).hexdigest() != receipt['deliverable']['sha256']:
            errors.append('receipt/deliverable: SHA-256 mismatch')

        for kind, reference in receipt['readback'].items():
            observation = self.packet['readback'].get(kind)
            if observation is None:
                errors.append(f'receipt/readback/{kind}: saved response missing')
            elif validator.canonical_sha256(observation) != reference['sha256']:
                errors.append(f'receipt/readback/{kind}: SHA-256 mismatch')
            elif kind == 'repository' and (
                not isinstance(observation, dict)
                or observation.get('repository') != reference['repository']
            ):
                errors.append('receipt/readback/repository: repository identity mismatch')
            elif kind == 'project' and (
                not isinstance(observation, dict)
                or observation.get('owner') != reference['owner']
                or type(observation.get('number')) is not int
                or observation['number'] != reference['number']
            ):
                errors.append('receipt/readback/project: Project identity mismatch')
        return errors

    def test_complete_fictional_packet_passes(self):
        self.assertEqual(self.receipt_errors(), [])

    def test_missing_reviewed_commit_fails(self):
        del self.packet['receipt']['review']['reviewed_commit']
        self.assertEqual(self.receipt_errors(), [
            'receipt/review: missing required field reviewed_commit',
        ])

    def test_malformed_reviewed_commit_fails(self):
        self.packet['receipt']['review']['reviewed_commit'] = 'not-a-git-object-id'
        self.assertTrue(self.receipt_errors())
        self.assertTrue(any('reviewed_commit' in error for error in self.receipt_errors()))

    def test_mismatched_reviewed_commit_fails_with_valid_digests(self):
        self.packet['receipt']['review']['reviewed_commit'] = '3' * 40
        self.assertEqual(self.receipt_errors(), [
            'receipt/review/reviewed_commit: does not match deliverable commit',
        ])

    def test_missing_project_readback_fails_with_local_note_present(self):
        del self.packet['readback']['project']
        self.assertEqual(self.receipt_errors(), ['receipt/readback/project: saved response missing'])

    def test_wrong_repository_identity_is_rejected(self):
        self.packet['receipt']['readback']['repository']['repository'] = 'example-foundation/other'
        self.assertEqual(self.receipt_errors(), [
            'receipt/readback/repository/repository: wrong constant value',
        ])

    def test_wrong_project_fails_even_with_matching_digest(self):
        observation = self.packet['readback']['project']
        reference = self.packet['receipt']['readback']['project']
        observation.update(owner='another-fictional-owner', number=84)
        reference['sha256'] = validator.canonical_sha256(observation)
        self.assertEqual(self.receipt_errors(), ['receipt/readback/project: Project identity mismatch'])

        reference.update(owner='another-fictional-owner', number=84)
        self.assertEqual(self.receipt_errors(), [
            'receipt/readback/project/number: wrong constant value',
            'receipt/readback/project/owner: wrong constant value',
        ])
