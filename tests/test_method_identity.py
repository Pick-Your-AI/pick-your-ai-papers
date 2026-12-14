"""Bounded consistency checks for invented method identity assertions."""
from copy import deepcopy
import json
from pathlib import Path
import unittest


def index_fixture(data):
    if data.get("fictional") is not True:
        raise ValueError("fixture must be fictional")
    entities = {}
    for entity in data["entities"]:
        if entity["id"] in entities or not entity["id"].startswith(entity["kind"].replace("training_recipe", "recipe") + ":"):
            raise ValueError("duplicate or mistyped identity")
        entities[entity["id"]] = entity
    for entity in entities.values():
        if "parent" in entity and (entity["parent"] not in entities or entities[entity["parent"]]["kind"] != entity["kind"] or not entity.get("parent_evidence")):
            raise ValueError("unsupported parent")
    names = {}
    for assertion in data["names"]:
        if assertion["target"] not in entities or not assertion.get("evidence"):
            raise ValueError("unsupported name")
        names.setdefault(assertion["name"], set()).add(assertion["target"])
    return entities, names


class MethodIdentityTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent / "fixtures/paper-06-01/conflicts.json").read_text())
        self.entities, self.names = index_fixture(self.data)

    def test_rename_and_ambiguity(self):
        self.assertEqual(self.names["Moss Step"], self.names["Moss Walk"])
        self.assertEqual(self.names["Shared Name"], {"algorithm:a", "algorithm:b"})

    def test_variant_and_artifact_boundaries(self):
        self.assertEqual(self.entities["algorithm:a2"]["parent"], "algorithm:a")
        self.assertNotEqual(self.entities["algorithm:a2"]["id"], self.entities["algorithm:a"]["id"])
        self.assertEqual({e["id"] for e in self.entities.values() if e["kind"] == "algorithm"}, {"algorithm:a", "algorithm:b", "algorithm:a2"})

    def test_missing_evidence_and_parent_are_rejected(self):
        data = deepcopy(self.data)
        data["names"][0]["evidence"] = ""
        with self.assertRaises(ValueError):
            index_fixture(data)
        data = deepcopy(self.data)
        data["entities"][2]["parent"] = "artifact:release"
        with self.assertRaises(ValueError):
            index_fixture(data)

    def test_duplicate_or_mistyped_ids_are_rejected(self):
        data = deepcopy(self.data)
        data["entities"].append(deepcopy(data["entities"][0]))
        with self.assertRaises(ValueError):
            index_fixture(data)
        data = deepcopy(self.data)
        data["entities"][0]["kind"] = "architecture"
        with self.assertRaises(ValueError):
            index_fixture(data)
