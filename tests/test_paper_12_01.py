"""Regression tests for PAPER-12.01's fictional timeline exercise."""

from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_fictional_timeline.py"
FIXTURE = ROOT / "tests" / "fixtures" / "paper_12_01"
sys.path.insert(0, str(SCRIPT.parent))

from check_fictional_timeline import date_limits, evaluate


class TimelineTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix="paper-12-01-fixture-")
        self.addCleanup(scratch.cleanup)
        self.fixture = Path(scratch.name) / "fixture"
        shutil.copytree(FIXTURE, self.fixture)
        self.timeline = json.loads((FIXTURE / "timeline.json").read_text())

    def write_timeline(self):
        (self.fixture / "timeline.json").write_text(json.dumps(self.timeline), encoding="utf-8")

    def candidate(self, milestone_id):
        return next(row for row in self.timeline["milestones"] if row["id"] == milestone_id)

    def result(self):
        self.write_timeline()
        return evaluate(self.fixture)

    def run_cli(self):
        return subprocess.run(
            [sys.executable, "-IB", str(SCRIPT), str(self.fixture)],
            check=False,
            capture_output=True,
            text=True,
        )

    @staticmethod
    def indexed_rows(result):
        return {row["id"]: row for row in result["milestones"]}

    def test_cli_produces_fictional_readback(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), evaluate(self.fixture))
        self.assertEqual(json.loads(result.stdout)["mode"], "fictional")

    def test_each_event_kind_has_its_own_bounded_earliest(self):
        chronology = self.result()["chronology"]
        self.assertEqual(
            {kind: summary["earliest_indexed"] for kind, summary in chronology.items()},
            {
                "publication": "pocket-paper",
                "release": "slate-release",
                "adoption": "slate-adoption",
                "retrospective_recognition": "slate-retrospective",
            },
        )
        self.assertIn("declared sample", chronology["publication"]["scope"])

    def test_indexed_dates_preserve_source_precision(self):
        rows = self.indexed_rows(self.result())
        self.assertEqual(rows["slate-paper"]["indexed_date"], "1931")
        self.assertEqual(rows["pocket-paper"]["indexed_date"], "1930-08")
        self.assertEqual(rows["slate-release"]["indexed_date"], "1932-04-01")
        self.assertEqual(rows["slate-adoption"]["indexed_date"], ["1935-02-05", "1935-04-20"])
        self.assertIsNone(rows["silt-paper"]["indexed_date"])
        self.assertEqual(rows["silt-paper"]["placement"], "undated")

    def test_calendar_comparisons_use_inclusive_limits(self):
        self.assertEqual(date_limits("1932-02"), (date(1932, 2, 1), date(1932, 2, 29)))
        self.assertEqual(date_limits("1931"), (date(1931, 1, 1), date(1931, 12, 31)))
        self.assertEqual(
            date_limits(["1935-02-05", "1935-04-20"]),
            (date(1935, 2, 5), date(1935, 4, 20)),
        )

    def test_invalid_dates_rejected(self):
        for invalid in ("1931-02-29", "1931-13", "1931-2", "1931\n", "0000",
                        ["1935-04-20", "1935-02-05"], ["1935", "1936"], 1931):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                date_limits(invalid)

    def test_anchor_reads_exact_source_and_independent_locator(self):
        report = self.indexed_rows(self.result())["slate-paper"]["reports"][0]
        self.assertEqual(report["verification"], "independent_match")
        self.assertEqual(report["source"]["locator"], "issue 4, publication-year column")
        self.assertEqual(report["corroborating_source"]["source"], "Lintel Historical Bibliography")
        self.assertNotEqual(report["source"]["origin_group"], report["corroborating_source"]["origin_group"])

    def test_mirror_of_earlier_source_cannot_count_as_independent(self):
        result = self.result()
        gorge = self.indexed_rows(result)["gorge-paper"]
        report = gorge["reports"][0]
        self.assertEqual(report["date"], "1930-01")
        self.assertEqual(report["verification"], "same_origin")
        self.assertEqual(report["source"]["origin_group"], report["corroborating_source"]["origin_group"])
        self.assertEqual(gorge["placement"], "unverified_date")
        self.assertIn("gorge-paper", result["chronology"]["publication"]["unplaced"])
        self.assertEqual(result["chronology"]["publication"]["earliest_indexed"], "pocket-paper")

    def test_near_matching_anchors_cannot_be_borrowed(self):
        candidates = {
            "slate-paper": ("slate-other-revision", "slate-other-event", "slate-other-date"),
            "slate-adoption": ("adoption-other-actor",),
        }
        for milestone, anchors in candidates.items():
            report = self.candidate(milestone)["reports"][0]
            original = report["corroboration"]
            for anchor in anchors:
                with self.subTest(milestone=milestone, anchor=anchor):
                    report["corroboration"] = anchor
                    row = self.indexed_rows(self.result())[milestone]
                    self.assertEqual(row["reports"][0]["verification"], "corroboration_mismatch")
                    self.assertEqual(row["placement"], "unverified_date")
            report["corroboration"] = original

    def test_independent_anchor_does_not_repair_mismatched_primary(self):
        self.candidate("slate-paper")["reports"][0]["primary"] = "river"
        row = self.indexed_rows(self.result())["slate-paper"]
        self.assertEqual(row["reports"][0]["verification"], "primary_mismatch")
        self.assertEqual(row["placement"], "source_unverified")

    def test_single_source_reports_stay_visible_and_unplaced(self):
        self.candidate("slate-paper")["reports"][0]["corroboration"] = None
        row = self.indexed_rows(self.result())["slate-paper"]
        self.assertEqual(row["reports"][0]["verification"], "single_source")
        self.assertEqual(row["reports"][0]["date"], "1931")
        self.assertEqual(row["placement"], "unverified_date")

    def test_conflicting_reports_stay_visible_even_without_second_corroboration(self):
        reports = self.candidate("grove-release")["reports"]
        for second_source in ("grove-b-corroboration", None):
            with self.subTest(second_source=second_source):
                reports[1]["corroboration"] = second_source
                row = self.indexed_rows(self.result())["grove-release"]
                self.assertEqual(row["placement"], "disputed_dates")
                self.assertEqual([report["date"] for report in row["reports"]], ["1934-09", "1935-01"])
                self.assertIsNone(row["indexed_date"])

    def test_overlapping_reports_do_not_gain_unsupported_precision(self):
        primary_path = self.fixture / "primary.json"
        primary = json.loads(primary_path.read_text())
        primary["observations"]["slate-alt"] = {
            "source": "Fictional dock clipping",
            "origin_group": "dock-clippings",
            "locator": "clipping 42, month estimate",
            "assertion": {**primary["observations"]["slate"]["assertion"], "date": "1931-06"},
        }
        written = json.dumps(primary).encode()
        primary_path.write_bytes(written)
        self.timeline["evidence_sha256"]["primary.json"] = sha256(written).hexdigest()
        self.candidate("slate-paper")["reports"].append(
            {"date": "1931-06", "primary": "slate-alt", "corroboration": None}
        )
        row = self.indexed_rows(self.result())["slate-paper"]
        self.assertEqual(row["placement"], "overlapping_date_reports")
        self.assertEqual([report["date"] for report in row["reports"]], ["1931", "1931-06"])
        self.assertIsNone(row["indexed_date"])

    def test_overlapping_events_do_not_get_a_unique_earliest(self):
        self.candidate("pocket-paper")["reports"][0]["corroboration"] = None
        publication = self.result()["chronology"]["publication"]
        self.assertEqual(publication["earliest_candidates"], ["river-paper", "slate-paper"])
        self.assertIsNone(publication["earliest_indexed"])

    def test_scope_edges_keep_straddling_and_excluded_dates_distinct(self):
        rows = self.indexed_rows(self.result())
        self.assertEqual(rows["ridge-paper"]["reports"][0]["verification"], "independent_match")
        self.assertEqual(rows["ridge-paper"]["placement"], "scope_boundary_uncertain")
        self.assertEqual(rows["late-adoption"]["placement"], "outside_scope")
        self.assertIsNone(rows["late-adoption"]["indexed_date"])

    def test_omission_review_lists_represented_unverified_and_missing_cells(self):
        review = self.result()["omission_review"]
        cells = review["perspectives"]
        self.assertEqual(review["status"], "incomplete")
        self.assertEqual(
            {key: cell["status"] for key, cell in cells.items()},
            {
                "coastal-diagrammatic": "represented",
                "river-tabular": "represented",
                "upland-rule-based": "unverified_only",
                "headland-diagrammatic": "missing",
            },
        )
        self.assertEqual(cells["river-tabular"]["unplaced"], ["grove-release", "silt-paper"])
        self.assertEqual(cells["upland-rule-based"]["unplaced"], ["gorge-paper", "ridge-paper"])
        self.assertEqual(cells["headland-diagrammatic"]["outside_scope"], ["late-adoption"])

    def test_predecessor_and_parallel_links_require_exact_source(self):
        relations = self.result()["relations"]
        self.assertEqual(
            [(edge["kind"], edge["status"]) for edge in relations],
            [("predecessor", "source_attributed"), ("parallel", "source_attributed"), ("predecessor", "unresolved")],
        )
        self.assertIsNone(relations[2]["source"])

    def test_earliest_indexed_publication_cannot_establish_first_invention(self):
        result = self.result()
        self.assertEqual(result["chronology"]["publication"]["earliest_indexed"], "pocket-paper")
        priority = result["priority"]
        self.assertEqual(priority["disposition"], "disputed")
        self.assertEqual(
            [(row["stance"], row["source"]["origin_group"]) for row in priority["attributed_claims"]],
            [("claims_priority", "slate-editors"), ("disputes_priority", "regional-survey")],
        )
        self.assertEqual([row["subject"] for row in priority["unresolved_claims"]], ["pocket-paper"])
        self.assertIsNone(priority["first_invention"])

    def test_a_single_attributed_priority_claim_does_not_become_a_finding(self):
        self.timeline["priority_claims"] = self.timeline["priority_claims"][:1]
        priority = self.result()["priority"]
        self.assertEqual(priority["disposition"], "unknown")
        self.assertIsNone(priority["first_invention"])

    def test_competing_attributed_claims_are_disputed_but_aliases_are_not(self):
        primary_path = self.fixture / "primary.json"
        primary = json.loads(primary_path.read_text())
        claim = dict(self.timeline["priority_claims"][0])
        claim["subject"] = "pocket-paper"
        claim["primary"] = "competing-claim"
        assertion = dict(primary["observations"][self.timeline["priority_claims"][0]["primary"]]["assertion"])
        assertion["target"] = {key: self.candidate("pocket-paper")[key] for key in ("work", "target", "kind", "actor")}
        primary["observations"]["competing-claim"] = {"source": "Fictional survey", "locator": "page 1", "origin_group": "other-survey", "assertion": assertion}
        written = json.dumps(primary).encode()
        primary_path.write_bytes(written)
        self.timeline["evidence_sha256"]["primary.json"] = sha256(written).hexdigest()
        self.timeline["priority_claims"] = [self.timeline["priority_claims"][0], claim]
        self.assertEqual(self.result()["priority"]["disposition"], "disputed")
        claim["subject"] = self.timeline["priority_claims"][0]["subject"]
        claim["primary"] = self.timeline["priority_claims"][0]["primary"]
        self.assertEqual(self.result()["priority"]["disposition"], "unknown")

    def test_duplicate_event_conflict_is_unplaced_in_either_order(self):
        original = self.candidate("grove-release")
        duplicate = {**original, "id": "grove-alias", "reports": [original["reports"][1]]}
        original["reports"] = [original["reports"][0]]
        self.timeline["milestones"].append(duplicate)
        for reverse in (False, True):
            if reverse:
                self.timeline["milestones"].reverse()
            result = self.result()
            rows = self.indexed_rows(result)
            for key in ("grove-release", "grove-alias"):
                self.assertEqual(rows[key]["placement"], "disputed_dates")
                self.assertIsNone(rows[key]["indexed_date"])
                self.assertNotIn(key, result["chronology"]["release"]["earliest_candidates"])

    def test_alias_cannot_borrow_evidence_for_coverage(self):
        original = self.candidate("pocket-paper")
        report = {**original["reports"][0], "primary": "missing"}
        self.timeline["milestones"].append({**original, "id": "unverified-alias", "perspective": "headland-diagrammatic", "reports": [report]})
        result = self.result()
        self.assertEqual(self.indexed_rows(result)["unverified-alias"]["placement"], "source_unverified")
        self.assertEqual(result["omission_review"]["perspectives"]["headland-diagrammatic"]["status"], "unverified_only")

    def test_conflicting_aliases_preserve_unverified_and_outside_scope_dispositions(self):
        original = self.candidate("grove-release")
        report = {**original["reports"][0], "primary": "missing"}
        self.timeline["milestones"].append({**original, "id": "unverified-alias", "reports": [report]})
        outside = self.candidate("late-adoption")
        primary_path = self.fixture / "primary.json"
        primary = json.loads(primary_path.read_text())
        assertion = {**primary["observations"][outside["reports"][0]["primary"]]["assertion"], "date": "1930"}
        primary["observations"]["alternate-date"] = {"source": "Fictional account", "locator": "page 1", "origin_group": "alternate", "assertion": assertion}
        written = json.dumps(primary).encode()
        primary_path.write_bytes(written)
        self.timeline["evidence_sha256"]["primary.json"] = sha256(written).hexdigest()
        self.timeline["milestones"].append({**outside, "id": "conflicting-alias", "reports": [{"date": "1930", "primary": "alternate-date", "corroboration": None}]})
        result = self.result()
        rows = self.indexed_rows(result)
        self.assertEqual(rows["unverified-alias"]["placement"], "source_unverified")
        self.assertEqual(rows["late-adoption"]["placement"], "outside_scope")
        self.assertEqual(rows["conflicting-alias"]["placement"], "disputed_dates")
        self.assertIn("late-adoption", result["omission_review"]["perspectives"]["headland-diagrammatic"]["outside_scope"])

    def test_relation_between_aliases_of_same_event_is_rejected(self):
        original = self.candidate("pocket-paper")
        self.timeline["milestones"].append({**original, "id": "pocket-alias"})
        self.timeline["relations"].append({"kind": "parallel", "from": "pocket-paper", "to": "pocket-alias", "primary": None})
        with self.assertRaises(ValueError):
            self.result()

    def test_duplicate_event_same_date_has_stable_representative(self):
        original = self.candidate("pocket-paper")
        self.timeline["milestones"].append({**original, "id": "a-pocket-alias"})
        for _ in range(2):
            self.assertEqual(self.result()["chronology"]["publication"]["earliest_candidates"], ["a-pocket-alias"])
            self.timeline["milestones"].reverse()

    def test_changed_anchor_bytes_cause_cli_failure(self):
        path = self.fixture / "corroboration.json"
        path.write_bytes(path.read_bytes() + b" ")
        result = self.run_cli()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("differs from its pinned SHA256", result.stderr)

    def test_non_fictional_input_causes_cli_failure(self):
        self.timeline["mode"] = "production"
        self.write_timeline()
        result = self.run_cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("must declare fictional mode", result.stderr)


if __name__ == "__main__":
    unittest.main()
