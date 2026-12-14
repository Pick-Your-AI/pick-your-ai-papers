import unittest
from scripts.identifier_normalization import normalize


class IdentifierNormalizationTests(unittest.TestCase):
    def test_recognized_and_idempotent(self):
        cases = [('doi', ' DOI:10.9999/Example.A ' , '10.9999/example.a'),
                 ('doi', '10.9999/a://b', '10.9999/a://b'),
                 ('doi', 'https://doi.org/10.9999%2FExample%2E1', '10.9999/example.1'),
                 ('arxiv', 'arXiv:2501.12345v2', '2501.12345v2'),
                 ('arxiv', 'https://arxiv.org/abs/hep-th/9901001v3', 'hep-th/9901001v3'),
                 ('repository', 'https://github.com/Fictional-Org/Sample_Repo', 'fictional-org/sample_repo')]
        for kind, raw, expected in cases:
            with self.subTest(raw=raw):
                r = normalize(kind, raw)
                self.assertEqual((r['status'], r['canonical'], r['raw'], r['rule_version']), ('recognized', expected, raw, '1'))
                self.assertEqual(normalize(kind, expected)['canonical'], expected)
        self.assertEqual(normalize('arxiv', '2501.12345v2')['base'], '2501.12345')
        self.assertEqual(normalize('arxiv', '2501.12345v2')['version'], 2)
        self.assertIsNone(normalize('arxiv', '2501.12345')['version'])

    def test_unknown_unrecognized_and_invalid(self):
        self.assertEqual(normalize('doi', None)['status'], 'unknown')
        self.assertEqual(normalize('doi', '  ')['status'], 'unknown')
        for kind, raw in [('doi', '10.bad/value'), ('doi', '10.9999/é'), ('arxiv', '2501.12345v0'), ('repository', 'a/b/c')]:
            self.assertEqual(normalize(kind, raw)['status'], 'invalid')
        self.assertEqual(normalize('other', 'symbolic/value')['status'], 'unrecognized')
        for kind, raw in [('doi', 'https://doi.org:/10.9999/x'),
                          ('doi', 'https://doi.org///10.9999/x'),
                          ('doi', '10.9999/%ZZ'),
                          ('doi', 'https://doi.org/10.9999/%25ZZ'),
                          ('arxiv', 'https://arxiv.org/abs%2F2501.12345v2'),
                          ('repository', 'https://github.com/owner%2Frepo')]:
            with self.subTest(raw=raw):
                self.assertEqual(normalize(kind, raw)['status'], 'invalid')
        for raw in ['symbol' + chr(10), chr(9), 'https://doi.org/10.9999/%0A', 'https://doi.org/10.9999/%ZZ', 'https://doi.org/10.9999/x?', 'https://doi.org/10.9999/x#']:
            self.assertEqual(normalize('doi', raw)['status'], 'invalid')



if __name__ == '__main__':
    unittest.main()
