"""Fictional example of bounded coauthorship projection; not production intake."""
import itertools
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def project(fixture):
    """Keep version observations and author order; count each work once per pair."""
    edges = {}
    for source in fixture['sources']:
        authors = source['authors']
        for (i, left), (j, right) in itertools.combinations(enumerate(authors), 2):
            if left is None or right is None or left == right:
                continue
            key = tuple(sorted((left, right)))
            edge = edges.setdefault(key, {'works': set(), 'observations': []})
            edge['works'].add(source['work'])
            edge['observations'].append({
                'source': source['id'], 'date': source['date'],
                'cohort': fixture['cohort'], 'author_order': [left, right],
                'positions': [i + 1, j + 1],
            })
    return edges


class CollaborationFixtureTests(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads((ROOT / 'tests/fixtures/paper-04-05/collaboration.json').read_text())
        self.edges = project(self.fixture)

    def test_order_and_duplicate_versions(self):
        edge = self.edges[('fiction:author:a', 'fiction:author:b')]
        self.assertEqual(edge['works'], {'fiction:work:1'})
        self.assertEqual([o['source'] for o in edge['observations']], ['fiction:paper:1:v1', 'fiction:paper:1:v2'])
        self.assertEqual(edge['observations'][0]['author_order'], ['fiction:author:b', 'fiction:author:a'])
        self.assertEqual(edge['observations'][0]['positions'], [1, 2])
        self.assertEqual(edge['observations'][0]['cohort'], 'fiction:cohort:35')
        self.assertEqual(edge['observations'][0]['date'], '2020-01-01')

    def test_affiliation_is_not_collaboration(self):
        self.assertNotIn(('fiction:author:a', 'fiction:author:e'), self.edges)
        changed = dict(self.fixture, affiliations=[])
        self.assertEqual(project(changed), self.edges)

    def test_unresolved_author_does_not_create_identity(self):
        self.assertIn(('fiction:author:a', 'fiction:author:d'), self.edges)
        self.assertTrue(all(None not in pair for pair in self.edges))
        self.assertEqual(self.edges[('fiction:author:a', 'fiction:author:d')]['observations'][0]['positions'], [1, 3])

    def test_consortium_is_pairwise_without_quality_ranking(self):
        first_work = [e for e in self.edges.values() if 'fiction:work:1' in e['works']]
        self.assertEqual(len(first_work), 3)
        self.assertTrue(all(len(e['works']) == 1 for e in first_work))


if __name__ == '__main__':
    unittest.main()
