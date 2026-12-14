"""Fictional retention exercise; no real source or corpus is represented."""
import unittest


def retain(record):
    return {
        "original_title": record.get("original_title"),
        "translation": record.get("translation"),
        "source": record.get("source"),
        "publication_types": tuple(record.get("publication_types", ())),
        "subject_axes": {axis: None for axis in ("domain", "task", "modality", "method")},
        "ai_relevance": None,
        "clinical_effectiveness": None,
        "regulatory_suitability": None,
    }


class FictionalSourceTransferTest(unittest.TestCase):
    def test_types_are_retained_without_inferred_clinical_claims(self):
        types = (("Fictional Review", "FIX-1"), ("Unmapped", "FIX-UNKNOWN"))
        result = retain({"publication_types": types})
        self.assertEqual(result["publication_types"], types)
        for key in ("ai_relevance", "clinical_effectiveness", "regulatory_suitability"):
            self.assertIsNone(result[key])

    def test_original_and_translation_are_distinct(self):
        original = "  Luma fictive cafe\u0301  "
        translation = {"text": "Fictional title", "provenance": "invented translator"}
        result = retain({"original_title": original, "translation": translation})
        self.assertEqual(result["original_title"].encode(), original.encode())
        self.assertEqual(result["translation"], translation)
        self.assertIsNone(retain({"translation": translation})["original_title"])

    def test_source_type_and_unknown_axes_are_separate(self):
        result = retain({"source": "FIX-SOURCE", "publication_types": (("FIX-TYPE", "FIX-2"),)})
        self.assertEqual(result["source"], "FIX-SOURCE")
        self.assertEqual(result["publication_types"], (("FIX-TYPE", "FIX-2"),))
        self.assertEqual(result["subject_axes"], dict.fromkeys(("domain", "task", "modality", "method")))


if __name__ == "__main__":
    unittest.main()
