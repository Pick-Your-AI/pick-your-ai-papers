"""Independent fixture expectations for PAPER-01.07."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/coverage_denominator.py"
FIXTURES = ROOT / "tests/fixtures/paper-01.07"
SCOPE = FIXTURES / "universe.json"
SNAPSHOTS = FIXTURES / "snapshots.json"
INDEX = "fixture:source-index"
SUPPLEMENT = "fixture:source-supplement"
SPEC = importlib.util.spec_from_file_location("coverage_denominator", SCRIPT)
ledger = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ledger)

# Each case starts from its own batch and is compared with literal scenario expectations.
# Source counts are available, unavailable, missing, replayed captures, and replayed rows.
# Candidate counts are observed works, raw discoveries, duplicate rows, and unresolved rows.
CASES = {
    "all-available": ((3, 0, 0, 0, 0), (5, 6, 1, 0), []),
    "source-outage": ((2, 1, 0, 0, 0), (4, 4, 0, 0), ["unavailable_sources", "missing_known_candidates"]),
    "duplicate-source": ((3, 0, 0, 1, 2), (5, 6, 1, 0), []),
    "missing-source": ((2, 0, 1, 0, 0), (4, 4, 0, 0), ["missing_source_captures", "missing_known_candidates"]),
    "available-empty-source": ((3, 0, 0, 0, 0), (4, 4, 0, 0), ["missing_known_candidates"]),
    "available-source-omission": ((3, 0, 0, 0, 0), (4, 5, 1, 0), ["missing_known_candidates"]),
    "unresolved-observation": ((3, 0, 0, 0, 0), (5, 7, 1, 1), ["unresolved_observations"]),
    "duplicate-with-missing-source": ((2, 0, 1, 1, 4), (4, 4, 0, 0), ["missing_source_captures", "missing_known_candidates"]),
    "missing-redundant-source": ((2, 0, 1, 0, 0), (5, 6, 1, 0), ["missing_source_captures"]),
}


class CoverageDenominatorTests(unittest.TestCase):
    def setUp(self):
        self.scope = json.loads(SCOPE.read_text(encoding="utf-8"))
        self.fixture = json.loads(SNAPSHOTS.read_text(encoding="utf-8"))

    def report(self, case="all-available"):
        return ledger.reconcile(self.scope, self.fixture, case)

    def test_independent_venue_year_cases(self):
        self.assertEqual(set(self.fixture["cases"]), set(CASES))
        for case, (expected_sources, expected_candidates, failures) in CASES.items():
            with self.subTest(case=case):
                report = self.report(case)
                sources, coverage = report["source_coverage"], report["coverage"]
                counts = report["counts"]
                observed, raw, duplicates, unresolved = expected_candidates
                self.assertEqual(sources["denominator"], 3)
                self.assertEqual(
                    tuple(sources[key] for key in ("available", "unavailable", "missing", "duplicate_captures", "replayed_rows")),
                    expected_sources,
                )
                self.assertEqual(
                    coverage,
                    {
                        "observed": observed,
                        "denominator": 5,
                        "known_unobserved_count": 5 - observed,
                        "known_unobserved": ["fixture:work-05"] if observed == 4 else [],
                        "global_denominator": None,
                        "global_unobserved": None,
                    },
                )
                self.assertEqual(counts["raw_discoveries"], raw)
                self.assertEqual(counts["duplicate_observations"], duplicates)
                self.assertEqual(counts["unresolved_observations"], unresolved)
                self.assertEqual(counts["screened"], 4)
                self.assertEqual(counts["admitted"], 2)
                self.assertEqual(counts["published"], 1)
                self.assertEqual(counts["excluded"], 1)
                self.assertEqual(counts["undecided"], 1)
                self.assertEqual(counts["unscreened"], observed - 4)
                self.assertEqual(raw, observed + duplicates + unresolved)
                self.assertEqual(
                    report["claims"],
                    {
                        "bounded-complete": {"permitted": not failures, "reasons": failures},
                        "global-complete": {"permitted": False, "reasons": ["global_population_unknown"]},
                    },
                )

    def test_unavailable_missing_and_confirmed_empty_have_different_evidence(self):
        outage = self.report("source-outage")["sources"][INDEX]
        missing = self.report("missing-source")["sources"][INDEX]
        empty = self.report("available-empty-source")["sources"][INDEX]
        self.assertEqual(outage, {
            "status": "unavailable",
            "capture_id": "index-outage",
            "observed_rows": None,
            "reason": "Simulated source outage.",
        })
        self.assertEqual(missing, {
            "status": "missing",
            "capture_id": None,
            "observed_rows": None,
            "reason": "Expected source has no capture in this scenario.",
        })
        self.assertEqual(empty, {
            "status": "available",
            "capture_id": "index-empty",
            "observed_rows": 0,
            "reason": None,
        })
        self.assertEqual(self.report()["sources"][SUPPLEMENT]["observed_rows"], 0)

    def test_source_replay_preserves_deduplicated_work_and_its_provenance(self):
        baseline = self.report()
        replay = self.report("duplicate-source")
        self.assertEqual(baseline["observed_works"], replay["observed_works"])
        work = replay["observed_works"]["fixture:work-02"]
        self.assertEqual(
            [(row["capture_id"], row["observation_id"]) for row in work["observations"]],
            [("proceedings-run", "proceedings-2"), ("index-run", "index-2")],
        )
        excluded = replay["observed_works"]["fixture:work-03"]
        self.assertEqual(excluded["screening"]["disposition"], "excluded")
        self.assertFalse(excluded["published_in_fixture"])
        unresolved = self.report("unresolved-observation")["unresolved"]
        self.assertEqual(unresolved[0]["observation_id"], "index-unresolved-1")
        self.assertTrue(unresolved[0]["reason"])

    def test_stale_scope_version_and_same_version_changed_manifest_are_rejected(self):
        self.fixture["scope_version"] = "paper-01.07-synthetic-v0"
        with self.assertRaisesRegex(ValueError, "version and fingerprint"):
            self.report()
        self.fixture["scope_version"] = self.scope["version"]
        self.scope["boundary"]["languages"].append("it")
        with self.assertRaisesRegex(ValueError, "version and fingerprint"):
            self.report()

    def test_changed_venue_year_language_or_domain_excludes_roster_entry(self):
        work = self.scope["candidate_roster"][0]
        for key, bad_value in (
            ("publication_date", "2024-12-31"),
            ("venue", "Different Fictional Venue"),
            ("language", "ja"),
            ("domain", "outside-domain"),
        ):
            with self.subTest(field=key):
                original = work[key]
                work[key] = bad_value
                self.fixture["scope_sha256"] = ledger.scope_sha256(self.scope)
                with self.assertRaisesRegex(ValueError, "outside the declared boundary"):
                    self.report()
                work[key] = original

    def test_conflicting_source_captures_are_rejected(self):
        self.fixture["cases"]["all-available"].append("index-outage")
        with self.assertRaisesRegex(ValueError, "conflicting captures for fixture:source-index"):
            self.report()

    def test_outage_cannot_be_supplied_as_zero_rows(self):
        self.fixture["captures"]["index-outage"]["records"] = []
        with self.assertRaisesRegex(ValueError, "requires null records and a reason"):
            self.report("source-outage")

    def test_observed_work_cannot_extend_the_denominator(self):
        self.fixture["captures"]["index-run"]["records"][0]["work_id"] = "fixture:out-of-roster"
        with self.assertRaisesRegex(ValueError, "unrostered work fixture:out-of-roster"):
            self.report()

    def test_publication_requires_admission(self):
        self.fixture["published_fixture_work_ids"].append("fixture:work-03")
        with self.assertRaisesRegex(ValueError, "publication requires a recorded admission"):
            self.report()

    def test_duplicate_roster_entries_are_rejected(self):
        self.scope["candidate_roster"].append(self.scope["candidate_roster"][0])
        self.fixture["scope_sha256"] = ledger.scope_sha256(self.scope)
        with self.assertRaisesRegex(ValueError, "duplicate roster work ID"):
            self.report()

    def test_cli_claim_exit_status(self):
        for case, claim, expected_exit in (
            ("all-available", "bounded-complete", 0),
            ("source-outage", "bounded-complete", 1),
            ("missing-source", "bounded-complete", 1),
            ("all-available", "global-complete", 1),
        ):
            with self.subTest(case=case, claim=claim):
                result = subprocess.run(
                    [sys.executable, "-IB", str(SCRIPT), str(SCOPE), str(SNAPSHOTS), case, "--claim", claim],
                    check=False, text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, expected_exit, result.stderr)
                self.assertEqual(json.loads(result.stdout), self.report(case))


if __name__ == "__main__":
    unittest.main(verbosity=2)
