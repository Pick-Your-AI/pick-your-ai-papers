"""Offline screening rehearsal for PAPER-02.09. All inputs are synthetic."""

from datetime import date


# Fixed UTC first-submission dates, independent of revision and index dates.
START = date(2025, 1, 1)
END = date(2025, 2, 1)
PAGE_CAP = 6
FIRST_SUBMISSION = date(2025, 1, 15)

INITIAL = (
    ("synthetic-old", 1, END),
    ("synthetic-b", 1, FIRST_SUBMISSION),
    ("synthetic-c", 1, FIRST_SUBMISSION),
    ("synthetic-d", 1, FIRST_SUBMISSION),
    ("synthetic-a", 1, START),
    ("synthetic-a", 1, START),
)
REPEAT = (
    ("synthetic-b", 1, FIRST_SUBMISSION),
    ("synthetic-c", 1, FIRST_SUBMISSION),
    ("synthetic-e", 1, FIRST_SUBMISSION),
    ("synthetic-f", 1, FIRST_SUBMISSION),
    ("synthetic-g", 1, FIRST_SUBMISSION),
    ("synthetic-a", 2, START),
)
# These supplied synthetic labels carry no dated causal evidence.
ADDITION_EVENTS = {
    "synthetic-e": "synthetic-delayed-deposit-event",
    "synthetic-f": "synthetic-index-change-event",
}
# Comparable screening decisions by two fixture reviewers before adjudication.
# Automated suggestions are outside this rehearsal.
BORDERLINE = {
    "synthetic-b": ("include", "undecided"),
    "synthetic-c": ("exclude", "exclude"),
    "synthetic-d": ("undecided", None),
}


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {actual!r}")


def screen_page(rows, provider_total):
    if rows is None:
        return None
    check("single page capped below provider total", len(rows) == PAGE_CAP < provider_total, True)
    supplied_dates = [first_submission for _, _, first_submission in rows]
    check(
        "supplied first-submission dates descend",
        all(earlier >= later for earlier, later in zip(supplied_dates, supplied_dates[1:])),
        True,
    )
    counts = {
        "provider_total": provider_total,
        "returned": len(rows),
        "in_window": 0,
        "exact_duplicates": 0,
    }
    revisions = set()
    exclusions = {}
    for work, revision, first_submission in rows:
        key = (work, revision)
        if not START <= first_submission < END:
            exclusions[key] = "outside first-submission interval"
            continue
        counts["in_window"] += 1
        if key in revisions:
            counts["exact_duplicates"] += 1
            continue
        revisions.add(key)
    counts["outside_window"] = counts["returned"] - counts["in_window"]
    works = {work for work, _ in revisions}
    counts["unique_works"] = len(works)
    return counts, works, revisions, exclusions


def compare_pages(initial, repeat):
    if repeat is None:
        return None
    _, initial_works, initial_revisions, _ = initial
    _, repeat_works, repeat_revisions, _ = repeat
    retained = initial_works & repeat_works
    additions = {
        work: ADDITION_EVENTS.get(work, "cause unknown")
        for work in sorted(repeat_works - initial_works)
    }
    changed_revisions = sorted(
        (work, revision)
        for work, revision in repeat_revisions - initial_revisions
        if work in retained
    )
    return additions, sorted(initial_works - repeat_works), changed_revisions


def main():
    initial = screen_page(INITIAL, provider_total=12)
    repeat = screen_page(REPEAT, provider_total=14)
    initial_counts, _, _, initial_exclusions = initial
    repeat_counts, _, _, repeat_exclusions = repeat
    check("initial counts", initial_counts, {
        "provider_total": 12, "returned": 6, "in_window": 5,
        "outside_window": 1, "exact_duplicates": 1, "unique_works": 4,
    })
    check("repeat counts", repeat_counts, {
        "provider_total": 14, "returned": 6, "in_window": 6,
        "outside_window": 0, "exact_duplicates": 0, "unique_works": 6,
    })
    check("initial exclusions", initial_exclusions, {
        ("synthetic-old", 1): "outside first-submission interval",
    })
    check("repeat exclusions", repeat_exclusions, {})

    additions, absent_from_repeat_sample, changed_revisions = compare_pages(initial, repeat)
    check("sample additions and event evidence", additions, {
        "synthetic-e": "synthetic-delayed-deposit-event",
        "synthetic-f": "synthetic-index-change-event",
        "synthetic-g": "cause unknown",
    })
    check("absent from repeat sample", absent_from_repeat_sample, ["synthetic-d"])
    check("new revisions at retained works", changed_revisions, [("synthetic-a", 2)])
    unavailable = screen_page(None, provider_total=None)
    check("unavailable repeat counts", unavailable, None)
    check("unavailable comparison", compare_pages(initial, unavailable), None)

    check("fixed borderline set", sorted(BORDERLINE), ["synthetic-b", "synthetic-c", "synthetic-d"])
    complete = [(left, right) for left, right in BORDERLINE.values() if None not in (left, right)]
    disagreement = sum(left != right for left, right in complete)
    incomplete = len(BORDERLINE) - len(complete)
    check("pre-adjudication disagreement", (disagreement, len(complete)), (1, 2))
    check("incomplete decisions", (incomplete, len(BORDERLINE)), (1, 3))

    print("Synthetic offline rehearsal (one capped page per run)")
    for label, counts in (("initial", initial_counts), ("repeat", repeat_counts)):
        print(f"{label}: " + ", ".join(f"{key}={value}" for key, value in sorted(counts.items())))
    print("initial exclusion: synthetic-old:v1 (outside first-submission interval)")
    print("additions: " + ", ".join(f"{work} ({event})" for work, event in additions.items()))
    print("absent from repeat sample: " + ", ".join(absent_from_repeat_sample))
    print("new revisions at retained works: " + ", ".join(
        f"{work}:v{revision}" for work, revision in changed_revisions
    ))
    print("unavailable repeat: counts and comparison unknown")
    print(f"borderline: {disagreement}/{len(complete)} complete pairs disagree, "
          f"{incomplete}/{len(BORDERLINE)} pairs incomplete")


if __name__ == "__main__":
    main()
