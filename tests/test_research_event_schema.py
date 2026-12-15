"""Offline schema tests for schemas/research-event.schema.json using fictional notices.

All event, work, revision, source, and review identifiers in this module are
purely fictional test fixtures exercising structural schema boundaries. They do
not represent real publications, notice truth, or independent handling reviews.
"""

import copy
import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('papers_research_validation', ROOT / 'scripts/validate_research.py')
validator = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validator)

SCHEMA_PATH = 'schemas/research-event.schema.json'
SCHEMA = validator.load_json(ROOT / SCHEMA_PATH)
TARGET = 'evidence/research-events.json'


def fictional_event(**overrides):
    event = {
        'id': 'event.fictional.correction.1',
        'kind': 'correction',
        'work_id': 'work.fictional.paper.1',
        'revision_ids': ['revision.fictional.paper.1.v1'],
        'announced_on': '2026-10-15',
        'source_id': 'source.fictional.publisher.notice',
        'locator': 'Fictional Journal Vol. 12 Notice p. 3',
        'handling_review_id': None,
        'notes': 'Fictional test notice only; does not establish truth.',
    }
    event.update(overrides)
    return event


def fictional_document(*events):
    return {
        'schema_version': '0.1.0',
        'events': list(events),
    }


class ResearchEventSchemaTests(unittest.TestCase):
    def validate_doc(self, payload):
        return validator.schema_errors(payload, SCHEMA, TARGET)

    def assert_rejected(self, payload, expected_fragment):
        errors = self.validate_doc(payload)
        self.assertTrue(errors, 'invalid research-event payload unexpectedly accepted')
        self.assertTrue(
            any(expected_fragment in error for error in errors),
            f'Expected {expected_fragment!r} in:\n' + '\n'.join(errors),
        )

    def test_schema_uses_supported_keyword_vocabulary_and_live_file_is_valid(self):
        self.assertEqual(validator.schema_keywords(SCHEMA, SCHEMA_PATH), [])
        live_events = validator.load_json(ROOT / TARGET)
        self.assertEqual(self.validate_doc(live_events), [])

    def test_empty_events_list_is_valid(self):
        self.assertEqual(self.validate_doc(fictional_document()), [])

    def test_all_four_notice_kinds_and_handling_review_shapes_are_accepted(self):
        events = [
            fictional_event(id='event.fictional.correction', kind='correction', handling_review_id=None),
            fictional_event(
                id='event.fictional.withdrawal',
                kind='withdrawal',
                revision_ids=['revision.fictional.paper.1.v1', 'revision.fictional.paper.1.v2'],
                handling_review_id='review.fictional.integrity.1',
            ),
            fictional_event(
                id='event.fictional.retraction',
                kind='retraction',
                handling_review_id='review.fictional.integrity.2',
            ),
            fictional_event(
                id='event.fictional.concern',
                kind='expression_of_concern',
                handling_review_id=None,
            ),
        ]
        self.assertEqual(self.validate_doc(fictional_document(*events)), [])

    def test_missing_top_level_required_fields_are_rejected(self):
        for field in ('schema_version', 'events'):
            with self.subTest(field=field):
                doc = fictional_document(fictional_event())
                del doc[field]
                self.assert_rejected(doc, f'{TARGET}: missing required field {field}')

    def test_wrong_schema_version_and_top_level_unexpected_field_are_rejected(self):
        wrong_ver = fictional_document(fictional_event())
        wrong_ver['schema_version'] = '0.2.0'
        self.assert_rejected(wrong_ver, f'{TARGET}/schema_version: wrong constant value')

        extra_top = fictional_document(fictional_event())
        extra_top['unexpected_top'] = True
        self.assert_rejected(extra_top, f'{TARGET}: unexpected field unexpected_top')

        non_array = fictional_document()
        non_array['events'] = {}
        self.assert_rejected(non_array, f'{TARGET}/events: expected array')

    def test_missing_required_event_fields_are_rejected(self):
        required_fields = (
            'id',
            'kind',
            'work_id',
            'revision_ids',
            'announced_on',
            'source_id',
            'locator',
            'handling_review_id',
            'notes',
        )
        for field in required_fields:
            with self.subTest(field=field):
                event = fictional_event()
                del event[field]
                self.assert_rejected(
                    fictional_document(event),
                    f'{TARGET}/events/0: missing required field {field}',
                )

    def test_unexpected_event_field_is_rejected(self):
        event = fictional_event(extra_notice_flag=True)
        self.assert_rejected(
            fictional_document(event),
            f'{TARGET}/events/0: unexpected field extra_notice_flag',
        )

    def test_unsupported_event_kinds_are_rejected(self):
        for bad_kind in ('misconduct', 'replacement', 'erratum', ''):
            with self.subTest(kind=bad_kind):
                event = fictional_event(kind=bad_kind)
                self.assert_rejected(
                    fictional_document(event),
                    f'{TARGET}/events/0/kind: value is not in the declared vocabulary',
                )

    def test_revision_scope_requires_non_empty_unique_valid_identifiers(self):
        empty_revs = fictional_event(revision_ids=[])
        self.assert_rejected(fictional_document(empty_revs), f'{TARGET}/events/0/revision_ids: too few items')

        dup_revs = fictional_event(revision_ids=['revision.fictional.v1', 'revision.fictional.v1'])
        self.assert_rejected(fictional_document(dup_revs), f'{TARGET}/events/0/revision_ids: duplicate list item')

        bad_rev_id = fictional_event(revision_ids=['INVALID REV'])
        self.assert_rejected(
            fictional_document(bad_rev_id),
            f'{TARGET}/events/0/revision_ids/0: invalid identifier or field format',
        )

        non_list_revs = fictional_event(revision_ids='revision.fictional.v1')
        self.assert_rejected(fictional_document(non_list_revs), f'{TARGET}/events/0/revision_ids: expected array')

    def test_malformed_identifiers_and_dates_and_empty_strings_are_rejected(self):
        for id_field in ('id', 'work_id', 'source_id'):
            for bad_val in ('Uppercase.id', '1starts.with.digit', 'has space'):
                with self.subTest(field=id_field, value=bad_val):
                    event = fictional_event(**{id_field: bad_val})
                    self.assert_rejected(
                        fictional_document(event),
                        f'{TARGET}/events/0/{id_field}: invalid identifier or field format',
                    )
            with self.subTest(field=id_field, value=''):
                event = fictional_event(**{id_field: ''})
                self.assert_rejected(
                    fictional_document(event),
                    f'{TARGET}/events/0/{id_field}: invalid string length',
                )

        for bad_date in ('2026-02-30', '2026/10/15', '2026-10-15T00:00:00Z'):
            with self.subTest(announced_on=bad_date):
                event = fictional_event(announced_on=bad_date)
                self.assert_rejected(
                    fictional_document(event),
                    f'{TARGET}/events/0/announced_on: invalid ISO calendar date',
                )

        for text_field in ('locator', 'notes'):
            with self.subTest(field=text_field):
                event = fictional_event(**{text_field: ''})
                self.assert_rejected(
                    fictional_document(event),
                    f'{TARGET}/events/0/{text_field}: invalid string length',
                )

    def test_invalid_handling_review_id_values_are_rejected(self):
        for bad_review in ('', 'BAD REVIEW', '1invalid', 123, False, {}):
            with self.subTest(handling_review_id=bad_review):
                event = copy.deepcopy(fictional_event(handling_review_id=bad_review))
                self.assert_rejected(
                    fictional_document(event),
                    f'{TARGET}/events/0/handling_review_id: does not match an allowed shape',
                )


if __name__ == '__main__':
    unittest.main()
