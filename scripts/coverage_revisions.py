"""Compare two independently reconciled synthetic denominator revisions."""
import argparse
import json
from pathlib import Path

from coverage_denominator import reconcile, scope_sha256, require


def compare(before, after):
    reports = [reconcile(item['scope'], item['fixture'], item['case']) for item in (before, after)]
    scopes = [item['scope'] for item in (before, after)]
    contents = [{k: v for k, v in scope.items() if k != 'version'} for scope in scopes]
    changed = scope_sha256(contents[0]) != scope_sha256(contents[1])
    require(not changed or scopes[0]['version'] != scopes[1]['version'],
            'changed scope requires a new version')
    require(changed or scopes[0]['version'] == scopes[1]['version'],
            'unchanged scope must retain its version')
    rosters = [{work['id'] for work in scope['candidate_roster']} for scope in scopes]
    return {
        'synthetic': True,
        'scope_changed': changed,
        'candidate_membership_changed': rosters[0] != rosters[1],
        'denominator_changed': any(
            scope_sha256(scopes[0][key]) != scope_sha256(scopes[1][key])
            for key in ('boundary', 'expected_sources', 'candidate_roster')
        ),
        'added_candidate_ids': sorted(rosters[1] - rosters[0]),
        'removed_candidate_ids': sorted(rosters[0] - rosters[1]),
        'revisions': [{'version': scope['version'], 'sha256': scope_sha256(scope),
                       'observed': report['coverage']['observed'],
                       'denominator': report['coverage']['denominator'],
                       'known_unobserved': report['coverage']['known_unobserved'],
                       'counts': report['counts'],
                       'global_denominator': None,
                       'source_coverage': report['source_coverage'],
                       'sources': report['sources'],
                       'unresolved': report['unresolved'],
                       'claims': report['claims']}
                      for scope, report in zip(scopes, reports)],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before', type=Path)
    parser.add_argument('after', type=Path)
    args = parser.parse_args()
    try:
        result = compare(*(json.loads(path.read_text(encoding='utf-8')) for path in (args.before, args.after)))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f'invalid revision: {exc}\n')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
