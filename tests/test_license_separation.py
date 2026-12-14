"""Synthetic classification boundaries, not a legal or production decision."""
import unittest

try:
    from tests.test_source_use_controls import fictional_admit
except ModuleNotFoundError:
    from test_source_use_controls import fictional_admit


class LicenseSeparationTests(unittest.TestCase):
    def test_mixed_objects_do_not_inherit(self):
        # Invented decisions exist only to exercise the matching boundary.
        article = ('fictional-A', 'v1', 'article', 'text', 'display', 'public', 'catalog')
        code = ('fictional-A', 'v1', 'code', 'project', 'display', 'public', 'catalog')
        decisions = [
            {'scope': scope, 'state': 'fictional-permitted',
             'evidence': 'fictional-terms', 'reviewer': 'fictional-reviewer'}
            for scope in (article, code)
        ]
        self.assertTrue(fictional_admit(decisions, *article))
        self.assertTrue(fictional_admit(decisions, *code))
        for material, field in [('metadata', 'title'), ('figure', 'image'),
                                ('dataset', 'records'), ('code', 'third-party')]:
            with self.subTest(material=material, field=field):
                self.assertFalse(fictional_admit(decisions, 'fictional-A', 'v1', material,
                                                 field, 'display', 'public', 'catalog'))
        for operation in ('export', 'modify'):
            self.assertFalse(fictional_admit(decisions, 'fictional-A', 'v1', 'article',
                                             'text', operation, 'public', 'catalog'))

    def test_open_article_restricted_dataset_and_proprietary_code(self):
        article = ('fictional-A', 'v1', 'article', 'text', 'display', 'public', 'catalog')
        dataset = ('fictional-A', 'v1', 'dataset', 'records', 'display', 'public', 'catalog')
        code = ('fictional-A', 'v1', 'code', 'project', 'display', 'public', 'catalog')
        def decision(scope, state):
            return {'scope': scope, 'state': state, 'evidence': 'fictional-terms',
                    'reviewer': 'fictional-reviewer'}
        article_decision = decision(article, 'fictional-permitted')
        dataset_decision = decision(dataset, 'denied')
        code_decision = decision(code, 'denied')
        decisions = [article_decision, dataset_decision, code_decision]
        self.assertTrue(fictional_admit(decisions, *article))
        self.assertFalse(fictional_admit(decisions, *dataset))
        self.assertFalse(fictional_admit(decisions, *code))
        # Neither permission is inferred from the other's decision.
        self.assertFalse(fictional_admit([article_decision], *code))
        self.assertFalse(fictional_admit([decision(code, 'fictional-permitted')], *article))

    def test_conflict_and_unknown_do_not_clear(self):
        scope = ('fictional-A', 'v1', 'dataset', 'records', 'display', 'public', 'catalog')
        permitted = {'scope': scope, 'state': 'fictional-permitted',
                     'evidence': 'fictional-terms', 'reviewer': 'fictional-reviewer'}
        self.assertFalse(fictional_admit([{**permitted, 'state': 'unknown'}], *scope))
        self.assertFalse(fictional_admit([permitted, {**permitted, 'state': 'denied'}], *scope))


if __name__ == '__main__':
    unittest.main()
