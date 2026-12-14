"""Synthetic disclosure boundary examples, not a production validator."""
import json
from pathlib import Path
import unittest


class DisclosureFixtureTest(unittest.TestCase):
    def test_unknown_dispute_and_correction_remain_distinct(self):
        path = Path(__file__).parent / 'fixtures/paper-04-06/disclosures.json'
        fixture = json.loads(path.read_text())
        self.assertTrue(fixture['synthetic'])
        original, unknown, correction = fixture['assertions']
        self.assertEqual(unknown['status'], 'unknown')
        self.assertIsNone(unknown['entity'])
        self.assertEqual(original['entity']['match'], 'disputed')
        self.assertIsNone(original['entity']['id'])
        self.assertEqual(correction['corrects'], original['id'])
        self.assertEqual(correction['work'], original['work'])
        self.assertNotEqual(correction['grant']['value'], original['grant']['value'])
        for assertion in fixture['assertions']:
            self.assertTrue(assertion['source'] and assertion['observed'])
            if assertion['grant']:
                self.assertEqual(assertion['grant']['evidence'], assertion['source'])
                self.assertTrue(assertion['grant']['issuer'])
            if assertion['entity']:
                self.assertEqual(assertion['entity']['evidence'], assertion['source'])


if __name__ == '__main__':
    unittest.main()
