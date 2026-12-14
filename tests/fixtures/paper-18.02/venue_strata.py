"""An invented venue-strata example; no source is queried."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'scripts'))
from coverage_denominator import reconcile, scope_sha256


def example():
    results = {}
    for venue, capture_status in [('Imaginary Journal', 'available'), ('Imaginary Workshop', 'missing')]:
        scope = {'synthetic': True, 'version': 'strata-v1',
                 'boundary': {'venue': venue, 'publication_dates_inclusive': ['2025-01-01', '2025-12-31'],
                              'languages': ['en'], 'domains': ['fiction']},
                 'roster_basis': 'invented independent enumeration', 'expected_sources': ['fixture:' + venue],
                 'candidate_roster': [{'id': venue + ':' + str(i), 'venue': venue,
                                       'publication_date': '2025-06-01', 'language': 'en', 'domain': 'fiction'}
                                      for i in range(2)]}
        fixture = {'synthetic': True, 'scope_version': scope['version'], 'scope_sha256': scope_sha256(scope),
                   'screening': {}, 'published_fixture_work_ids': [], 'captures': {}, 'cases': {'batch': []}}
        if capture_status == 'available':
            fixture['captures']['capture'] = {'source_id': scope['expected_sources'][0], 'status': 'available',
                                               'reason': None, 'records': [
                                                   {'observation_id': 'row-' + str(i), 'work_id': work['id']}
                                                   for i, work in enumerate(scope['candidate_roster'])]}
            fixture['cases']['batch'] = ['capture']
            fixture['screening'] = {scope['candidate_roster'][0]['id']: {'disposition': 'excluded', 'reason': 'fictional criteria mismatch'},
                                    scope['candidate_roster'][1]['id']: {'disposition': 'admitted', 'reason': 'fictional criteria match'}}
        report = reconcile(scope, fixture, 'batch')
        counts = report['counts']
        results[venue] = {'search': {'observed': report['coverage']['observed'] if capture_status == 'available' else None,
                                      'roster': report['coverage']['denominator']},
                          'screening': {'excluded': counts['excluded'] if capture_status == 'available' else None,
                                        'screened': counts['screened'] if capture_status == 'available' else None},
                          'source_status': report['sources'][scope['expected_sources'][0]]['status'],
                          'global_denominator': report['coverage']['global_denominator']}
    return results


if __name__ == '__main__':
    import json
    print(json.dumps(example(), indent=2, sort_keys=True))
