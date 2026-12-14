"""Offline attribution checks for two paginated, fictional paper revisions."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


FIXTURES = Path(__file__).resolve().parent / "fixtures/research/claim-attribution"


def decision(disposition, reason, summary=None, confidence=None):
    return {"disposition": disposition, "reason": reason, "summary": summary, "confidence": confidence}


def same_json(left, right):
    # Preserve JSON types. In Python, True == 1 would silently broaden this test.
    return json.dumps(left, sort_keys=True) == json.dumps(right, sort_keys=True)


def qualified_summary(statement, citation):
    method = statement["method"]
    comparator = statement["comparator"]
    outcome = statement["outcome"]
    conditions = statement["conditions"]
    kind = statement["kind"]

    if kind == "measured_observation":
        metric, unit = outcome["metric"], outcome["unit"]
        claim = (
            f"report {metric} of {outcome['method_value']} {unit} with {method} "
            f"and {outcome['comparator_value']} {unit} with {comparator}"
        )
    elif kind == "headline_conclusion":
        claim = f"conclude that {method} had {outcome['direction']} {outcome['metric']} than {comparator}"
    elif kind == "hypothesis":
        claim = f"hypothesize that {method} could yield {outcome['direction']} {outcome['metric']} than {comparator}"
    else:
        raise ValueError(f"Unknown fictional claim kind: {kind}")

    worker_label = "worker" if conditions["workers"] == 1 else "workers"
    scope = (
        f"in {conditions['environment']} on trace {conditions['trace']} "
        f"with {conditions['workers']} {worker_label}"
    )
    if conditions["runs"] is not None:
        scope += f" over {conditions['runs']} simulated runs"

    anchor = f"{citation['revision_id']}, page {citation['page']}, {citation['locator']}"
    return f"The fictional authors {claim} {scope} ({anchor})."


def assess(submission, source_dir, pins):
    """Compare a structured submission against exactly one local source block."""
    citation = submission["citation"]
    if citation["work_id"] != pins["work_id"]:
        return decision("rejected", "work_identity_mismatch")

    revision_id = citation["revision_id"]
    revision = pins["revisions"].get(revision_id)
    if revision is None:
        return decision("rejected", "revision_not_pinned")
    if citation["sha256"] != revision["sha256"]:
        return decision("rejected", "cited_digest_mismatch")

    try:
        paper_bytes = (source_dir / revision["file"]).read_bytes()
    except (FileNotFoundError, PermissionError):
        return decision("review", "source_unavailable")
    if sha256(paper_bytes).hexdigest() != revision["sha256"]:
        return decision("rejected", "source_bytes_mismatch")

    paper = json.loads(paper_bytes)
    if (paper.get("fixture_only") is not True or paper["work_id"] != citation["work_id"]
            or paper["revision_id"] != revision_id):
        return decision("rejected", "source_identity_mismatch")

    page = citation["page"]
    if type(page) is not int or not 1 <= page <= len(paper["pages"]):
        return decision("rejected", "page_out_of_range")
    claims = paper["pages"][page - 1].get(citation["locator"])
    if claims is None:
        return decision("rejected", "locator_missing_on_cited_page")
    evidence = claims.get(citation["claim_id"])
    if evidence is None:
        return decision("rejected", "claim_missing_at_cited_locator")
    if "review_reason" in evidence:
        return decision("review", evidence["review_reason"])

    statement = evidence["statement"]
    if not same_json(submission["statement"], statement):
        return decision("rejected", "statement_scope_mismatch")

    qualification = "limited_author_report"
    if statement["kind"] == "hypothesis":
        qualification = "untested_hypothesis"
    supported_confidence = {
        "qualification": qualification,
        "basis": ["source_bytes_match", "cited_location_matches", "scope_matches"],
        "limitations": evidence["limitations"],
    }
    if not same_json(submission["confidence"], supported_confidence):
        return decision("rejected", "confidence_unjustified")

    return decision(
        "attributed", "exact_source_scope_matched", qualified_summary(statement, citation), supported_confidence
    )


@dataclass(frozen=True)
class Control:
    name: str
    submission: dict
    disposition: str
    reason: str
    summary: str | None = None
    source_variant: str = "intact"


def change(submission, field, **edits):
    return {**submission, field: {**submission[field], **edits}}


def fixture_controls(pins):
    v1_digest = pins["revisions"]["v1"]["sha256"]
    v2_digest = pins["revisions"]["v2"]["sha256"]
    alpha_conditions = {"environment": "a toy queue simulator", "trace": "Alpha", "workers": 1, "runs": 20}
    alpha = {
        "citation": {
            "work_id": "synthetic:timed-batching",
            "revision_id": "v1",
            "sha256": v1_digest,
            "page": 2,
            "locator": "Table 1 / row 1",
            "claim_id": "alpha-wait",
        },
        "statement": {
            "kind": "measured_observation",
            "attribution": "fictional_authors",
            "method": "timed batching",
            "comparator": "FIFO dispatch",
            "conditions": alpha_conditions,
            "outcome": {"metric": "median wait", "method_value": 12, "comparator_value": 15, "unit": "ticks"},
        },
        "confidence": {
            "qualification": "limited_author_report",
            "basis": ["source_bytes_match", "cited_location_matches", "scope_matches"],
            "limitations": ["fictional_simulation", "no_independent_measurement"],
        },
    }
    beta = change(alpha, "citation", revision_id="v2", sha256=v2_digest, claim_id="beta-wait")
    beta = change(
        beta,
        "statement",
        conditions={**alpha_conditions, "trace": "Beta", "workers": 2},
        outcome={"metric": "median wait", "method_value": 18, "comparator_value": 17, "unit": "ticks"},
    )
    headline = change(alpha, "citation", page=1, locator="Summary / conclusion", claim_id="alpha-conclusion")
    headline = change(
        headline,
        "statement",
        kind="headline_conclusion",
        outcome={"metric": "median wait", "direction": "lower"},
    )
    hypothesis = change(
        headline, "citation", locator="Discussion / future work", claim_id="alpha-two-worker-hypothesis"
    )
    hypothesis = change(
        hypothesis, "statement", kind="hypothesis", conditions={**alpha_conditions, "workers": 2, "runs": None}
    )
    hypothesis = change(
        hypothesis,
        "confidence",
        qualification="untested_hypothesis",
        limitations=["fictional_simulation", "no_independent_measurement", "untested"],
    )

    return [
        Control(
            "v1-measured-observation", alpha, "attributed", "exact_source_scope_matched",
            "The fictional authors report median wait of 12 ticks with timed batching and 15 ticks with "
            "FIFO dispatch in a toy queue simulator on trace Alpha with 1 worker over 20 simulated runs "
            "(v1, page 2, Table 1 / row 1).",
        ),
        Control(
            "v2-measured-observation", beta, "attributed", "exact_source_scope_matched",
            "The fictional authors report median wait of 18 ticks with timed batching and 17 ticks with "
            "FIFO dispatch in a toy queue simulator on trace Beta with 2 workers over 20 simulated runs "
            "(v2, page 2, Table 1 / row 1).",
        ),
        Control(
            "v1-headline-conclusion", headline, "attributed", "exact_source_scope_matched",
            "The fictional authors conclude that timed batching had lower median wait than FIFO dispatch in a "
            "toy queue simulator on trace Alpha with 1 worker over 20 simulated runs (v1, page 1, Summary / conclusion).",
        ),
        Control(
            "v1-untested-hypothesis", hypothesis, "attributed", "exact_source_scope_matched",
            "The fictional authors hypothesize that timed batching could yield lower median wait than FIFO "
            "dispatch in a toy queue simulator on trace Alpha with 2 workers (v1, page 1, Discussion / future work).",
        ),
        Control(
            "v1-result-cited-in-v2", change(alpha, "citation", revision_id="v2", sha256=v2_digest),
            "rejected", "claim_missing_at_cited_locator",
        ),
        Control(
            "v2-result-cited-in-v1", change(beta, "citation", revision_id="v1", sha256=v1_digest),
            "rejected", "claim_missing_at_cited_locator",
        ),
        Control(
            "v1-result-relabelled-as-v2-row",
            change(alpha, "citation", revision_id="v2", sha256=v2_digest, claim_id="beta-wait"),
            "rejected", "statement_scope_mismatch",
        ),
        Control("wrong-page", change(alpha, "citation", page=1), "rejected", "locator_missing_on_cited_page"),
        Control("page-out-of-range", change(alpha, "citation", page=4), "rejected", "page_out_of_range"),
        Control(
            "wrong-row", change(alpha, "citation", locator="Table 1 / row 2"),
            "rejected", "locator_missing_on_cited_page",
        ),
        Control("unversioned-latest", change(alpha, "citation", revision_id="latest"), "rejected", "revision_not_pinned"),
        Control(
            "wrong-work", change(alpha, "citation", work_id="synthetic:other-work"),
            "rejected", "work_identity_mismatch",
        ),
        Control(
            "wrong-cited-digest", change(alpha, "citation", sha256=v2_digest), "rejected", "cited_digest_mismatch"
        ),
        Control("changed-source-bytes", alpha, "rejected", "source_bytes_mismatch", source_variant="changed"),
        Control(
            "different-comparator", change(alpha, "statement", comparator="round-robin dispatch"),
            "rejected", "statement_scope_mismatch",
        ),
        Control(
            "universal-overclaim", change(alpha, "statement", conditions={**alpha_conditions, "trace": "all traces"}),
            "rejected", "statement_scope_mismatch",
        ),
        Control(
            "causal-overclaim",
            change(alpha, "statement", outcome={**alpha["statement"]["outcome"], "causal_effect": True}),
            "rejected", "statement_scope_mismatch",
        ),
        Control(
            "independent-measurement-overclaim", change(alpha, "statement", attribution="independent_measurement"),
            "rejected", "statement_scope_mismatch",
        ),
        Control(
            "hypothesis-promoted-to-measurement", change(hypothesis, "statement", kind="measured_observation"),
            "rejected", "statement_scope_mismatch",
        ),
        Control(
            "citation-only-confidence", change(alpha, "confidence", basis=["citation_metadata_verified"]),
            "rejected", "confidence_unjustified",
        ),
        Control(
            "numeric-confidence", change(alpha, "confidence", qualification=0.99),
            "rejected", "confidence_unjustified",
        ),
        Control(
            "confidence-without-limitations", change(alpha, "confidence", limitations=[]),
            "rejected", "confidence_unjustified",
        ),
        Control(
            "confidence-overstates-independence", change(alpha, "confidence", qualification="independently_confirmed"),
            "rejected", "confidence_unjustified",
        ),
        Control("missing-source", alpha, "review", "source_unavailable", source_variant="missing"),
        Control(
            "ambiguous-conditions",
            change(alpha, "citation", page=3, locator="Appendix A / comparison notes", claim_id="unspecified-trace"),
            "review", "conditions_ambiguous",
        ),
        Control(
            "disputed-result",
            change(alpha, "citation", page=3, locator="Appendix A / comparison notes", claim_id="conflicting-wait"),
            "review", "claim_disputed",
        ),
        Control(
            "locator-permission-unresolved",
            change(alpha, "citation", page=3, locator="Appendix B / locator use", claim_id="restricted-location"),
            "review", "locator_permission_unresolved",
        ),
    ]


def replay():
    pins = json.loads((FIXTURES / "pinned-revisions.json").read_bytes())
    cases = fixture_controls(pins)
    results = []
    with TemporaryDirectory(prefix="claim-attribution-") as tmp:
        missing = Path(tmp) / "missing"
        changed = Path(tmp) / "changed"
        missing.mkdir()
        changed.mkdir()
        # Keep a valid alternate edition available. Neither negative case may fall back to it.
        v2 = FIXTURES / "paper-v2.json"
        for folder in (missing, changed):
            (folder / v2.name).write_bytes(v2.read_bytes())
        v1 = FIXTURES / "paper-v1.json"
        (changed / v1.name).write_bytes(v1.read_bytes() + b"\n")

        directories = {"intact": FIXTURES, "missing": missing, "changed": changed}
        for case in cases:
            observed = assess(case.submission, directories[case.source_variant], pins)
            qualified_confidence = case.submission["confidence"] if case.disposition == "attributed" else None
            expected = decision(case.disposition, case.reason, case.summary, qualified_confidence)
            results.append({
                "case": case.name,
                "source_variant": case.source_variant,
                "submitted": case.submission,
                "observed": observed,
                "expected": expected,
                "passed": observed == expected,
            })

    return {
        "scope": "synthetic_fixture_only",
        "observed_counts": dict(Counter(row["observed"]["disposition"] for row in results)),
        "unexpected_results": sum(not row["passed"] for row in results),
        "results": results,
    }


class ClaimAttributionFixtureTests(unittest.TestCase):
    def test_exact_revision_controls(self):
        for row in replay()["results"]:
            with self.subTest(case=row["case"]):
                self.assertEqual(row["expected"], row["observed"])


class ObservationLedgerTests(unittest.TestCase):
    def test_competing_readings_retained_unresolved(self):
        ledger = json.loads((FIXTURES / "observations.json").read_text())
        self.assertTrue(ledger["fictional"])
        self.assertEqual("unresolved", ledger["conflict_status"])
        self.assertEqual("unresolved", ledger["qualification"]["claim_support"])
        self.assertEqual(2, len({o["statement"] for o in ledger["observations"]}))
        self.assertTrue(all(o["revision_id"] == ledger["revision_id"] and o["disposition"] == "disputed" for o in ledger["observations"]))

    def test_schema_and_exact_source_reference(self):
        import importlib.util
        from copy import deepcopy
        root = Path(__file__).resolve().parents[1]
        spec = importlib.util.spec_from_file_location("research_validator", root / "scripts/validate_research.py")
        validator = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(validator)
        schema = json.loads((root / "schemas/claim-attribution-fixture.schema.json").read_text())
        ledger = json.loads((FIXTURES / "observations.json").read_text())
        self.assertEqual([], validator.schema_keywords(schema))
        self.assertEqual([], validator.schema_errors(ledger, schema, "ledger"))
        bad = deepcopy(ledger)
        bad["observations"][0]["locater"] = bad["observations"][0]["locator"]
        self.assertTrue(validator.schema_errors(bad, schema, "ledger"))
        bad = deepcopy(ledger)
        bad["qualification"]["claim_support"] = "corroborated"
        self.assertTrue(validator.schema_errors(bad, schema, "ledger"))
        bad = deepcopy(ledger)
        bad["qualification"]["citation_identity"] = "corroborated"
        self.assertTrue(validator.schema_errors(bad, schema, "ledger"))
        pins = json.loads((FIXTURES / "pinned-revisions.json").read_text())
        for observation in ledger["observations"]:
            pin = pins["revisions"][observation["revision_id"]]
            raw = (FIXTURES / pin["file"]).read_bytes()
            self.assertEqual(pin["sha256"], observation["sha256"])
            self.assertEqual(pin["sha256"], sha256(raw).hexdigest())
            source = json.loads(raw)
            block = source["pages"][observation["page"] - 1][observation["locator"]][ledger["claim_id"]]
            self.assertEqual("claim_disputed", block["review_reason"])


if __name__ == "__main__":
    report = replay()
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(1 if report["unexpected_results"] else 0)
