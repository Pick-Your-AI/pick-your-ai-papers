# Continuous integration and dependency maintenance boundary

**PAPER-19.05 · 2026-12-15 · Partial evidence; acceptance pending**

This note advances [#155](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/155) for the repository validation workflow and offline dependency setup at main `b26aeac6ff2a93f0b573d11a00e8148e908f21e1`. It documents inspected local controls, workflow configuration boundaries, and offline regression tests. The required `evidence/work-packages/PAPER-19.05.json` remains absent pending a genuine independent acceptance receipt and separately reviewed validation contract; `scripts/validate_research.py` (`WORK_PACKAGE_RECEIPTS`) is unchanged.

## Scope and assumptions

The validation boundary covers local repository checks and the pull-request/push gate in [ci.yml](../../.github/workflows/ci.yml). No hosted GitHub Actions run was triggered or verified for this revision; local checks do not prove hosted CI execution, branch-protection enforcement, or independent reviewer sign-off. See [SECURITY.md](../../SECURITY.md), [VALIDATION.md](../../docs/VALIDATION.md), [source-security.md](./source-security.md), and [repository-foundation.md](./repository-foundation.md).

## Required offline local validation checks (`PAPER-19.05.T1`)

Every local and CI validation gate runs strictly offline using only the Python standard library (no `requirements.txt`, `pyproject.toml`, `package.json`, third-party package downloads, or provider credentials):

| Check | Command | Purpose |
| --- | --- | --- |
| Planning baseline | `python3 scripts/validate_plan.py` | Verifies canonical planning schemas, scope hashes, issue map, and DAG invariants |
| Research proposals | `python3 scripts/validate_research.py` | Verifies schemas, bounded material intake, registered receipts, and evidence/graph bindings |
| Generated docs drift | `python3 scripts/render_docs.py --check` | Confirms `docs/DELIVERY_PLAN.md` and `docs/BACKLOG.md` match canonical planning |
| Project spec drift | `python3 scripts/build_project_spec.py --check` | Confirms `planning/project-spec.json` matches canonical planning |
| Regression suite | `python3 -m unittest discover -s tests -v` | Runs all offline unit and schema boundary suites |

Local execution requires no network access and zero secrets (`GITHUB_TOKEN` or model provider keys are never read by these checks).

## Least-privilege CI and action pinning (`PAPER-19.05.T2`)

Workflows separate read-only contributor validation from privileged repository automation:

| Workflow | Trigger | Permissions & Secret Boundary | Action Pinning Status at `b26aeac6f` |
| --- | --- | --- | --- |
| [ci.yml](../../.github/workflows/ci.yml) | `pull_request`, `push` (`main`), `workflow_dispatch` | Top-level `permissions: contents: read`; `persist-credentials: false`; no `secrets.*` referenced | `actions/checkout@11d5960a326750d5838078e36cf38b85af677262` and `actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065` pinned to 40-hex SHAs on `ubuntu-24.04` with Python `3.12` |
| [reconcile-native-relations.yml](../../.github/workflows/reconcile-native-relations.yml) | Restricted `push` (`contrib/papers-bootstrap/foundation`, `planning/issue-map.json`) | Top-level `permissions: {}`; job `issues: write` gated by exact repo ID, non-fork, non-forced push, and named actor conditions; `persist-credentials: false` | `actions/checkout@11d5960a326750d5838078e36cf38b85af677262` pinned to 40-hex SHA |
| [brand-check.yml](../../.github/workflows/brand-check.yml) | `pull_request`, `push` (`main`) | Top-level `permissions: contents: read` | Calls `Pick-Your-AI/pick-your-ai-brand-kit/.github/workflows/brand-check.yml@v1` (the remaining floating tag reference at `b26aeac6f`) |
| [pullfrog.yml](../../.github/workflows/pullfrog.yml) | `workflow_dispatch` only | Top-level `contents: read`; job `id-token: write`; `persist-credentials: false`; provider keys isolated from contributor CI | Both `actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803` (pinned in `#257`) and `pullfrog/pullfrog@5925b5b60b78ecc44c906da3128ba015806694a8` are 40-hex SHA-pinned at `b26aeac6f` |

Contributor validation in [ci.yml](../../.github/workflows/ci.yml) remains strictly separated from privileged issue writes and provider credentials. The remaining floating tag reference in [brand-check.yml](../../.github/workflows/brand-check.yml) (`@v1`) is left unchanged here and recorded accurately as an open maintenance observation rather than edited outside scope.

### Scope of static workflow and offline checks in `tests/test_paper_19_05_ci_dependencies.py`

- **Stdlib-only static YAML pattern checks (not a full YAML parser or hosted GitHub Actions policy evaluator):** `extract_permission_entries` and `check_read_only_ci_workflow` inspect top-level and job-level `permissions:` scalars (`read-all`, `write-all`, `{}`), inline flow mappings (`{ contents: read, ... }`), and multi-line indented block mappings (`<scope>: <access>`), requiring top-level `contents: read` or `{}` and rejecting any top-level or job-level `write-all` or `*: write` escalation. `extract_uses_specs` inspects both `uses:` and list-item `- uses:` step lines (ignoring `#` comment lines, stripping trailing inline comments and surrounding quotes) so floating tags, `docker://`, local `./` refs, and unapproved actions are rejected alongside `secrets.` references.
- **Selected Python-API network patching (not OS-level isolation):** `test_repo_has_no_third_party_manifests_and_validators_run_offline` patches `socket.create_connection`, `socket.getaddrinfo`, `socket.socket.connect`, and `urllib.request.urlopen` during `validate_research.validate` and `validate_plan.validate`; this checks Python-level network calls in those entry points rather than proving OS or subprocess confinement.

## Honest hosted-execution reporting (`PAPER-19.05.T3`)

1. A local pass (`validate_plan.py`, `validate_research.py`, `render_docs.py --check`, `build_project_spec.py --check`, `unittest`) verifies local checkout integrity only and **must never be reported as a hosted CI pass** without an observed GitHub Actions run receipt for the exact submitted commit SHA.
2. When hosted CI is unavailable, unrun, or fails due to permissions or runner environment differences, record the unavailable status or exact error instead of claiming or inferring a pass.
3. Automated checks and regression tests (`tests/test_paper_19_05_ci_dependencies.py`) do not substitute for independent human review at the exact submitted revision or create an acceptance receipt.

## Remaining gates

- Independent reviewer inspection and dated acceptance receipt (`evidence/work-packages/PAPER-19.05.json`) once a separately reviewed schema contract is registered in `scripts/validate_research.py`.
- Hosted GitHub Actions run readback on the exact submitted commit SHA.
- Upstream prerequisite completion (`PAPER-19.02`, `PAPER-19.04`).
