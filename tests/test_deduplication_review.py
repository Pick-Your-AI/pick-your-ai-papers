"""Fictional, in-memory review exercise; not a record migration tool."""
import copy
import unittest


def merge(snapshot):
    # Keep the entire before-image so provenance and historical receipts survive.
    before = copy.deepcopy(snapshot)
    combined = {key: sum((copy.deepcopy(v[key]) for v in snapshot.values()), [])
                for key in ("observations", "claims", "aliases", "links", "receipts")}
    return {"version": 1, "combined": combined, "before": before}


def split(merged, reviewed_version, approved, upstream_conflict=False):
    if not approved or merged["version"] != reviewed_version or upstream_conflict:
        raise ValueError("fresh review required")
    return copy.deepcopy(merged["before"])


class DeduplicationReviewTest(unittest.TestCase):
    def setUp(self):
        self.original = {
            "fiction:alpha": {"observations": ["obs:a"], "claims": [("claim:a", "obs:a")],
                              "aliases": ["alias:a"], "links": ["link:a"], "receipts": ["review:a"]},
            "fiction:beta": {"observations": ["obs:b"], "claims": [("claim:b", "obs:b")],
                             "aliases": ["alias:b"], "links": ["link:b"], "receipts": ["review:b"]},
        }

    def test_merge_and_approved_split_preserve_originals(self):
        before = copy.deepcopy(self.original)
        merged = merge(self.original)
        for field in ("observations", "claims", "aliases", "links", "receipts"):
            self.assertEqual(merged["combined"][field], before["fiction:alpha"][field] + before["fiction:beta"][field])
        self.assertEqual(split(merged, 1, True), before)
        self.assertEqual(self.original, before)

    def test_stale_unapproved_or_conflicting_split_is_rejected(self):
        merged = merge(self.original)
        for version, approved, conflict in ((0, True, False), (1, False, False), (1, True, True)):
            with self.subTest(version=version, approved=approved, conflict=conflict):
                with self.assertRaises(ValueError):
                    split(merged, version, approved, conflict)
        self.assertEqual(merged["before"], self.original)


if __name__ == "__main__":
    unittest.main()
