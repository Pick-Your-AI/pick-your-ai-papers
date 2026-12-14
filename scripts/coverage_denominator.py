"""Recompute a bounded synthetic venue-year coverage ledger from local snapshots."""

import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_ids(ids, label):
    require(isinstance(ids, list) and all(isinstance(value, str) and value for value in ids), f"invalid {label}")
    result = set(ids)
    require(len(result) == len(ids), f"duplicate {label}")
    return result


def scope_sha256(scope):
    canonical = json.dumps(scope, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256(canonical.encode("utf-8")).hexdigest()


def reconcile(scope, fixture, case):
    """Keep source availability, candidate identity, and screening decisions separate."""
    require(scope["synthetic"] is True and fixture["synthetic"] is True, "synthetic inputs required")
    digest = scope_sha256(scope)
    require(
        fixture["scope_version"] == scope["version"] and fixture["scope_sha256"] == digest,
        "captures do not match the scope version and fingerprint",
    )
    boundary = scope["boundary"]
    start, end = map(date.fromisoformat, boundary["publication_dates_inclusive"])
    require(start <= end and start.year == end.year, "scope must be within a single venue-year")

    expected_sources = unique_ids(scope["expected_sources"], "expected source ID")
    require(expected_sources, "scope needs expected sources")
    roster = unique_ids([work["id"] for work in scope["candidate_roster"]], "roster work ID")
    require(roster, "scope needs an independently enumerated candidate roster")
    for work in scope["candidate_roster"]:
        require(
            work["venue"] == boundary["venue"]
            and start <= date.fromisoformat(work["publication_date"]) <= end
            and work["language"] in boundary["languages"]
            and work["domain"] in boundary["domains"],
            f'roster work {work["id"]} falls outside the declared boundary',
        )

    screening = fixture["screening"]
    require(screening.keys() <= roster, "screening references an unrostered work")
    for work_id, decision in screening.items():
        require(
            decision["disposition"] in {"admitted", "excluded", "undecided"}
            and isinstance(decision["reason"], str) and decision["reason"].strip(),
            f"invalid screening decision for {work_id}",
        )
    published = unique_ids(fixture["published_fixture_work_ids"], "published work ID")
    admitted = {work_id for work_id, decision in screening.items() if decision["disposition"] == "admitted"}
    require(published <= admitted, "fixture publication requires a recorded admission")

    sources = {
        source_id: {
            "status": "missing",
            "capture_id": None,
            "observed_rows": None,
            "reason": "Expected source has no capture in this scenario.",
        }
        for source_id in sorted(expected_sources)
    }
    work_observations = {}
    unresolved = []
    raw_rows = 0
    duplicate_captures = 0
    replayed_rows = 0
    for capture_id in fixture["cases"][case]:
        capture = fixture["captures"][capture_id]
        source_id = capture["source_id"]
        require(source_id in expected_sources, f"unexpected source {source_id}")
        previous_capture = sources[source_id]["capture_id"]
        if previous_capture is not None:
            require(previous_capture == capture_id, f"conflicting captures for {source_id}")
            duplicate_captures += 1
            if capture["status"] == "available":
                replayed_rows += len(capture["records"])
            continue

        status, records, reason = capture["status"], capture["records"], capture["reason"]
        require(status in {"available", "unavailable"}, f"invalid capture status for {source_id}")
        if status == "unavailable":
            require(
                records is None and isinstance(reason, str) and reason.strip(),
                f"unavailable source {source_id} requires null records and a reason",
            )
        else:
            require(isinstance(records, list) and reason is None, f"invalid available capture for {source_id}")
            unique_ids([row["observation_id"] for row in records], f"observation ID in {capture_id}")
            raw_rows += len(records)
            for row in records:
                locator = {
                    "source_id": source_id,
                    "capture_id": capture_id,
                    "observation_id": row["observation_id"],
                }
                work_id = row["work_id"]
                if work_id is None:
                    reason_unresolved = row.get("unresolved_reason")
                    require(
                        isinstance(reason_unresolved, str) and reason_unresolved.strip(),
                        "unresolved observation requires a reason",
                    )
                    unresolved.append({**locator, "reason": reason_unresolved})
                else:
                    require(work_id in roster, f"observation refers to unrostered work {work_id}")
                    work_observations.setdefault(work_id, []).append(locator)
        sources[source_id] = {
            "status": status,
            "capture_id": capture_id,
            "observed_rows": len(records) if status == "available" else None,
            "reason": reason,
        }

    available = sum(source["status"] == "available" for source in sources.values())
    unavailable = sum(source["status"] == "unavailable" for source in sources.values())
    missing_sources = len(sources) - available - unavailable
    observed = work_observations.keys()
    unobserved = sorted(roster - observed)
    screened = {work_id: screening[work_id]["disposition"] for work_id in observed & screening.keys()}
    bounded_failures = []
    if unavailable:
        bounded_failures.append("unavailable_sources")
    if missing_sources:
        bounded_failures.append("missing_source_captures")
    if unobserved:
        bounded_failures.append("missing_known_candidates")
    if unresolved:
        bounded_failures.append("unresolved_observations")
    return {
        "synthetic": True,
        "case": case,
        "scope_version": scope["version"],
        "scope_sha256": digest,
        "source_coverage": {
            "available": available,
            "denominator": len(sources),
            "unavailable": unavailable,
            "missing": missing_sources,
            "duplicate_captures": duplicate_captures,
            "replayed_rows": replayed_rows,
        },
        "sources": sources,
        "coverage": {
            "observed": len(observed),
            "denominator": len(roster),
            "known_unobserved_count": len(unobserved),
            "known_unobserved": unobserved,
            "global_denominator": None,
            "global_unobserved": None,
        },
        "counts": {
            "raw_discoveries": raw_rows,
            "duplicate_observations": sum(len(rows) - 1 for rows in work_observations.values()),
            "unresolved_observations": len(unresolved),
            "screened": len(screened),
            "excluded": sum(disposition == "excluded" for disposition in screened.values()),
            "undecided": sum(disposition == "undecided" for disposition in screened.values()),
            "admitted": len(observed & admitted),
            "published": len(observed & published),
            "unscreened": len(observed) - len(screened),
        },
        "observed_works": {
            work_id: {
                "observations": work_observations[work_id],
                "screening": screening.get(work_id),
                "published_in_fixture": work_id in published,
            }
            for work_id in sorted(observed)
        },
        "unresolved": unresolved,
        "claims": {
            "bounded-complete": {"permitted": not bounded_failures, "reasons": bounded_failures},
            "global-complete": {"permitted": False, "reasons": ["global_population_unknown"]},
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", type=Path)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("case")
    parser.add_argument("--claim", choices=("bounded-complete", "global-complete"))
    args = parser.parse_args()
    try:
        scope = json.loads(args.scope.read_text(encoding="utf-8"))
        fixture = json.loads(args.fixture.read_text(encoding="utf-8"))
        report = reconcile(scope, fixture, args.case)
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"invalid fixture: {exc}\n")
    print(json.dumps(report, indent=2, sort_keys=True))
    return int(args.claim is not None and not report["claims"][args.claim]["permitted"])


if __name__ == "__main__":
    sys.exit(main())
