# Repository foundation verification

**PAPER-19.01 · 2026-12-02 · Acceptance pending**

This work package verifies the Papers repository, the native issue and its planning context, and the portions of Project #9 visible on the permitted GitHub surfaces. The scope is repository and planning evidence. Scholarly catalog publication, production operation, and source-use decisions have their own gates. The [work-package receipt](../../evidence/work-packages/PAPER-19.01.json) records the observations, test result, and outstanding dispositions. [Issue #151](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/151)

## Verify remote resources

| Check | Observed on 2026-12-02 UTC | Source |
| --- | --- | --- |
| Repository and default branch | Public repository `1430404173`, default branch `main`, protected. The live head was `12a9948799ed73e6efe468418e9d339dc5a1ff14` with GitHub signature verification `true` and reason `valid`. | [Repository metadata](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers), [commit](https://github.com/Pick-Your-AI/pick-your-ai-papers/commit/12a9948799ed73e6efe468418e9d339dc5a1ff14) |
| Governance publication | The complete tree at that head contains `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `LICENSE`. It contains the historical foundation merge from PR #166. Both deliverables for this issue were absent from that default-branch tree at readback. | [Exact tree](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/git/trees/12a9948799ed73e6efe468418e9d339dc5a1ff14?recursive=1), [historical foundation PR](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/166) |
| Issue, owner, and native relations | The exact stable-ID title search returned only #151. Its scope digest matches the signed planning record. It was open with sole assignee `CompleteDotTech`, assignment event `38022207807` on 2026-12-02 at 23:25:36 UTC. The native parent is #150 (`PAPER-19`). The scoped read returned zero native children and zero incoming blockers. The issue task checklist is part of the issue body. | [Issue](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/151), [events](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/events), [parent](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/parent), [children](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/sub_issues), [incoming blockers](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/151/dependencies/blocked_by), [signed backlog](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/project-backlog.json) |
| Repository access | The authenticated repository teams readback matched the four baseline team grants documented in the signed repository validation checkpoint. | [Published validation checkpoint](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/docs/VALIDATION.md#L26-L31), [organization contribution policy](https://github.com/Pick-Your-AI/.github/blob/6446f03cf576cb01046fd1189efd43f7e5f02c8d/CONTRIBUTING.md) |
| Branch rules and hosted check | Effective `main` rules restrict updates, deletion, and non-fast-forward changes. A PR requires one approval, including approval of the latest push, and the `validate` status check. The hosted `validate` job succeeded for the exact observed `main` head. | [Effective rules](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/rules/branches/main), [hosted job](https://github.com/Pick-Your-AI/pick-your-ai-papers/actions/runs/42405819285/job/128503159290) |

These checks were read-only. The October setup receipts describe the preparation and publication sequence for the full program. The December reads above cover the repository and the native relationships for this work package. [Dated repository readback](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/repository-readback.json)

## Project #9 configuration and acceptance

The signed October 23 source at blob `f4169b3e8a9c1b85aee8e6eea43caefcba851ca5` verified all 17 expected field definitions within 27 native fields at 04:45:30 UTC, and 11 saved-view configurations at 05:50:41 UTC. It records `complete_public_planning_configuration_verified: true` and `configuration_accepted: false`. Repository access and rules, independent approval of the latest push, merge, default-branch verification, and Foundation acceptance were separate gates in that receipt. [Signed Project readback](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/project-ui-readback.json)

- The live public Project kept node `PVT_kwDOFHg4Xc4BoUHz` and now had the title **Pick Your AI — Research — AI Papers & Index**. REST returned 30 unique native fields. All 17 expected fields still matched their names, types, and ordered option names in the signed specification. The three additions to the historical field set were Team Workstream, Contributor credit, and Contribution evidence. [Project metadata](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9), [field readback](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9/fields?per_page=100), [signed specification](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning/project-spec.json)
- The public page returned 20 saved-view entries in `script#memex-views`. All 11 historical view numbers, names, layouts, filters, grouping and sorts matched the dated evidence. For those 11, the visible-field lists in the publicly served descriptors differed from the dated comparison lists. Physical UI column positions remain unverified. [Public Project](https://github.com/orgs/Pick-Your-AI/projects/9)
- Project item `280623448` was active and linked to issue #151. Its 17 controlled option IDs and names matched the dated values for this item, including Status `Backlog`, Readiness `Needs Input`, and Acceptance Status `Not Accepted`. [Item readback](https://api.github.com/orgs/Pick-Your-AI/projectsV2/9/items/280623448)
- The configured-view REST probe returned HTTP 404. The authenticated GraphQL Project query returned `INSUFFICIENT_SCOPES` for `read:project`. Full current verification of saved-view settings, Project collaborator roles, and all items' controlled values remains open. Work-package acceptance is pending.

To reproduce the scoped readback, compare `gh api repos/Pick-Your-AI/pick-your-ai-papers/commits/main` and `git ls-remote origin HEAD refs/heads/main`. Read the issue, events, parent, and Project item from the endpoints above. Compare the Project fields by name, uppercased `data_type`, and ordered option names, extracting `name.raw` from REST option objects. For the item read, pass the comma-separated numeric IDs from `item_value_evidence.controlled_field_definitions` in the signed receipt as the GET `fields` query parameter. Parse the public page’s `memex-views` JSON script and compare the numbered descriptors against the dated receipt, using its later observations for views #2 and #3. Each response has its own observation time.

## Offline boundary check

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

## Remaining acceptance gates

The signed base passed the five normal CI commands locally, including 139 regression tests. A separate isolated run of `python3 scripts/validate_research.py --root "$fixture"` with valid `{}` at `evidence/work-packages/PAPER-19.01.json` exited 1 with `unregistered JSON artifact`. The candidate passed planning validation, the generated-document and Project-spec checks, and both offline boundary cases. Its research validator returned the same registration error, and 21 of 139 regression tests failed with that error. The existing validator requires a registered validation contract for every JSON artifact under `evidence/`. This issue scopes the change to the two deliverables. Clearing the required `validate` check needs a separately authorized validation contract for the receipt. [Validator registration check](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/validate_research.py#L395-L401)

Acceptance requires an eligible GitHub reviewer from a different account to record the exact reviewed revision, scope, and disposition. Candidate hosted checks and the eventual default-branch tree require separate readback. The historical hosted job and the offline fixture support only the observations described above. [Repository review rules](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/CONTRIBUTING.md#branches-review-and-ownership)
