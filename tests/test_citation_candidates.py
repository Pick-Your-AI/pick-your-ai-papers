import unittest

from scripts.citation_candidates import compare


class CitationCandidatesTest(unittest.TestCase):
    def test_ambiguity_and_missing_identifier(self):
        ref = {"title": "The Imaginary Orchard", "author": "A. Example", "year": "2042"}
        candidates = [dict(ref), {**ref, "venue": "Fictional Review"}]
        result = compare(ref, candidates)
        self.assertEqual(len(result), 2)
        self.assertTrue(all(r["fields"]["identifier"] == "unknown" for r in result))
        self.assertTrue(all(r["fields"]["title"] == "equal" for r in result))

    def test_truncation_translation_and_noisy_year_are_conflicts(self):
        ref = {"title": "Imaginary Orchard", "author": "A. Example et al.", "year": "circa 2042"}
        candidate = {"title": "Jardin imaginaire", "author": "A. Example, B. Sample", "year": "2042"}
        fields = compare(ref, [candidate])[0]["fields"]
        self.assertEqual([fields[k] for k in ("title", "author", "year")], ["conflict"] * 3)

    def test_unmatched_plausible_reference_stays_unresolved(self):
        ref = {"title": "A Plausible Fictional Paper", "year": "2042", "identifier": "fiction:ref"}
        candidates = [
            {"title": "A Different Fictional Paper", "year": "2041", "identifier": "fiction:other"},
            {"title": "Another Imagined Study", "year": "2043", "identifier": "fiction:third"},
        ]
        results = compare(ref, candidates)
        self.assertEqual([r["candidate"] for r in results], candidates)
        for result in results:
            self.assertEqual([result["fields"][k] for k in ("title", "year", "identifier")], ["conflict"] * 3)
            self.assertNotIn("selected", result)

    def test_unsupported_shapes_are_invalid_not_missing(self):
        fields = compare({"year": 2042, "author": ["A. Example"]}, [{"year": "2043", "author": "A. Example"}])[0]["fields"]
        self.assertEqual(fields["year"], "invalid")
        self.assertEqual(fields["author"], "invalid")
        self.assertEqual(fields["venue"], "unknown")

    def test_conflicts_are_preserved_and_inputs_unchanged(self):
        ref = {"title": "Example", "identifier": "fiction:a"}
        candidate = {"title": "example", "identifier": "fiction:b"}
        result = compare(ref, [candidate])[0]
        self.assertEqual(result["fields"]["identifier"], "conflict")
        self.assertEqual(result["candidate"], candidate)
        self.assertEqual(ref["identifier"], "fiction:a")


if __name__ == "__main__":
    unittest.main()
