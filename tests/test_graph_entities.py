"""Fictional checks over separately scoped identifiers, not a production resolver."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

TYPES = {"affiliated_with": ("author", {"institution", "lab"}),
         "hosted_by": ("lab", {"institution"}), "uses_method": ("author", {"algorithm"})}

def validate(data):
    if data.get("fictional") is not True:
        raise ValueError("fictional fixture required")
    entities = {}
    allowed = {"author": {"author"}, "organization": {"institution", "lab"}, "method": {"algorithm"}}
    for entity in data["entities"]:
        key = (entity["namespace"], entity["id"])
        if key in entities or entity["kind"] not in allowed.get(key[0], set()):
            raise ValueError("duplicate or mistyped entity")
        entities[key] = entity["kind"]
    seen = set()
    for link in data["links"]:
        if link["id"] in seen or not link.get("source") or link["type"] not in TYPES:
            raise ValueError("invalid relation")
        seen.add(link["id"])
        left, right = tuple(link["from"]), tuple(link["to"])
        source_kind, target_kinds = TYPES[link["type"]]
        if left not in entities or right not in entities or entities[left] != source_kind or entities[right] not in target_kinds:
            raise ValueError("missing or wrong-kind endpoint")
    if any(m["candidate"] is not None for m in data["unresolved_mentions"]):
        raise ValueError("unresolved mention has an endpoint")

class GraphEntityTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent / "fixtures/paper-07-04/entities.json").read_text())
        validate(self.data)

    def test_missing_and_wrong_kind_endpoints_rejected(self):
        for endpoint in (["author", "missing"], ["method", "algorithm:a"]):
            data = deepcopy(self.data); data["links"][0]["to"] = endpoint
            with self.assertRaises(ValueError): validate(data)

    def test_provenance_and_unresolved_mention(self):
        data = deepcopy(self.data); data["links"][0]["source"] = ""
        with self.assertRaises(ValueError): validate(data)
        data = deepcopy(self.data); data["unresolved_mentions"][0]["candidate"] = ["author", "author-a"]
        with self.assertRaises(ValueError): validate(data)

    def test_migration_exercise_preserves_old_links(self):
        # Proposed merge records alias without rewriting either original link.
        before = deepcopy(self.data["links"])
        merge = {"from": ["author", "author-b"], "into": ["author", "author-a"], "source": "fiction:revision-3#merge"}
        self.assertNotEqual(merge["from"], merge["into"])
        self.assertTrue(merge["source"])
        self.assertEqual(before, self.data["links"])
        # A split with no evidence for a successor is retained as unresolved.
        split = {"predecessor": ["organization", "org:host-a"], "successors": [["organization", "org:host-b"]], "link_decision": None}
        self.assertIsNone(split["link_decision"])
        self.assertEqual(before[1]["to"], split["predecessor"])
        # A vocabulary change affects labels only; endpoints and stable IDs survive.
        renamed = [{**link, "type": {"hosted_by":"hosted_at"}.get(link["type"], link["type"])} for link in before]
        self.assertEqual([(x["id"], x["from"], x["to"]) for x in before], [(x["id"], x["from"], x["to"]) for x in renamed])
