"""Fictional, in-memory review exercise; not a record migration tool."""
import copy
import unittest


FIELDS = ("observations", "claims", "aliases", "links", "receipts")


def merge(snapshot):
    before = copy.deepcopy(snapshot)
    combined = {key: sum((copy.deepcopy(v[key]) for v in snapshot.values()), [])
                for key in FIELDS}
    return {"version": 1, "combined": combined, "before": before,
            "facts": [{"kind": "merge", "inputs": list(snapshot),
                       "before": copy.deepcopy(before)}]}


def split(merged, reviewed_version, approved, upstream_conflict=False):
    if not approved or merged["version"] != reviewed_version or upstream_conflict:
        raise ValueError("fresh review required")
    # Restore the selected before-image, retaining later facts separately for
    # adjudication instead of silently assigning them to either restored ID.
    restored = copy.deepcopy(merged["before"])
    facts = copy.deepcopy(merged["facts"])
    facts.append({"kind": "split", "reviewed_version": reviewed_version,
                  "restored_ids": list(restored)})
    return {"records": restored, "facts": facts}


class DeduplicationReviewTest(unittest.TestCase):
    def setUp(self):
        self.original = {
            "fiction:alpha": {"observations": ["obs:a"], "claims": [("claim:a", "obs:a")],
                              "aliases": ["alias:a"], "links": ["link:a"], "receipts": ["review:a"]},
            "fiction:beta": {"observations": ["obs:b"], "claims": [("claim:b", "obs:b")],
                             "aliases": ["alias:b"], "links": ["link:b"], "receipts": ["review:b"]},
        }

    def test_merge_and_approved_split_preserve_originals_and_receipts(self):
        before = copy.deepcopy(self.original)
        merged = merge(self.original)
        for field in FIELDS:
            self.assertEqual(merged["combined"][field], before["fiction:alpha"][field] + before["fiction:beta"][field])
        result = split(merged, 1, True)
        self.assertEqual(result["records"], before)
        self.assertEqual(result["facts"][0], {"kind": "merge", "inputs": list(before), "before": before})
        self.assertEqual(result["facts"][1], {"kind": "split", "reviewed_version": 1, "restored_ids": list(before)})
        self.assertEqual(self.original, before)

    def test_later_edit_requires_fresh_review_and_remains_separate(self):
        merged = merge(self.original)
        edit = {"kind": "edit", "observation": "obs:later", "ownership": "unresolved"}
        merged["facts"].append(edit)
        merged["version"] = 2
        with self.assertRaises(ValueError):
            split(merged, 1, True)
        result = split(merged, 2, True)
        self.assertEqual(result["records"], self.original)
        self.assertEqual(result["facts"][1], edit)
        self.assertEqual([fact["kind"] for fact in result["facts"]], ["merge", "edit", "split"])

    def test_stale_unapproved_or_conflicting_split_is_rejected(self):
        merged = merge(self.original)
        for version, approved, conflict in ((0, True, False), (1, False, False), (1, True, True)):
            with self.subTest(version=version, approved=approved, conflict=conflict):
                with self.assertRaises(ValueError):
                    split(merged, version, approved, conflict)
        self.assertEqual(merged["before"], self.original)


if __name__ == "__main__":
    unittest.main()
