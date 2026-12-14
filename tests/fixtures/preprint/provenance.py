"""Compare fictional bibliography evidence with one embedded metadata record."""

import hashlib
import json
import sys
from datetime import date
from pathlib import Path


SOURCE_CONTRACT = {
    "repository": "Pick-Your-AI/pick-your-ai-papers",
    "commit": "47a584bfb06dee66ebd2be8d73da2a4c5bbb0cde",
    "path": "docs/RESEARCH_METHOD.md",
    "blob": "c4a94b75788b6b457af3a3087ebedaf4fd7cf9b8",
    "sections": ["Intake sequence", "Required evidence packet"],
    "issue": 12,
    "issue_body_sha256": "73b7ecc0fbf48ea4d5257f97b649b0fc8730c1fe75cd9539bbb381a0c13f0135",
}

# Every record, identifier, and date below is fictional.
SOURCE = {
    "primary_url": "https://metadata.invalid/abs/9912.01001v2",
    "source_id": "arXiv:9912.01001",
    "revision": "v2",
    "field_locator": "/metadata",
    "observed_fields": {
        "identifier": "arXiv:9912.01001v2",
        "title": "Fictional Preprint A",
        "author_order": ["Fictional Author One", "Fictional Author Two"],
        "submitted_on": "2099-12-01",
        "revised_on": "2099-12-04",
        "withdrawn_on": "2099-12-07",
    },
}
BIBLIOGRAPHY = {
    "identifier": SOURCE["observed_fields"]["identifier"],
    "discovery_source": "local fictional bibliography",
    "peer_review_status": "unknown",
}
COMPLETE_PROVENANCE = {
    **SOURCE,
    "accessed_on": "2099-12-08",
    "access_result": "read_from_fixture",
}
SOURCE_LOCATOR_FIELDS = ("primary_url", "source_id", "revision", "field_locator")
REQUIRED_TEXT_FIELDS = (*SOURCE_LOCATOR_FIELDS, "accessed_on", "access_result")


def check_provenance(entry, provenance):
    for field in ("identifier", "discovery_source"):
        if not entry.get(field):
            return "discovery_only", f"missing:{field}"

    if provenance is None:
        return "discovery_only", "provenance_absent"

    for field in REQUIRED_TEXT_FIELDS:
        value = provenance.get(field)
        if not isinstance(value, str) or not value.strip():
            return "discovery_only", f"missing:{field}"

    if not isinstance(provenance.get("observed_fields"), dict) or not provenance["observed_fields"]:
        return "discovery_only", "missing:observed_fields"

    try:
        accessed_on = date.fromisoformat(provenance["accessed_on"])
        if accessed_on.isoformat() != provenance["accessed_on"]:
            raise ValueError
    except ValueError:
        return "discovery_only", "invalid:accessed_on"

    if provenance["access_result"] != "read_from_fixture":
        return "discovery_only", "access_unverified"

    for field in SOURCE_LOCATOR_FIELDS:
        if provenance[field] != SOURCE[field]:
            return "discovery_only", f"mismatch:{field}"

    if entry["identifier"] != SOURCE["observed_fields"]["identifier"]:
        return "discovery_only", "mismatch:identifier"

    if provenance["observed_fields"] != SOURCE["observed_fields"]:
        return "discovery_only", "mismatch:observed_fields"

    return "fixture_match", "exact_fictional_metadata_match"


def run_case(name, input_change, entry, provenance, expected):
    actual = check_provenance(entry, provenance)
    return {
        "case": name,
        "input_change": input_change,
        "expected": {"status": expected[0], "reason": expected[1]},
        "actual": {"status": actual[0], "reason": actual[1]},
        "passed": actual == expected,
    }


def fixture_cases():
    yield run_case(
        "complete-versioned-withdrawn-record",
        "Use the exact v2 source, with separate submission, revision, and withdrawal dates.",
        BIBLIOGRAPHY, COMPLETE_PROVENANCE, ("fixture_match", "exact_fictional_metadata_match"),
    )
    yield run_case(
        "absent-provenance",
        "Supply the bibliography entry by itself.",
        BIBLIOGRAPHY, None, ("discovery_only", "provenance_absent"),
    )
    for field in ("identifier", "discovery_source"):
        entry = BIBLIOGRAPHY.copy()
        del entry[field]
        yield run_case(
            f"missing-bibliography-{field}", f"Omit bibliography field {field}.",
            entry, COMPLETE_PROVENANCE, ("discovery_only", f"missing:{field}"),
        )
    for field in (*REQUIRED_TEXT_FIELDS, "observed_fields"):
        provenance = COMPLETE_PROVENANCE.copy()
        del provenance[field]
        yield run_case(
            f"missing-provenance-{field}", f"Omit provenance field {field}.",
            BIBLIOGRAPHY, provenance, ("discovery_only", f"missing:{field}"),
        )

    provenance_changes = (
        ("unchecked-source", "access_result", "not_checked", "access_unverified"),
        ("unavailable-source", "access_result", "unavailable", "access_unverified"),
        ("invalid-access-date", "accessed_on", "2099-02-30", "invalid:accessed_on"),
        ("wrong-source-revision", "revision", "v1", "mismatch:revision"),
        ("wrong-field-locator", "field_locator", "/metadata/publisher", "mismatch:field_locator"),
    )
    for name, field, value, reason in provenance_changes:
        yield run_case(
            name, f"Set provenance field {field} to {value}.", BIBLIOGRAPHY,
            {**COMPLETE_PROVENANCE, field: value}, ("discovery_only", reason),
        )

    yield run_case(
        "unversioned-citation-with-versioned-provenance",
        "Use the bare arXiv:9912.01001 identifier with the v2 provenance.",
        {**BIBLIOGRAPHY, "identifier": SOURCE["source_id"]},
        COMPLETE_PROVENANCE, ("discovery_only", "mismatch:identifier"),
    )
    altered_metadata = SOURCE["observed_fields"].copy()
    altered_metadata["revised_on"] = altered_metadata["withdrawn_on"]
    yield run_case(
        "withdrawal-date-used-as-revision-date",
        "Set observed revised_on to the fixture's withdrawn_on date.",
        BIBLIOGRAPHY, {**COMPLETE_PROVENANCE, "observed_fields": altered_metadata},
        ("discovery_only", "mismatch:observed_fields"),
    )


def main():
    cases = list(fixture_cases())
    passed = sum(case["passed"] for case in cases)
    receipt = {
        "fixture_edition": 1,
        "scope": "Offline fictional bibliography source-provenance test for PAPER-02.01",
        "contract": SOURCE_CONTRACT,
        "command": "python3 -I -S -B tests/fixtures/preprint/provenance.py",
        "python_version": sys.version.split()[0],
        "fixture_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "fictional_input": {"bibliography": BIBLIOGRAPHY, "provenance": COMPLETE_PROVENANCE},
        "summary": {
            "cases": len(cases),
            "passed": passed,
            "fixture_matches": sum(case["actual"]["status"] == "fixture_match" for case in cases),
            "discovery_only": sum(case["actual"]["status"] == "discovery_only" for case in cases),
        },
        "cases": cases,
        "gates_open": [
            "Issue #6 taxonomy acceptance",
            "Real source provenance and scientific review",
            "Source-use rights and publication",
            "Independent acceptance of work package PAPER-02.01",
        ],
    }
    print(json.dumps(receipt, indent=2, sort_keys=True))
    return int(passed != len(cases))


if __name__ == "__main__":
    sys.exit(main())
