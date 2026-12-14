"""Fictional status history: structural checks, not editorial acceptance."""
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import unittest
from test_research import ROOT, validator

SCHEMA = json.loads((ROOT / 'schemas/paper-11.01-status-history.schema.json').read_text())
FIXTURE = ROOT / 'tests/fixtures/paper-11-01/status-history.json'


def validate(history):
    errors = validator.schema_errors(history, SCHEMA, 'history')
    if errors:
        raise ValueError('; '.join(errors))
    if history['original_version'] not in history['versions'] or len(set(history['versions'])) != len(history['versions']):
        raise ValueError('original or duplicate version')
    ids = set()
    for event in history['events']:
        if event['id'] in ids or event['affected_version'] not in history['versions']:
            raise ValueError('duplicate event or unknown version')
        ids.add(event['id'])
        for key in ('notice_date', 'observed_date'):
            date.fromisoformat(event[key])
        if event['type'] == 'unconfirmed_report' and event['resolution'] != 'unresolved':
            raise ValueError('unconfirmed report must remain unresolved')


class StatusHistoryTests(unittest.TestCase):
    def setUp(self):
        self.history = json.loads(FIXTURE.read_text())

    def test_fictional_events_are_distinct_and_scoped(self):
        validate(self.history)
        correction, withdrawal, lead = self.history['events']
        self.assertEqual((correction['type'], correction['scope']), ('correction', 'metadata'))
        self.assertEqual((correction['affected_version'], correction['manifestation']), ('v1', 'journal'))
        self.assertEqual((withdrawal['type'], withdrawal['affected_version'], withdrawal['manifestation']),
                         ('withdrawal', 'v1', 'preprint'))
        journal_types = {e['type'] for e in self.history['events']
                         if (e['affected_version'], e['manifestation']) == ('v1', 'journal')}
        self.assertEqual(journal_types, {'correction'})
        self.assertFalse(any(e['type'] == 'retraction' for e in self.history['events']))
        self.assertEqual(lead['resolution'], 'unresolved')

    def test_appending_preserves_original_and_prior_events(self):
        old = deepcopy(self.history)
        event = deepcopy(old['events'][0])
        event.update(id='notice-3', type='replacement', affected_version='v2', scope='full')
        self.history['events'].append(event)
        validate(self.history)
        self.assertEqual(self.history['original_version'], old['original_version'])
        self.assertEqual(self.history['versions'], old['versions'])
        self.assertEqual(self.history['events'][:-1], old['events'])

    def test_invalid_events_rejected(self):
        for field, value in [('type', 'misconduct'), ('affected_version', 'missing'), ('notice_date', 'bad')]:
            with self.subTest(field=field):
                history = deepcopy(self.history)
                history['events'][0][field] = value
                with self.assertRaises(ValueError):
                    validate(history)
        history = deepcopy(self.history)
        del history['events'][0]['issuer']
        with self.assertRaises(ValueError):
            validate(history)
        history = deepcopy(self.history)
        history['events'][2]['resolution'] = 'confirmed'
        with self.assertRaises(ValueError):
            validate(history)
