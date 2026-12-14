"""Exercise the historical timeline policy on pinned fictional evidence."""

import argparse
from calendar import monthrange
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re


KINDS = ("publication", "release", "adoption", "retrospective_recognition")
EVENT_FIELDS = ("work", "target", "kind", "actor")
RELATION_KINDS = ("predecessor", "parallel")
PRIORITY_STANCES = ("claims_priority", "disputes_priority")
ISO_DATE = re.compile(r"[0-9]{4}(?:-[0-9]{2}(?:-[0-9]{2})?)?")
ORIGIN_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def text_value(value):
    return isinstance(value, str) and bool(value.strip())


def date_limits(value):
    """Keep source precision in the report and use closed bounds for comparisons."""
    if value is None:
        return None
    if isinstance(value, list):
        if len(value) != 2 or any(not isinstance(day, str) or len(day) != 10 for day in value):
            raise ValueError("a date range needs two inclusive YYYY-MM-DD endpoints")
        start, end = (date_limits(day)[0] for day in value)
        if start > end:
            raise ValueError("date range is reversed")
        return start, end
    if not isinstance(value, str) or not ISO_DATE.fullmatch(value):
        raise ValueError("expected YYYY, YYYY-MM, YYYY-MM-DD, a day range or null")
    if len(value) == 4:
        year = int(value)
        return date(year, 1, 1), date(year, 12, 31)
    if len(value) == 7:
        year, month = map(int, value.split("-"))
        return date(year, month, 1), date(year, month, monthrange(year, month)[1])
    day = date.fromisoformat(value)
    return day, day


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"duplicate JSON field {key!r}")
        fields[key] = value
    return fields


def read_fixture(directory, filename, expected_digest=None):
    raw = (directory / filename).read_bytes()
    if expected_digest is not None and sha256(raw).hexdigest() != expected_digest:
        raise ValueError(f"{filename} differs from its pinned SHA256")
    document = json.loads(raw, object_pairs_hook=unique_fields)
    if document["mode"] != "fictional":
        raise ValueError(f"{filename} must declare fictional mode")
    return document


def read_observations(directory, filename, pins):
    digest = pins[filename]
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ValueError(f"{filename} needs a pinned SHA256")
    observations = read_fixture(directory, filename, digest)["observations"]
    if not isinstance(observations, dict):
        raise ValueError(f"{filename} needs observations keyed by anchor ID")
    for reference, row in observations.items():
        if not text_value(reference) or not isinstance(row, dict) or not isinstance(row.get("assertion"), dict):
            raise ValueError(f"{filename}: invalid observation")
        for field in ("source", "locator", "origin_group"):
            if not text_value(row.get(field)):
                raise ValueError(f"{reference} has no {field}")
        if not ORIGIN_ID.fullmatch(row["origin_group"]):
            raise ValueError(f"{reference} needs a canonical origin group ID")
    return observations


def match_observation(observations, reference, assertion):
    row = observations.get(reference)
    if row is None or row["assertion"] != assertion:
        return None
    for field in ("source", "locator", "origin_group"):
        if not text_value(row[field]):
            raise ValueError(f"{reference} has no {field}")
    if not ORIGIN_ID.fullmatch(row["origin_group"]):
        raise ValueError(f"{reference} needs a canonical origin group ID")
    return {key: row[key] for key in ("source", "locator", "origin_group")}


def exact_endpoint(milestone):
    return {key: milestone[key] for key in EVENT_FIELDS}


def inspect_date_report(event, report, primary, corroboration):
    date_limits(report["date"])
    assertion = {**event, "date": report["date"]}
    original = match_observation(primary, report["primary"], assertion)
    check = match_observation(corroboration, report["corroboration"], assertion)
    if original is None:
        verification = "primary_mismatch"
    elif report["corroboration"] is None:
        verification = "single_source"
    elif check is None:
        verification = "corroboration_mismatch"
    elif original["origin_group"] == check["origin_group"]:
        verification = "same_origin"
    else:
        verification = "independent_match"
    return {
        "date": report["date"],
        "primary": report["primary"],
        "corroboration": report["corroboration"],
        "source": original,
        "corroborating_source": check,
        "verification": verification,
    }


