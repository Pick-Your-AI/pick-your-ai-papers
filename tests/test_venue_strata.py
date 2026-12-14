"""Check distinct search and screening counts for fictional venue strata."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('venue_strata', Path(__file__).parent / 'fixtures/paper-18.02/venue_strata.py')
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)


class VenueStrataTest(unittest.TestCase):
    def test_observed_and_missing_strata(self):
        result = fixture.example()
        journal = result['Imaginary Journal']
        self.assertEqual(journal['search'], {'observed': 2, 'roster': 2})
        self.assertEqual(journal['screening'], {'excluded': 1, 'screened': 2})
        workshop = result['Imaginary Workshop']
        self.assertEqual(workshop['source_status'], 'missing')
        self.assertEqual(workshop['search'], {'observed': None, 'roster': 2})
        self.assertEqual(workshop['screening'], {'excluded': None, 'screened': None})
        self.assertIsNone(workshop['source_observed_rows'])
        self.assertEqual(workshop['processed_counts'], {'observed': 0, 'excluded': 0, 'screened': 0})
        empty = result['Imaginary Empty Venue']
        self.assertEqual(empty['source_status'], 'available')
        self.assertEqual(empty['source_observed_rows'], 0)
        self.assertEqual(empty['search'], {'observed': 0, 'roster': 2})
        self.assertEqual(empty['screening'], {'excluded': 0, 'screened': 0})
        self.assertIsNone(workshop['global_denominator'])


if __name__ == '__main__':
    unittest.main()
