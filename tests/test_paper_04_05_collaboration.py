"""Fictional example of bounded coauthorship projection; not production intake."""
import itertools
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def project(fixture):
    """Keep version observations and author order; count each work once per pair."""
    edges = {}
    unresolved = []
    for source in fixture['sources']:
        authors = source['authors']
        slots = [i + 1 for i, author in enumerate(authors) if author is None]
        if slots:
            unresolved.append({'source': source['id'], 'work': source['work'],
                               'author_count': len(authors), 'positions': slots})
        for (i, left), (j, right) in itertools.combinations(enumerate(authors), 2):
            if left is None or right is None or left == right:
                continue
            key = tuple(sorted((left, right)))
            edge = edges.setdefault(key, {'works': set(), 'observations': []})
            edge['works'].add(source['work'])
            edge['observations'].append({
                'source': source['id'], 'date': source['date'],
                'cohort': fixture['cohort'], 'author_order': [left, right],
                'positions': [i + 1, j + 1], 'author_count': len(authors),
                'unresolved_author_count': len(slots),
            })
    return {'edges': edges, 'unresolved': unresolved}


class CollaborationFixtureTests(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads((ROOT / 'tests/fixtures/paper-04-05/collaboration.json').read_text())
        self.projection = project(self.fixture)
        self.edges = self.projection['edges']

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
        self.assertEqual(project(changed), self.projection)
        sources = {source['id']: source for source in self.fixture['sources']}
        for affiliation in self.fixture['affiliations']:
            self.assertIn(affiliation['author'], sources[affiliation['source']]['authors'])

    def test_unresolved_author_does_not_create_identity(self):
        self.assertIn(('fiction:author:a', 'fiction:author:d'), self.edges)
        self.assertTrue(all(None not in pair for pair in self.edges))
        observation = self.edges[('fiction:author:a', 'fiction:author:d')]['observations'][0]
        self.assertEqual(observation['positions'], [1, 3])
        self.assertEqual((observation['author_count'], observation['unresolved_author_count']), (3, 1))
        self.assertEqual(self.projection['unresolved'], [{'source': 'fiction:paper:2:v1',
                         'work': 'fiction:work:2', 'author_count': 3, 'positions': [2]}])
        for authors in (['fiction:author:a', None], ['fiction:author:a', 'fiction:author:d', None]):
            fixture = dict(self.fixture, sources=[dict(self.fixture['sources'][0], authors=authors)])
            result = project(fixture)
            self.assertEqual(result['unresolved'][0]['positions'], [len(authors)])
            self.assertEqual(result['unresolved'][0]['author_count'], len(authors))
            self.assertTrue(all(None not in pair for pair in result['edges']))
            if len(authors) == 2:
                self.assertEqual(result['edges'], {})
            else:
                self.assertEqual(next(iter(result['edges'].values()))['observations'][0]['unresolved_author_count'], 1)

    def test_consortium_is_pairwise_without_quality_ranking(self):
        first_work = [e for e in self.edges.values() if 'fiction:work:1' in e['works']]
        self.assertEqual(len(first_work), 3)
        self.assertTrue(all(len(e['works']) == 1 for e in first_work))


if __name__ == '__main__':
    unittest.main()
