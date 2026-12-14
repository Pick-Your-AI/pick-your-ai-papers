"""Fictional, scoped contract exercises; no assessment of actual research."""
import unittest


def reproduction_state(*, executed=False, independent=False, exact_version=False,
                       receipt=False, outcome=None, citations=0, code_available=False):
    # Popularity and availability are intentionally irrelevant to the result.
    if not (executed and independent and exact_version and receipt):
        return 'unresolved'
    if outcome == 'success' and receipt:
        return 'corroborated'
    if outcome in ('success', 'failure', 'inconclusive'):
        return 'inspected'
    return 'unresolved'


def claim_support_without_evidence(*, citations):
    """Popularity alone never supplies claim support in this fixture."""
    return 'unresolved'


class FictionalEvidenceTests(unittest.TestCase):
    def test_popularity_and_code_do_not_promote(self):
        for citations, code in ((0, False), (100000, False), (100000, True)):
            with self.subTest(citations=citations, code=code):
                self.assertEqual('unresolved', reproduction_state(citations=citations, code_available=code))

    def test_citations_do_not_establish_claim_support(self):
        for citations in (0, 100000):
            self.assertEqual('unresolved', claim_support_without_evidence(citations=citations))

    def test_exact_version_independence_and_receipt_required(self):
        case = dict(executed=True, independent=True, exact_version=True, receipt=True, outcome='success')
        self.assertEqual('corroborated', reproduction_state(**case))
        for field in ('executed', 'independent', 'exact_version', 'receipt'):
            with self.subTest(missing=field):
                self.assertEqual('unresolved', reproduction_state(**(case | {field: False})))

    def test_unknown_independence_and_unverified_receipt_remain_unresolved(self):
        # Both scenarios lack a required, established fact; neither is a new tier.
        known = dict(executed=True, independent=True, exact_version=True,
                     receipt=True, outcome='success')
        self.assertEqual('unresolved', reproduction_state(**(known | {'independent': False})))
        self.assertEqual('unresolved', reproduction_state(**(known | {'receipt': False})))

    def test_failure_and_unknown_do_not_corroborate(self):
        case = dict(executed=True, independent=True, exact_version=True, receipt=True)
        self.assertEqual('inspected', reproduction_state(**case, outcome='failure'))
        self.assertEqual('inspected', reproduction_state(**case, outcome='inconclusive'))
        for outcome in ('success', 'failure', 'inconclusive'):
            with self.subTest(outcome=outcome):
                self.assertEqual('unresolved', reproduction_state(**(case | {'receipt': False}), outcome=outcome))
        self.assertEqual('unresolved', reproduction_state(**case, outcome=None))
