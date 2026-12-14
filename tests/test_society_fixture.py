"""Arithmetic checks for an invented measurement example, not research validation."""
from fractions import Fraction
from pathlib import Path
import unittest


class SocietyFixtureTests(unittest.TestCase):
    def test_conflicting_rates_and_consistent_counts(self):
        groups = [(10, 6, 5, 4), (10, 4, 5, 4)]
        for total, assigned, preferred, both in groups:
            self.assertLessEqual(both, min(assigned, preferred))
            self.assertLessEqual(assigned + preferred - both, total)
        self.assertEqual(Fraction(1, 5), Fraction(6, 10) - Fraction(4, 10))
        self.assertEqual(Fraction(0), Fraction(4, 5) - Fraction(4, 5))
        document = (Path(__file__).resolve().parents[1] / 'research/domains/human-safety-society.md').read_text()
        self.assertIn('6/10 and 4/10', document)
        self.assertIn('4/5 and 4/5', document)
        self.assertIn('three participants', document)


if __name__ == '__main__':
    unittest.main()
