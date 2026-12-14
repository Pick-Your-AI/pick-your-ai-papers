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

    def test_distinct_notice_kinds_are_structurally_representable(self):
        for kind in ('correction', 'withdrawal', 'retraction', 'expression_of_concern'):
            with self.subTest(kind=kind):
                self.assertEqual([], self.errors(fictional_event(kind)))

    def test_missing_or_ambiguous_revision_scope_is_rejected(self):
        for revisions in ([], ['revision.fictional.v1', 'revision.fictional.v1']):
            with self.subTest(revisions=revisions):
                event = fictional_event('correction')
                event['revision_ids'] = revisions
                self.assertTrue(self.errors(event))
        event = fictional_event('withdrawal')
        del event['revision_ids']
        self.assertTrue(self.errors(event))

    def test_unrecognized_kind_or_missing_notice_fields_are_rejected(self):
        event = fictional_event('misconduct')
        self.assertTrue(self.errors(event))
        for field in ('source_id', 'locator', 'announced_on', 'work_id'):
            with self.subTest(field=field):
                event = fictional_event('retraction')
                del event[field]
                self.assertTrue(self.errors(event))

    def test_fixture_cannot_smuggle_extra_status_fields(self):
        event = fictional_event('correction')
        event['misconduct'] = True
        self.assertTrue(self.errors(event))
