"""Search consequences for invented source-scoped alias assertions."""
import json
from pathlib import Path
import unittest


class AliasFixtureTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent / "fixtures/paper-12-06/aliases.json").read_text())

    def candidates(self, name):
        return {a["target"] for a in self.data["assertions"] if a["name"] == name}

    def test_names_and_ambiguity(self):
        self.assertEqual(self.candidates("Moss Step"), {"algorithm:a"})
        self.assertEqual(self.candidates("Moss Walk"), {"algorithm:a"})
        self.assertEqual(self.candidates("Shared Name"), {"algorithm:a", "algorithm:b"})
        self.assertEqual(self.candidates("Moss"), set())

    def test_provenance_and_translation_uncertainty(self):
        self.assertTrue(self.data["fictional"])
        for a in self.data["assertions"]:
            source = self.data["sources"][a["source"]]
            self.assertTrue(source["date"] and source["language"] == a["language"])
            self.assertEqual(a["locator"], f'/sources/{a["source"]}/statement')
        translated = next(a for a in self.data["assertions"] if a["usage"] == "translated")
        self.assertEqual(translated["certainty"], "uncertain")
