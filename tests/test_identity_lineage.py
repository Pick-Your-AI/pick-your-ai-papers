"""Offline checks for the fictional PAPER-03.01 Directive 29 fixture."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest


SOURCE_SHA256 = "b4a134f2a159f1b6801cb35ef3bb7ec978ff78b20d3b20699aa4bdab20a4aaa3"


def bind(index, key, value, label):
    previous = index.setdefault(key, value)
    if previous != value:
        raise ValueError(f"conflicting {label}: {key!r}")


def index_lineage(snapshots):
    manifestations = {}
    editions = {}
    aliases = {}
    work_links = {}

    for snapshot in snapshots:
        manifestation = snapshot["manifestation"]
        manifestation_id = manifestation["id"]
        bind(manifestations, manifestation_id, manifestation, "manifestation")

        edition = snapshot["edition"]
        edition_record = {
            **edition,
            "manifestation_id": manifestation_id,
            "source_snapshot": snapshot["snapshot_id"],
        }
        bind(editions, edition["id"], edition_record, "edition")

        declared_targets = {manifestation_id, edition["id"]}
        assertion = snapshot.get("work_assertion")
        if assertion and assertion["relation"] == "same_work":
            work_id = assertion["work_id"]
            bind(work_links, manifestation_id, work_id, "work assertion")
            declared_targets.add(work_id)

        for alias in snapshot["aliases"]:
            target = alias["target"]
            if target not in declared_targets:
                raise ValueError(f"alias target absent from source declaration: {target!r}")
            alias_key = (snapshot["issuer"], alias["value"])
            bind(aliases, alias_key, target, "alias")

    return {
        "manifestations": manifestations,
        "editions": editions,
        "aliases": aliases,
        "work_links": work_links,
    }


class LineageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = (Path(__file__).parent / "fixtures/paper-03-01/source-assertions.json").read_bytes()
        if sha256(source).hexdigest() != SOURCE_SHA256:
            raise ValueError("source-assertions.json SHA-256 differs from the fixture pin")
        fixture = json.loads(source)
        if fixture["fictional"] is not True or fixture["fixture_edition"] != "PAPER-03.01-d29-v1":
            raise ValueError("expected the declared fictional fixture edition")
        cls.snapshots = fixture["source_snapshots"]
        cls.lineage = index_lineage(cls.snapshots)

    def test_declared_canonical_work_has_two_manifestations(self):
        self.assertEqual(set(self.lineage["manifestations"]), {
            "manifestation:preprint",
            "manifestation:journal",
        })
        self.assertEqual(self.lineage["work_links"], {
            "manifestation:preprint": "work:fictional-23",
            "manifestation:journal": "work:fictional-23",
        })

    def test_distinct_issue_versions_have_distinct_ids_and_sources(self):
        editions = self.lineage["editions"]
        self.assertEqual(set(editions), {
            "edition:preprint-v1",
            "edition:issue-v1",
            "edition:issue-v2",
        })
        for version in (1, 2):
            with self.subTest(version=version):
                edition = editions[f"edition:issue-v{version}"]
                self.assertEqual(edition["issue"], "Fictional-Issue-01")
                self.assertEqual(edition["manifestation_id"], "manifestation:journal")
                self.assertEqual(edition["version"], f"v{version}")
                self.assertEqual(edition["source_snapshot"], f"fictional-journal-snapshot-{version}")

    def test_legacy_aliases_keep_exact_targets(self):
        earlier_aliases = index_lineage(self.snapshots[:2])["aliases"]
        aliases = self.lineage["aliases"]
        self.assertEqual(len(earlier_aliases), 5)
        self.assertEqual(len(aliases), 7)
        for key, target in earlier_aliases.items():
            self.assertEqual(aliases[key], target)
        self.assertEqual(aliases[("fictional-journal", "Journal.Legacy.V1")], "edition:issue-v1")
        self.assertEqual(aliases[("fictional-journal", "Journal.IssueEntry.V2")], "edition:issue-v2")

    def test_versionless_aliases_are_issuer_scoped(self):
        aliases = self.lineage["aliases"]
        self.assertEqual(aliases[("fictional-archive", "Record-023")], "manifestation:preprint")
        self.assertEqual(aliases[("fictional-journal", "Record-023")], "manifestation:journal")
        self.assertEqual(aliases[("fictional-journal", "IssueEntry-023")], "manifestation:journal")
        self.assertEqual(aliases[("fictional-archive", "Archive.Work-023")], "work:fictional-23")
        self.assertNotIn(("fictional-journal", "record-023"), aliases)

    def test_title_match_without_equivalence_stays_unresolved(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[1].pop("work_assertion")
        snapshots[2]["work_assertion"]["relation"] = "extends"
        lineage = index_lineage(snapshots)
        self.assertEqual(lineage["work_links"], {"manifestation:preprint": "work:fictional-23"})
        self.assertEqual(lineage["manifestations"], self.lineage["manifestations"])
        self.assertEqual(lineage["editions"], self.lineage["editions"])

    def test_same_title_with_different_declared_works_keeps_both(self):
        snapshots = deepcopy(self.snapshots)
        for snapshot in snapshots[1:]:
            snapshot["work_assertion"]["work_id"] = "work:fictional-related-23"
        self.assertEqual(index_lineage(snapshots)["work_links"], {
            "manifestation:preprint": "work:fictional-23",
            "manifestation:journal": "work:fictional-related-23",
        })

    def test_proceedings_extension_without_equivalence_is_unresolved(self):
        snapshots = deepcopy(self.snapshots[:1])
        proceedings = deepcopy(self.snapshots[0])
        proceedings["snapshot_id"] = "fictional-proceedings"
        proceedings["issuer"] = "fictional-conference"
        proceedings["manifestation"]["id"] = "manifestation:proceedings"
        proceedings["manifestation"]["kind"] = "proceedings"
        proceedings["edition"]["id"] = "edition:proceedings-v1"
        proceedings["work_assertion"] = {"relation": "extends", "work_id": "work:fictional-23"}
        proceedings["aliases"] = []
        snapshots.append(proceedings)
        lineage = index_lineage(snapshots)
        self.assertIn("manifestation:proceedings", lineage["manifestations"])
        self.assertNotIn("manifestation:proceedings", lineage["work_links"])

    def test_alias_retarget_is_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["aliases"].append({"value": "Journal.Legacy.V1", "target": "edition:issue-v2"})
        with self.assertRaisesRegex(ValueError, "conflicting alias"):
            index_lineage(snapshots)

    def test_reused_edition_id_is_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["edition"]["id"] = "edition:issue-v1"
        with self.assertRaisesRegex(ValueError, "conflicting edition"):
            index_lineage(snapshots)

    def test_conflicting_work_assertions_are_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["work_assertion"]["work_id"] = "work:fictional-conflict-23"
        with self.assertRaisesRegex(ValueError, "conflicting work assertion"):
            index_lineage(snapshots)

    def test_unasserted_alias_target_is_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["aliases"].append({"value": "Unasserted.Key", "target": "edition:fictional-missing"})
        with self.assertRaisesRegex(ValueError, "alias target absent from source declaration"):
            index_lineage(snapshots)


if __name__ == "__main__":
    unittest.main()
