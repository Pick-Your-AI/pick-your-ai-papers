"""Boundary checks on fictional organizational observations, not real records."""
import json
from pathlib import Path
import unittest


class OrganizationFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent / "fixtures/paper-04-03/organizations.json").read_text())

    def test_declared_entity_kinds_and_sources(self):
        self.assertTrue(self.data["synthetic"])
        entities = {e["id"]: e for e in self.data["entities"]}
        self.assertEqual(len(entities), len(self.data["entities"]))
        self.assertEqual({e["kind"] for e in entities.values()}, {"institution", "department", "lab", "company", "consortium"})
        sources = {s["id"]: s for s in self.data["sources"]}
        for observation in self.data["observations"]:
            self.assertIn(observation["source"], sources)
            self.assertIn(observation["entity"], entities)
            if observation["host"] is not None:
                self.assertEqual(entities[observation["host"]]["kind"], "institution")

    def test_rename_move_and_unknown_boundary(self):
        old, new, other = self.data["observations"]
        self.assertEqual(old["entity"], new["entity"])
        self.assertNotEqual(old["name"], new["name"])
        self.assertNotEqual(old["host"], new["host"])
        self.assertLess(old["valid_until"], new["valid_from"])
        self.assertIsNone(new["valid_until"])
        self.assertNotEqual(old["entity"], other["entity"])
        self.assertEqual(old["name"], other["name"])
        self.assertIsNone(other["host"])

    def test_alias_is_scoped_by_issuer_and_history_preserved(self):
        bindings = {}
        for obs in self.data["observations"]:
            key = (obs["alias"]["issuer"], obs["alias"]["value"])
            if key in bindings:
                self.assertEqual(bindings[key], obs["entity"])
            bindings[key] = obs["entity"]
        self.assertEqual(len(bindings), 2)
        self.assertEqual(len(self.data["observations"]), 3)
        self.assertTrue(self.data["unresolved"])


if __name__ == "__main__":
    unittest.main()
