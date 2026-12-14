"""Synthetic boundary checks for the proposed PAPER-03.03 lineage model."""
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import unittest


def validate(fixture):
    revisions = {r["id"]: r for r in fixture["revisions"]}
    works = set(fixture["works"])
    if len(revisions) != len(fixture["revisions"]):
        raise ValueError("duplicate revision")
    for revision in revisions.values():
        if revision["work"] not in works:
            raise ValueError("unknown work")
        dates = {key: date.fromisoformat(revision[key]) if revision[key] else None
                 for key in ("first_posted", "revised", "accepted", "published")}
        # A revision can follow publication; only compare events with an
        # unambiguous ordering in this fictional example.
        for earlier, later in (("first_posted", "revised"),
                               ("first_posted", "accepted"),
                               ("accepted", "published")):
            if dates[earlier] and dates[later] and dates[earlier] > dates[later]:
                raise ValueError("reversed dates")
    edges = {key: [] for key in revisions}
    for relation in fixture["relations"]:
        kind, source, target = relation["type"], relation["from"], relation["to"]
        if not relation["evidence"]:
            raise ValueError("missing evidence")
        if kind == "supersedes" and source in revisions and target in revisions:
            if revisions[source]["work"] != revisions[target]["work"]:
                raise ValueError("supersession crosses works")
            edges[source].append(target)
        elif kind == "is-version-of" and source in revisions and target == revisions[source]["work"]:
            pass
        elif kind == "is-extended-by" and source in works and target in works and source != target:
            pass
        else:
            raise ValueError("invalid relation")
    def visit(node, active, done):
        if node in active:
            raise ValueError("circular supersession")
        if node in done:
            return
        active.add(node)
        for target in edges[node]:
            visit(target, active, done)
        active.remove(node)
        done.add(node)
    done = set()
    for node in edges:
        visit(node, set(), done)
    for item in fixture["claims"] + fixture["corrections"]:
        if item["revision"] not in revisions or not item["evidence"]:
            raise ValueError("unscoped assertion")


class VersionLineageTests(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads((Path(__file__).parent / "fixtures/paper-03-03/lineage.json").read_text())
        self.assertTrue(self.fixture["synthetic"])

    def test_distinct_relations_and_version_scoped_assertions(self):
        validate(self.fixture)
        self.assertEqual({r["type"] for r in self.fixture["relations"]},
                         {"supersedes", "is-version-of", "is-extended-by"})
        self.assertEqual(self.fixture["claims"][0]["revision"], "v1")
        self.assertEqual(self.fixture["corrections"][0]["revision"], "v1")
        self.assertNotEqual(self.fixture["revisions"][1]["work"], self.fixture["revisions"][2]["work"])
        self.assertEqual(self.fixture["conflicts"][0]["status"], "unresolved")
        self.assertEqual(len(self.fixture["conflicts"][0]["values"]), 2)

    def test_reversed_dates_rejected(self):
        self.fixture["revisions"][1]["published"] = "2019-01-01"
        with self.assertRaisesRegex(ValueError, "reversed dates"):
            validate(self.fixture)

    def test_post_publication_revision_is_allowed(self):
        self.fixture["revisions"][1]["revised"] = "2020-05-01"
        validate(self.fixture)

    def test_cycle_rejected(self):
        edge = deepcopy(self.fixture["relations"][0])
        edge["from"], edge["to"] = edge["to"], edge["from"]
        self.fixture["relations"].append(edge)
        with self.assertRaisesRegex(ValueError, "circular supersession"):
            validate(self.fixture)

    def test_adding_fixture_revision_preserves_claim_reference(self):
        before = deepcopy(self.fixture["claims"])
        self.fixture["revisions"].append({"id": "v3", "work": "work-a", "first_posted": None,
                                           "revised": None, "accepted": None, "published": None})
        self.fixture["relations"].append({"type": "supersedes", "from": "v3", "to": "v2", "evidence": "fictional-source-6"})
        validate(self.fixture)
        self.assertEqual(self.fixture["claims"], before)
        self.assertEqual(before[0]["revision"], "v1")