def place_milestone(reports, scope_window):
    sourced = [report for report in reports if report["source"] is not None]
    if not sourced:
        return "source_unverified", None
    dated = [report for report in sourced if report["date"] is not None]
    if not dated:
        return "undated", None

    scope_start, scope_end = scope_window
    bounds = [date_limits(report["date"]) for report in dated]
    if all(end < scope_start for _, end in bounds) or all(start > scope_end for start, _ in bounds):
        return "outside_scope", None

    # Even a single-source conflict with a checked date needs editorial resolution.
    distinct = {json.dumps(report["date"]): report["date"] for report in dated}
    if len(distinct) > 1:
        bounds = [date_limits(value) for value in distinct.values()]
        if max(start for start, _ in bounds) > min(end for _, end in bounds):
            return "disputed_dates", None
        return "overlapping_date_reports", None
    if not any(report["verification"] == "independent_match" for report in dated):
        return "unverified_date", None

    recorded_date = dated[0]["date"]
    start, end = date_limits(recorded_date)
    scope_start, scope_end = scope_window
    if end < scope_start or start > scope_end:
        return "outside_scope", None
    if start < scope_start or end > scope_end:
        return "scope_boundary_uncertain", None
    return "independently_anchored", recorded_date


def inspect_milestone(milestone, scope_window, primary, corroboration):
    event = exact_endpoint(milestone)
    if event["kind"] not in KINDS:
        raise ValueError(f"{milestone['id']}: unrecognized event kind")
    for key in ("work", "target", "actor"):
        if not text_value(event[key]):
            raise ValueError(f"{milestone['id']}: expected exact {key}")
    if not isinstance(milestone["reports"], list) or not milestone["reports"]:
        raise ValueError(f"{milestone['id']}: expected at least one date report")
    reports = [
        inspect_date_report(event, report, primary, corroboration)
        for report in milestone["reports"]
    ]
    placement, recorded_date = place_milestone(reports, scope_window)
    return {
        "id": milestone["id"],
        **event,
        "perspective": milestone["perspective"],
        "reports": reports,
        "placement": placement,
        "indexed_date": recorded_date,
    }


def summarize_chronology(milestones, kind):
    # Select the lexically first alias as the stable representative of an event.
    representatives = {}
    for row in sorted(milestones, key=lambda item: item["id"]):
        if row["kind"] == kind and row["placement"] == "independently_anchored":
            identity = tuple(row[field] for field in EVENT_FIELDS)
            representatives.setdefault(identity, row)
    comparable = {row["id"]: date_limits(row["indexed_date"]) for row in representatives.values()}
    # Any event starting after the earliest upper bound has a definite predecessor.
    first_possible_end = min((end for _, end in comparable.values()), default=date.max)
    earliest = sorted(
        milestone_id for milestone_id, (start, _) in comparable.items()
        if start <= first_possible_end
    )
    return {
        "scope": "independently anchored indexed milestones of this kind in the declared sample",
        "earliest_indexed": earliest[0] if len(earliest) == 1 else None,
        "earliest_candidates": earliest,
        "unplaced": sorted(
            row["id"] for row in milestones
            if row["kind"] == kind and row["placement"] not in ("independently_anchored", "outside_scope")
        ),
    }


def review_omissions(milestones, perspectives):
    coverage = {}
    for cell, perspective in perspectives.items():
        observed = {row["id"]: row["placement"] for row in milestones if row["perspective"] == cell}
        anchored = sorted(key for key, status in observed.items() if status == "independently_anchored")
        excluded = sorted(key for key, status in observed.items() if status == "outside_scope")
        unplaced = sorted(key for key in observed if key not in anchored and key not in excluded)
        if anchored:
            status = "represented"
        elif unplaced:
            status = "unverified_only"
        else:
            status = "missing"
        coverage[cell] = {
            **perspective,
            "status": status,
            "independently_anchored": anchored,
            "unplaced": unplaced,
            "outside_scope": excluded,
        }
    return coverage


