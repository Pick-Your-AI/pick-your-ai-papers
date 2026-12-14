"""Fictional publication-status records exercise the event schema only.

These fixtures are not notice verification, editorial review, or publication evidence.
"""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('status_event_validator', ROOT / 'scripts/validate_research.py')
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)
SCHEMA = json.loads((ROOT / 'schemas/research-event.schema.json').read_text())


def fictional_event(kind):
    return {'id': 'event.fictional.notice', 'kind': kind,
            'work_id': 'work.fictional.paper', 'revision_ids': ['revision.fictional.v1'],
            'announced_on': '2026-01-02', 'source_id': 'source.fictional.notice',
            'locator': 'fictional notice, section 1', 'handling_review_id': None,
            'notes': 'Fictional fixture; no actual publication or notice.'}


class StatusEventSchemaTests(unittest.TestCase):
    def errors(self, event):
        return validator.schema_errors({'schema_version': '0.1.0', 'events': [event]}, SCHEMA, 'fixture')

    def assert_rejected(self, event, expected):
        errors = self.errors(event)
        self.assertIn(expected, errors, '\n'.join(errors))

    def test_distinct_notice_kinds_are_structurally_representable(self):
        for kind in ('correction', 'withdrawal', 'retraction', 'expression_of_concern'):
            with self.subTest(kind=kind):
                self.assertEqual([], self.errors(fictional_event(kind)))
        event = fictional_event('correction')
        event['handling_review_id'] = 'review.fictional.integrity'
        event['revision_ids'].append('revision.fictional.v2')
        self.assertEqual([], self.errors(event))

    def test_missing_or_ambiguous_revision_scope_is_rejected(self):
        for revisions, reason in (([], 'too few items'),
                                  (['revision.fictional.v1', 'revision.fictional.v1'], 'duplicate list item')):
            with self.subTest(revisions=revisions):
                event = fictional_event('correction')
                event['revision_ids'] = revisions
                self.assert_rejected(event, 'fixture/events/0/revision_ids: ' + reason)

    def test_unrecognized_kind_or_missing_notice_fields_are_rejected(self):
        self.assert_rejected(fictional_event('misconduct'),
                             'fixture/events/0/kind: value is not in the declared vocabulary')
        for field in ('id', 'kind', 'work_id', 'revision_ids', 'announced_on',
                      'source_id', 'locator', 'handling_review_id', 'notes'):
            with self.subTest(field=field):
                event = fictional_event('retraction')
                del event[field]
                self.assert_rejected(event, 'fixture/events/0: missing required field ' + field)

    def test_fixture_cannot_smuggle_extra_status_fields(self):
        event = fictional_event('correction')
        event['misconduct'] = True
        self.assert_rejected(event, 'fixture/events/0: unexpected field misconduct')

    def test_invalid_field_values_are_rejected(self):
        cases = (
            ('revision_ids', ['BAD ID'], 'revision_ids/0', 'invalid identifier or field format'),
            ('announced_on', '2026-02-30', 'announced_on', 'invalid ISO calendar date'),
            ('id', 'BAD ID', 'id', 'invalid identifier or field format'),
            ('work_id', 'BAD ID', 'work_id', 'invalid identifier or field format'),
            ('source_id', 'BAD ID', 'source_id', 'invalid identifier or field format'),
            ('handling_review_id', 'BAD ID', 'handling_review_id', 'does not match an allowed shape'),
            ('handling_review_id', 123, 'handling_review_id', 'does not match an allowed shape'),
            ('locator', '', 'locator', 'invalid string length'),
            ('notes', '', 'notes', 'invalid string length'),
        )
        for field, value, path, reason in cases:
            with self.subTest(field=field, value=value):
                event = fictional_event('correction')
                event[field] = value
                self.assert_rejected(event, 'fixture/events/0/' + path + ': ' + reason)
