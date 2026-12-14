"""Offline comparison exercise for fictional, pre-separated citation fields only."""

FIELDS = ("title", "author", "year", "venue", "identifier")


def compare(reference, candidates):
    """Expose field evidence for every supplied candidate; never select one."""
    results = []
    for candidate in candidates:
        fields = {}
        for field in FIELDS:
            left, right = reference.get(field), candidate.get(field)
            if not isinstance(left, str) or not left.strip() or not isinstance(right, str) or not right.strip():
                fields[field] = "unknown"
            elif left.strip().casefold() == right.strip().casefold():
                fields[field] = "equal"
            else:
                fields[field] = "conflict"
        results.append({"candidate": candidate, "fields": fields})
    return results
