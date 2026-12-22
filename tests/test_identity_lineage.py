"""Offline checks for the fictional PAPER-03.01 Directive 29 fixture."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest


SOURCE_SHA256 = "31823be3d9e08df87c15c2f0d62aab5a415d92e92828c18ad696b3842feb765b"


def bind(index, key, value, label):
    previous = index.setdefault(key, value)
    if previous != value:
        raise ValueError(f"conflicting {label}: {key!r}")


def index_lineage(snapshots):
    revisions = {}
    manifestations = {}
    editions = {}
    artifacts = {}
    aliases = {}
    work_links = {}
    revision_work_links = {}

    for snapshot in snapshots:
        revision = snapshot["revision"]
        revision_id = revision["id"]
        bind(revisions, revision_id, revision, "revision")

        manifestation = snapshot["manifestation"]
        manifestation_id = manifestation["id"]
        if manifestation["revision_id"] != revision_id:
            raise ValueError(f"manifestation revision mismatch: {manifestation_id!r}")
        bind(manifestations, manifestation_id, manifestation, "manifestation")

        edition = snapshot["edition"]
        if edition["version"] != revision["version"]:
            raise ValueError(f"edition version mismatch: {edition['id']!r}")
        edition_record = {
            **edition,
            "manifestation_id": manifestation_id,
            "revision_id": revision_id,
            "source_snapshot": snapshot["snapshot_id"],
        }
        bind(editions, edition["id"], edition_record, "edition")

        declared_targets = {revision_id, manifestation_id, edition["id"]}
        for artifact in snapshot.get("artifacts", []):
            artifact_id = artifact["id"]
            if artifact["revision_id"] != revision_id:
                raise ValueError(f"artifact revision mismatch: {artifact_id!r}")
            bind(artifacts, artifact_id, artifact, "artifact")
            declared_targets.add(artifact_id)

        assertion = snapshot.get("work_assertion")
        if assertion and assertion["relation"] == "same_work":
            work_id = assertion["work_id"]
            bind(work_links, manifestation_id, work_id, "work assertion")
            bind(revision_work_links, revision_id, work_id, "revision work assertion")
            declared_targets.add(work_id)

        for alias in snapshot["aliases"]:
            target = alias["target"]
            if target not in declared_targets:
                raise ValueError(f"alias target absent from source declaration: {target!r}")
            alias_key = (snapshot["issuer"], alias["value"])
            bind(aliases, alias_key, target, "alias")

    return {
        "revisions": revisions,
        "manifestations": manifestations,
        "editions": editions,
        "artifacts": artifacts,
        "aliases": aliases,
        "work_links": work_links,
        "revision_work_links": revision_work_links,
    }


class LineageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = (Path(__file__).parent / "fixtures/paper-03-01/source-assertions.json").read_bytes()
        if sha256(source).hexdigest() != SOURCE_SHA256:
            raise ValueError("source-assertions.json SHA-256 differs from the fixture pin")
        fixture = json.loads(source)
        if fixture["fictional"] is not True or fixture["fixture_edition"] != "PAPER-03.01-d29-v2":
            raise ValueError("expected the declared fictional fixture edition")
        cls.snapshots = fixture["source_snapshots"]
        cls.lineage = index_lineage(cls.snapshots)

    def test_declared_canonical_work_has_distinct_revisions_and_manifestations(self):
        self.assertEqual(set(self.lineage["revisions"]), {
            "revision:preprint-v1",
            "revision:journal-v1",
            "revision:journal-v2",
        })
        self.assertEqual(set(self.lineage["manifestations"]), {
            "manifestation:preprint-v1",
            "manifestation:journal-v1",
            "manifestation:journal-v2",
        })
        self.assertEqual(self.lineage["work_links"], {
            "manifestation:preprint-v1": "work:fictional-23",
            "manifestation:journal-v1": "work:fictional-23",
            "manifestation:journal-v2": "work:fictional-23",
        })
        self.assertEqual(self.lineage["revision_work_links"], {
            "revision:preprint-v1": "work:fictional-23",
            "revision:journal-v1": "work:fictional-23",
            "revision:journal-v2": "work:fictional-23",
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
                self.assertEqual(edition["manifestation_id"], f"manifestation:journal-v{version}")
                self.assertEqual(edition["revision_id"], f"revision:journal-v{version}")
                self.assertEqual(edition["version"], f"v{version}")
                self.assertEqual(edition["source_snapshot"], f"fictional-journal-snapshot-{version}")

    def test_revision_and_artifact_layers_remain_distinct(self):
        artifacts = self.lineage["artifacts"]
        self.assertEqual(set(artifacts), {
            "artifact:preprint-v1-dataset",
            "artifact:journal-v2-supplement",
        })
        self.assertEqual(artifacts["artifact:preprint-v1-dataset"]["revision_id"], "revision:preprint-v1")
        self.assertEqual(artifacts["artifact:journal-v2-supplement"]["revision_id"], "revision:journal-v2")

    def test_legacy_aliases_keep_exact_targets(self):
        earlier_aliases = index_lineage(self.snapshots[:2])["aliases"]
        aliases = self.lineage["aliases"]
        self.assertEqual(len(earlier_aliases), 7)
        self.assertEqual(len(aliases), 11)
        for key, target in earlier_aliases.items():
            self.assertEqual(aliases[key], target)
        self.assertEqual(aliases[("fictional-archive", "Archive.Rev-023.v1")], "revision:preprint-v1")
        self.assertEqual(aliases[("fictional-archive", "Archive.Data-023.v1")], "artifact:preprint-v1-dataset")
        self.assertEqual(aliases[("fictional-journal", "Journal.Legacy.V1")], "edition:issue-v1")
        self.assertEqual(aliases[("fictional-journal", "Journal.IssueEntry.V2")], "edition:issue-v2")
        self.assertEqual(aliases[("fictional-journal", "Journal.Rev.V2")], "revision:journal-v2")
        self.assertEqual(aliases[("fictional-journal", "Journal.Supp.V2")], "artifact:journal-v2-supplement")

    def test_versionless_aliases_are_issuer_scoped(self):
        aliases = self.lineage["aliases"]
        self.assertEqual(aliases[("fictional-archive", "Record-023")], "manifestation:preprint-v1")
        self.assertEqual(aliases[("fictional-journal", "Record-023")], "manifestation:journal-v1")
        self.assertEqual(aliases[("fictional-journal", "IssueEntry-023")], "manifestation:journal-v2")
        self.assertEqual(aliases[("fictional-archive", "Archive.Work-023")], "work:fictional-23")
        self.assertNotIn(("fictional-journal", "record-023"), aliases)

    def test_title_match_without_equivalence_stays_unresolved(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[1].pop("work_assertion")
        snapshots[2]["work_assertion"]["relation"] = "extends"
        lineage = index_lineage(snapshots)
        self.assertEqual(lineage["work_links"], {"manifestation:preprint-v1": "work:fictional-23"})
        self.assertEqual(lineage["revision_work_links"], {"revision:preprint-v1": "work:fictional-23"})
        self.assertEqual(lineage["manifestations"], self.lineage["manifestations"])
        self.assertEqual(lineage["editions"], self.lineage["editions"])

    def test_same_title_with_different_declared_works_keeps_both(self):
        snapshots = deepcopy(self.snapshots)
        for snapshot in snapshots[1:]:
            snapshot["work_assertion"]["work_id"] = "work:fictional-related-23"
        lineage = index_lineage(snapshots)
        self.assertEqual(lineage["work_links"], {
            "manifestation:preprint-v1": "work:fictional-23",
            "manifestation:journal-v1": "work:fictional-related-23",
            "manifestation:journal-v2": "work:fictional-related-23",
        })
        self.assertEqual(lineage["revision_work_links"], {
            "revision:preprint-v1": "work:fictional-23",
            "revision:journal-v1": "work:fictional-related-23",
            "revision:journal-v2": "work:fictional-related-23",
        })

    def test_proceedings_extension_without_equivalence_is_unresolved(self):
        snapshots = deepcopy(self.snapshots[:1])
        proceedings = deepcopy(self.snapshots[0])
        proceedings["snapshot_id"] = "fictional-proceedings"
        proceedings["issuer"] = "fictional-conference"
        proceedings["revision"] = {"id": "revision:proceedings-v1", "version": "v1"}
        proceedings["manifestation"] = {
            "id": "manifestation:proceedings-v1",
            "revision_id": "revision:proceedings-v1",
            "kind": "proceedings",
            "title": "Index of Imaginary Issue Markers",
        }
        proceedings["edition"]["id"] = "edition:proceedings-v1"
        proceedings["artifacts"] = []
        proceedings["work_assertion"] = {"relation": "extends", "work_id": "work:fictional-23"}
        proceedings["aliases"] = []
        snapshots.append(proceedings)
        lineage = index_lineage(snapshots)
        self.assertIn("manifestation:proceedings-v1", lineage["manifestations"])
        self.assertIn("revision:proceedings-v1", lineage["revisions"])
        self.assertNotIn("manifestation:proceedings-v1", lineage["work_links"])
        self.assertNotIn("revision:proceedings-v1", lineage["revision_work_links"])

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

    def test_manifestation_spanning_revisions_is_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["manifestation"]["id"] = "manifestation:journal-v1"
        snapshots[2]["aliases"][0]["target"] = "manifestation:journal-v1"
        with self.assertRaisesRegex(ValueError, "conflicting manifestation"):
            index_lineage(snapshots)

        mismatched = deepcopy(self.snapshots)
        mismatched[2]["manifestation"]["revision_id"] = "revision:journal-v1"
        with self.assertRaisesRegex(ValueError, "manifestation revision mismatch"):
            index_lineage(mismatched)

    def test_reused_revision_id_is_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["revision"]["id"] = "revision:journal-v1"
        snapshots[2]["manifestation"]["revision_id"] = "revision:journal-v1"
        snapshots[2]["artifacts"][0]["revision_id"] = "revision:journal-v1"
        snapshots[2]["aliases"][2]["target"] = "revision:journal-v1"
        with self.assertRaisesRegex(ValueError, "conflicting revision"):
            index_lineage(snapshots)

    def test_artifact_reassigned_across_revisions_is_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["artifacts"].append({
            "id": "artifact:preprint-v1-dataset",
            "revision_id": "revision:journal-v2",
            "kind": "dataset",
            "version": "1.0",
        })
        with self.assertRaisesRegex(ValueError, "conflicting artifact"):
            index_lineage(snapshots)

    def test_conflicting_work_assertions_are_rejected(self):
        snapshots = deepcopy(self.snapshots)
        snapshots[2]["manifestation"]["id"] = "manifestation:journal-v1"
        snapshots[2]["manifestation"]["revision_id"] = "revision:journal-v1"
        snapshots[2]["revision"] = deepcopy(snapshots[1]["revision"])
        snapshots[2]["edition"] = {"id": "edition:issue-v1-dup", "issue": "Fictional-Issue-01", "version": "v1"}
        snapshots[2]["artifacts"] = []
        snapshots[2]["aliases"] = []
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
