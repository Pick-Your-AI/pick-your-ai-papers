# Repository foundation readback

**PAPER-19.01 · 2026-12-12 · Partial delivery · Acceptance pending**

This is the canonical note for PAPER-19.01. It preserves the dated observations adapted from Timothy Wayne Gregg's December 2 donor note at `ae2e66f0244797ea97974d9497592b5c4db2bfec` and the December 8 API readback. The December 12 section preserves the reported comparison of the repository metadata with the exact default-branch tree. [Work package #151](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/151)

## Verify remote resources — 2026-12-12 UTC

The repository metadata snapshot fetched at 00:52:01 UTC identifies the repository as public and records `main` at `ee46ebf0ee11bef73a4eb12e5817d39cd0504cea`. The Git tree at that revision contains nonempty `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `LICENSE`, along with the earlier revision of this note. The acceptance receipt at `evidence/work-packages/PAPER-19.01.json` is still pending. [Exact source tree](https://github.com/Pick-Your-AI/pick-your-ai-papers/tree/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea)

The issue-metadata rows below record the December 12 comparison as reported. The original issue response is unavailable for independent replay.

| Check | Reported snapshot result | Source |
| --- | --- | --- |
| Stable issue identities and scopes | The report lists 170 open issues. Each of the 165 planned records had a unique stable marker, matched the committed issue map by node ID, issue number and URL, and passed the scope digest and canonical issue-body checks. The five unmarked issues fell outside the planned baseline. | [Pinned backlog](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea/planning/project-backlog.json), [pinned issue map](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea/planning/issue-map.json), [repository issues](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues) |
| Native relationships | The December 12 report records 164 matching internal parent pointers and a matching external parent pointer for the program. It reports that the complete incoming blocker lists for all 165 planned records matched all 270 declared edges, with zero missing or additional edges. It lists #150 as #151's parent and zero incoming blockers for #151. | [Work package #151](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/151), [external parent Research #509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509) |
| Project configuration and access | The snapshot covers repository and issue metadata. Current Project #9 fields, saved views, membership and access roles, repository team grants, effective rules, and hosted check results for this revision still need readback. The December 8 read found a Project title that differed from the specification, confirmed the expected field definitions, and could not read the saved views. | [Dated Project receipt](../../planning/project-ui-readback.json), [dated repository receipt](../../planning/repository-readback.json) |

To check a retained issue snapshot against the planning baseline, use `github_support.issue_index` on the snapshot's issues and `github_support.records` on the pinned backlog. For each record, compare the issue-map identity, `github_support.digest`, and `verify_github.issue_body_problems`. Compare the parent URL with the issue map or the external program parent. Confirm that each `blockedBy` connection has no next page, then compare its URLs to the declared prerequisites resolved through the issue map. [Comparison helpers](../../scripts/github_support.py), [body verifier](../../scripts/verify_github.py)

The two offline boundary cases below passed again with the December 12 source tree. Even with both planning readbacks and a synthetic local receipt present, the audit rejected establishment when the repository response was unavailable and when the Project response was missing. Current Project configuration requires its own remote readback. [Audit entry point](../../scripts/verify_github.py)

The acceptance packet still needs current access and Project evidence, a reviewed validation contract for the receipt, and an identified independent reviewer’s dated disposition at the exact revision. The receipt records checked criteria, failures and limitations. Obtain the native assignee’s disposition and any applicable rights and receiving-owner decisions before changing issue or Project state. [Receipt contracts](../../evidence/README.md#pending-work-package-observation-receipts), [contribution rules](../../CONTRIBUTING.md#acceptance-and-closure)

## Native dependency verification — 2026-12-13 UTC

The repository issue snapshot fetched at `2026-12-13T17:30:25.354243Z` lists #156 in #151's outgoing `blocking` connection and #151 in #156's incoming `blockedBy` connection. Both lists were read in full. #151's incoming blocker list was also complete and empty. [Work package #151](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/151), [dependent #156](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/156)

## Direct API readback — 2026-12-08 UTC

These responses were collected separately, not as an atomic transaction; comparison completed at 14:18:17 UTC. Private rosters, collaborator roles, extra field names and item-level field values are not published here. Current scope is repository/governance presence, the baseline issue identity/parent graph, and the accessible Project metadata/field definitions.

| Read-only check | Observed result | Reproducible source |
| --- | --- | --- |
| Repository/default branch | Repository ID `1430404173`, public, neither archived nor disabled; default branch `main`, protected, at `67a50c68b94cfbac24d6cbc8f500a2c9a26aa820`. The REST branch/commit results and Git remote refs agree. GitHub marks this commit unsigned, not signature-verified. | [Repository API](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers), [branch API](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/branches/main), [exact commit](https://github.com/Pick-Your-AI/pick-your-ai-papers/commit/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820) |
| Governance source | README, AGENTS, CONTRIBUTING, SECURITY and LICENSE are present/nonempty; all five Git blob IDs match the complete API tree and local exact-commit objects. Their scope/review, private-reporting and original-material license boundaries were read. Both #151 deliverables are absent at this main revision. | [Exact tree](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/git/trees/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820?recursive=1), [governance source](https://github.com/Pick-Your-AI/pick-your-ai-papers/tree/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820) |
| Historical foundation publication | GitHub reports #166 and #167 merged, and merge commits `e2a603c45f2b19eaaa90ac220b8ebbae873dbd62` and `6fd2f8625b784331bed3e7c164587dc8253e8c38` are ancestors of the observed main head. This establishes merged source ancestry, not acceptance of PAPER-19.01. | [#166](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/166), [#167](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/167) |
| Stable issue identities and scopes | Two authenticated issue pages returned 170 issues. All **165 baseline records** resolve uniquely to the numbers in the committed issue map; all 165 scope hashes and baseline body comparisons match. No duplicate baseline stable markers were found. The five additional issues are not silently added to the planning denominator. | [Pinned backlog](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/planning/project-backlog.json), [issue map](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/planning/issue-map.json), [GitHub GraphQL](https://api.github.com/graphql) |
| Native hierarchy | All 165 returned parent pointers match the baseline: 164 internal relations plus the program's external parent Research #509. The scoped path is #151 → #150 → #1 → Research #509. Separate REST reads return no children or incoming blockers for #151. This is not a fresh audit of all 270 historical blocker edges or every reciprocal child connection. | [#151 parent](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/parent), [#150 parent](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/150/parent), [program parent](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/1/parent), [children](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/sub_issues), [blockers](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/dependencies/blocked_by) |
| Branch/check readback | Effective rules include update/deletion/non-fast-forward restrictions, one approving review, latest-push approval and required `validate`. The exact observed main head has a completed successful `validate` check. No bypass actors or private role details are reproduced. | [Effective rules](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/rules/branches/main), [main job](https://github.com/Pick-Your-AI/pick-your-ai-papers/actions/runs/47537413606/job/145727835737) |
| Project metadata/fields | Authenticated REST identifies public, open Project #9. Its title differs from the committed specification. All **17 expected field definitions**, including types and ordered options, match within 30 uniquely named returned fields. This verifies definitions only, not item memberships/values or collaborator permissions. | [Project API](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9), [fields API](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9/fields?per_page=100), [pinned specification](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/planning/project-spec.json) |
| Unavailable Project operations | GET `orgs/Pick-Your-AI/projectsV2/9/views?per_page=100` returned **404**. A read-only GraphQL `projectV2(number:9)` fields/views query returned **INSUFFICIENT_SCOPES**, requiring `read:project`. No permission change, alternate identity, browser fallback or further Project access attempt followed. Current saved-view settings, UI column positions, collaborator roles and full item values remain unverified. | [Attempted views endpoint](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9/views?per_page=100), [GraphQL endpoint](https://api.github.com/graphql) |

For the issue comparison, the GraphQL query selected `repository.issues(first:100, after:$endCursor)` with `number`, `title`, `body`, `url`, `parent { number url }`, and `pageInfo { hasNextPage endCursor }`. Both pages completed. Compare the stable marker and `scope-sha256` using the existing `github_support.records`/`digest`, run `verify_github.issue_body_problems`, then compare parent URLs to the committed issue map. Do not copy native assignees into role declarations or derive ownership from a planning label. The native assignment was read and preserved; this note records no new ownership acceptance.

The README and setup receipts contain setup-era claims about pending merge, empty assignees and blocked configuration. Those dated statements cannot substitute for the fresh results above. Neither a current field-definition match nor local files establish the inaccessible views/access state. No canonical planning, generated docs, assignments, Project fields or settings were changed.

## Delivery and acceptance limits — 2026-12-08 UTC

Related open work stays separate: #170 concerns planning tests; #171 concerns the audience outcome; #172/#173 concern other work-package notes/receipts; #181 registers only their two pending receipt paths. None supplies a PAPER-19.01 acceptance receipt. No acceptance comment or such receipt was observed for #151 on this readback. Existing strict JSON registration is preserved.

Local verification for this note uses the normal planning, research, generated-doc and Project-spec checks and regression suite; results are recorded in the PR at its exact head. The main job linked above belongs to the observed default-branch commit, not this contribution. This partial note needs the existing native assignee's disposition and a genuine independent reviewer receipt naming the reviewed revision, criteria, failures and limitations before the second deliverable or acceptance can be claimed. No repository/Project establishment acceptance, operating service or scholarly assertion follows.

## Historical donor record — 2026-12-02

The following is the original preparer's dated report, retained for provenance rather than promoted to a new observation. Its historical runtime and access claims were **not rerun or treated as current acceptance**. Identity and Project-field-value details are redacted here, the absent receipt link is made literal, and headings are nested; the original donor text remains unchanged in local evidence. Original donor-note SHA-256: `f2b3f267aaf10b3493c881a5ca613fef49a93e0a517f1d918cdddcbf77531c7f`.


**PAPER-19.01 · 2026-12-02 · Acceptance pending**

This work package verifies the Papers repository, the native issue and its planning context, and the portions of Project #9 visible on the permitted GitHub surfaces. The scope is repository and planning evidence. Scholarly catalog publication, production operation, and source-use decisions have their own gates. The donor also prepared `evidence/work-packages/PAPER-19.01.json`; that pending receipt is not included in this contribution. [Issue #151](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/151)

### Verify remote resources

| Check | Observed on 2026-12-02 UTC | Source |
| --- | --- | --- |
| Repository and default branch | Public repository `1430404173`, default branch `main`, protected. The live head was `12a9948799ed73e6efe468418e9d339dc5a1ff14` with GitHub signature verification `true` and reason `valid`. | [Repository metadata](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers), [commit](https://github.com/Pick-Your-AI/pick-your-ai-papers/commit/12a9948799ed73e6efe468418e9d339dc5a1ff14) |
| Governance publication | The complete tree at that head contains `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `LICENSE`. It contains the historical foundation merge from PR #166. Both deliverables for this issue were absent from that default-branch tree at readback. | [Exact tree](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/git/trees/12a9948799ed73e6efe468418e9d339dc5a1ff14?recursive=1), [historical foundation PR](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/166) |
| Issue and native relations | The exact stable-ID title search returned only #151. Its scope digest matches the signed planning record. It was open with one assignee (identity omitted here), assignment event `38022207807` on 2026-12-02 at 23:25:36 UTC. The native parent is #150 (`PAPER-19`). The scoped read returned zero native children and zero incoming blockers. The issue task checklist is part of the issue body. | [Issue](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/151), [events](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/events), [parent](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/parent), [children](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/sub_issues), [incoming blockers](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/dependencies/blocked_by), [signed backlog](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/project-backlog.json) |
| Repository access | The authenticated repository teams readback matched the four baseline team grants documented in the signed repository validation checkpoint. | [Published validation checkpoint](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/docs/VALIDATION.md#L26-L31), [organization contribution policy](https://github.com/Pick-Your-AI/.github/blob/6446f03cf576cb01046fd1189efd43f7e5f02c8d/CONTRIBUTING.md) |
| Branch rules and hosted check | Effective `main` rules restrict updates, deletion, and non-fast-forward changes. A PR requires one approval, including approval of the latest push, and the `validate` status check. The hosted `validate` job succeeded for the exact observed `main` head. | [Effective rules](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/rules/branches/main), [hosted job](https://github.com/Pick-Your-AI/pick-your-ai-papers/actions/runs/42405819285/job/128503159290) |

These checks were read-only. The October setup receipts describe the preparation and publication sequence for the full program. The December reads above cover the repository and the native relationships for this work package. [Dated repository readback](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/repository-readback.json)

### Project #9 configuration and acceptance

The signed October 23 source at blob `f4169b3e8a9c1b85aee8e6eea43caefcba851ca5` verified all 17 expected field definitions within 27 native fields at 04:45:30 UTC, and 11 saved-view configurations at 05:50:41 UTC. It records `complete_public_planning_configuration_verified: true` and `configuration_accepted: false`. Repository access and rules, independent approval of the latest push, merge, default-branch verification, and Foundation acceptance were separate gates in that receipt. [Signed Project readback](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/project-ui-readback.json)

- The live public Project kept node `PVT_kwDOFHg4Xc4BoUHz` and now had the title **Pick Your AI — Research — AI Papers & Index**. REST returned 30 unique native fields. All 17 expected fields still matched their names, types, and ordered option names in the signed specification. Three fields were additional to the historical field set; their names are omitted here. [Project metadata](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9), [field readback](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9/fields?per_page=100), [signed specification](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/project-spec.json)
- The public page returned 20 saved-view entries in `script#memex-views`. All 11 historical view numbers, names, layouts, filters, grouping and sorts matched the dated evidence. For those 11, the visible-field lists in the publicly served descriptors differed from the dated comparison lists. Physical UI column positions remain unverified. [Public Project](https://github.com/orgs/Pick-Your-AI/projects/9)
- Project item `280623448` was active and linked to issue #151. Its 17 controlled option IDs and names matched the dated values for this item, with item-level field names/values omitted here. [Item readback](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9/items/280623448)
- The configured-view REST probe returned HTTP 404. The authenticated GraphQL Project query returned `INSUFFICIENT_SCOPES` for `read:project`. Full current verification of saved-view settings, Project collaborator roles, and all items' controlled values remains open. Work-package acceptance is pending.

To reproduce the scoped readback, compare `gh api repos/Pick-Your-AI/pick-your-ai-papers/commits/main` and `git ls-remote origin HEAD refs/heads/main`. Read the issue, events, parent, and Project item from the endpoints above. Compare the Project fields by name, uppercased `data_type`, and ordered option names, extracting `name.raw` from REST option objects. For the item read, pass the comma-separated numeric IDs from `item_value_evidence.controlled_field_definitions` in the signed receipt as the GET `fields` query parameter. Parse the public page’s `memex-views` JSON script and compare the numbered descriptors against the dated receipt, using its later observations for views #2 and #3. Each response has its own observation time.

### Offline boundary check

An isolated checkout of the signed base contained both planning readbacks and an empty synthetic JSON file at the requested evidence path. The unmodified `verify_github.audit_live` stopped when the fixture withheld the repository read. With a synthetic repository response, it stopped again when the Project response was missing. Both cases passed. This tests the requirement that establishing remote repository and Project state requires actual remote readback. [Audit implementation](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/verify_github.py)

To reproduce from the repository root on Python 3.12, archive the signed base into a temporary tree and use the existing read-only audit with a stub transport.

```bash
fixture=$(mktemp -d)
trap 'rm -rf -- "$fixture"' EXIT
git archive 12a9948799ed73e6efe468418e9d339dc5a1ff14 | tar -x -C "$fixture"
mkdir -p "$fixture/evidence/work-packages"
printf '{}\n' > "$fixture/evidence/work-packages/PAPER-19.01.json"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$fixture/scripts" python3 - "$fixture" <<'PY'
from pathlib import Path
import sys

from github_support import SetupError
from verify_github import audit_live


class SyntheticClient:
    def __init__(self, repository_available):
        self.repository_available = repository_available
        self.calls = []

    def api(self, path):
        self.calls.append(path)
        if not self.repository_available:
            raise SetupError("offline repository read unavailable")
        return {"private": False}

    def graphql(self, query, variables):
        assert "projectV2" in query and variables["number"] == 9
        self.calls.append("Project #9")
        return {"organization": {"projectV2": None}}


root = Path(sys.argv[1])
assert (root / "planning/project-ui-readback.json").is_file()
assert (root / "planning/repository-readback.json").is_file()
repository = "repos/Pick-Your-AI/pick-your-ai-papers"
for available, error, calls in [
    (False, "offline repository read unavailable", [repository]),
    (True, "Requested Project is missing or inaccessible; no verification claimed",
     [repository, "Project #9"]),
]:
    client = SyntheticClient(available)
    try:
        audit_live(client, root, 9)
    except SetupError as exc:
        assert str(exc) == error
    else:
        raise AssertionError("local receipts were treated as live verification")
    assert client.calls == calls
PY
```

### Remaining acceptance gates

The signed base passed the five normal CI commands locally, including 139 regression tests. A separate isolated run of `python3 scripts/validate_research.py --root "$fixture"` with valid `{}` at `evidence/work-packages/PAPER-19.01.json` exited 1 with `unregistered JSON artifact`. The candidate passed planning validation, the generated-document and Project-spec checks, and both offline boundary cases. Its research validator returned the same registration error, and 21 of 139 regression tests failed with that error. The existing validator requires a registered validation contract for every JSON artifact under `evidence/`. This issue scopes the change to the two deliverables. Clearing the required `validate` check needs a separately authorized validation contract for the receipt. [Validator registration check](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/validate_research.py#L395-L401)

Acceptance requires an eligible GitHub reviewer from a different account to record the exact reviewed revision, scope, and disposition. Candidate hosted checks and the eventual default-branch tree require separate readback. The historical hosted job and the offline fixture support only the observations described above. [Repository review rules](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/CONTRIBUTING.md#branches-review-and-ownership)
