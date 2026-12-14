"""Fictional boundary examples; these are not a production admission gate."""
import unittest


def fictional_admit(decisions, source, version, material, field, operation):
    """Exercise exact-scope lookup; ambiguity and missing evidence default to deny."""
    matches = [d for d in decisions if d['scope'] == (source, version, material, field, operation)]
    return (len(matches) == 1 and matches[0]['state'] == 'reviewed'
            and matches[0]['evidence'] and matches[0]['reviewer']) or False


class SourceUseControls(unittest.TestCase):
    def setUp(self):
        self.scope = ('fictional-A', 'v1', 'metadata', 'title', 'display')
        self.decision = {'scope': self.scope, 'state': 'reviewed',
                         'evidence': 'fictional-terms-v1', 'reviewer': 'fictional-reviewer'}

    def test_exact_reviewed_combination_only(self):
        self.assertTrue(fictional_admit([self.decision], *self.scope))
        for changed in [
            ('fictional-B', 'v1', 'metadata', 'title', 'display'),
            ('fictional-A', 'v2', 'metadata', 'title', 'display'),
            ('fictional-A', 'v1', 'abstract', 'text', 'display'),
            ('fictional-A', 'v1', 'figure', 'image', 'display'),
            ('fictional-A', 'v1', 'metadata', 'author', 'display'),
            *[('fictional-A', 'v1', 'metadata', 'title', op) for op in ('cache', 'index', 'export')],
            ('fictional-A', 'v1', 'original-summary', 'text', 'display'),
        ]:
            with self.subTest(scope=changed):
                self.assertFalse(fictional_admit([self.decision], *changed))

    def test_unknown_missing_and_conflicting_are_withheld(self):
        for change in ({'state': 'unknown'}, {'evidence': ''}, {'reviewer': ''}):
            with self.subTest(change=change):
                self.assertFalse(fictional_admit([{**self.decision, **change}], *self.scope))
        self.assertFalse(fictional_admit([], *self.scope))
        self.assertFalse(fictional_admit([self.decision, {**self.decision, 'state': 'unknown'}], *self.scope))


if __name__ == '__main__':
    unittest.main()