def inspect_relation(relation, milestones, primary):
    kind = relation["kind"]
    source, destination = relation["from"], relation["to"]
    if kind not in RELATION_KINDS or exact_endpoint(milestones[source]) == exact_endpoint(milestones[destination]):
        raise ValueError("relation requires a known kind and distinct endpoint IDs")
    assertion = {
        "relation": kind,
        "from": exact_endpoint(milestones[source]),
        "to": exact_endpoint(milestones[destination]),
    }
    observed = match_observation(primary, relation["primary"], assertion)
    return {
        "kind": kind,
        "from": source,
        "to": destination,
        "primary": relation["primary"],
        "source": observed,
        "status": "source_attributed" if observed else "unresolved",
    }


def summarize_priority(claims, question, milestones, primary):
    attributed = []
    unresolved = []
    for claim in claims:
        stance = claim["stance"]
        subject = claim["subject"]
        if stance not in PRIORITY_STANCES:
            raise ValueError("unrecognized priority stance")
        assertion = {
            "priority_stance": stance,
            "target": exact_endpoint(milestones[subject]),
            "question": question,
        }
        observed = match_observation(primary, claim["primary"], assertion)
        record = {"stance": stance, "subject": subject, "primary": claim["primary"]}
        if observed is None:
            unresolved.append(record)
        else:
            attributed.append({**record, "source": observed})
    claim_targets = {tuple(milestones[row["subject"]][field] for field in EVENT_FIELDS)
                     for row in attributed if row["stance"] == "claims_priority"}
    disputed = any(row["stance"] == "disputes_priority" for row in attributed) or len(claim_targets) > 1
    return {
        "disposition": "disputed" if disputed else "unknown",
        "attributed_claims": attributed,
        "unresolved_claims": unresolved,
        "first_invention": None,
    }


def evaluate(directory):
    timeline = read_fixture(directory, "timeline.json")
    pins = timeline["evidence_sha256"]
    primary = read_observations(directory, "primary.json", pins)
    corroboration = read_observations(directory, "corroboration.json", pins)
    scope = timeline["scope"]
    perspectives = scope["perspectives"]
    if not isinstance(scope["window"], list) or not isinstance(perspectives, dict) or not perspectives:
        raise ValueError("declare an inclusive scope window and named perspectives")
    if not all(text_value(scope[key]) for key in ("question", "selection")):
        raise ValueError("declare the historical question and selection method")
    for cell in perspectives.values():
        if not all(text_value(cell[key]) for key in ("region", "tradition")):
            raise ValueError("each perspective needs a named region and tradition")
    scope_window = date_limits(scope["window"])
    for field in ("milestones", "relations", "priority_claims"):
        if not isinstance(timeline[field], list):
            raise ValueError(f"{field} must be a list")
    milestones = {}
    identities = set()
    for candidate in timeline["milestones"]:
        milestone = inspect_milestone(candidate, scope_window, primary, corroboration)
        key = milestone["id"]
        if not text_value(key) or key in milestones or milestone["perspective"] not in perspectives:
            raise ValueError(f"{key}: missing or duplicate milestone ID or undeclared perspective")
        identity = tuple(milestone[field] for field in EVENT_FIELDS)
        if identity in identities:
            raise ValueError(f"{key}: duplicate event identity; combine reports in one milestone")
        identities.add(identity)
        milestones[key] = milestone
    rows = list(milestones.values())
    coverage = review_omissions(rows, perspectives)
    return {
        "mode": "fictional",
        "scope": scope,
        "milestones": rows,
        "chronology": {kind: summarize_chronology(rows, kind) for kind in KINDS},
        "relations": [inspect_relation(row, milestones, primary) for row in timeline["relations"]],
        "priority": summarize_priority(timeline["priority_claims"], scope["question"], milestones, primary),
        "omission_review": {
            "status": "incomplete" if any(
                cell["status"] != "represented" or cell["unplaced"] for cell in coverage.values()
            ) else "all_declared_cells_represented",
            "perspectives": coverage,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture_directory", type=Path)
    args = parser.parse_args()
    try:
        result = evaluate(args.fixture_directory)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"fixture rejected: {exc}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
