# Repository Vocabulary Index — `pick-your-ai-papers`

Source map for `Pick-Your-AI/pick-your-ai-papers` (`Refs #176`), grounded in the files on `main` and paired with [GLOSSARY.md](GLOSSARY.md) and [llms.txt](llms.txt). This index locates where scholarly identities, schemas, controlled statuses, planning identifiers, and governance boundaries live; it does not define terms itself or promote withheld proposals into admitted catalog records.

**Baseline status:** Foundation prepared in [planning/release-manifest.json](planning/release-manifest.json); the four seed metadata proposals in `catalog/proposals/` remain `publication_status: withheld` and independent research acceptance remains pending.

## Vocabulary & Agent Governance Entry Points

| Path | What it defines / holds |
| --- | --- |
| [`INDEX.md`](INDEX.md) | This repository-local vocabulary and source-of-truth index (`#176`). |
| [`GLOSSARY.md`](GLOSSARY.md) | Draft mapping of scholarly identity, evidence, rights, and planning concepts to `Knowledge-Base` `upper.*` and `term.*` IDs (`#177`). |
| [`llms.txt`](llms.txt) | Static AI-reader entry point citing pinned `Knowledge-Base` definitions, upstream boundaries, untrusted-data inoculation (`data-quality#9`), and adversarial fixture candidates (`#180`). |
| [`AGENTS.md`](AGENTS.md) | Contributor and agent rules, scientific/source integrity boundaries, validation commands, and delivery/escalation rules. |
| [`README.md`](README.md) | Repository scope, cross-repo ownership boundaries, directory map, validation commands, and foundation delivery status. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Research intake sequence, branch/review rules, validation limits, acceptance criteria, and routing-decision escalation ladder. |
| [`SECURITY.md`](SECURITY.md) | Private vulnerability and restricted-material removal reporting routes. |
| [`SUPPORT.md`](SUPPORT.md) | Public question and correction intake boundaries. |
| [`.github/CODEOWNERS`](.github/CODEOWNERS) | Existing repository code-owner rules (`#178` vocabulary-path coverage remains tracked separately). |

## Schemas (JSON Schema Draft 2020-12)

| Path | What it defines / holds |
| --- | --- |
| [`schemas/scholarly-record.schema.json`](schemas/scholarly-record.schema.json) | Proposed `0.1.0` scholarly record contract: `work`, `manifestation`, `revision`, `authors[]` (`identity_status`), `claims[]` (`origin`), `research_method`, `citation_verification`, `scientific_validity`, `evidence_confidence`, `reproducibility_status`, `integrity_status`, `editorial_status`, `rights_status`, `publication_status`, and `summary`. |
| [`schemas/graph-edge.schema.json`](schemas/graph-edge.schema.json) | Typed scholarly graph `nodes[]` (`kind` across 15 entity kinds, `external_ref`) and `edges[]` (`id`, `subject`, `predicate`, `object`, `source_refs`, `locator`, `assertion_level`, `check_ids`, `review_ids`). |
| [`schemas/research-evidence.schema.json`](schemas/research-evidence.schema.json) | Content-bound `source_checks[]` (`observed_fields_sha256`), `reviews[]` (`target_sha256`), `experiments[]`, and `publication_receipts[]`. |
| [`schemas/research-source.schema.json`](schemas/research-source.schema.json) | Source identity and observation fields (`source_role`, `retrieval_method`, `accessed_on`, `content_sha256`, `rights_decision_ids`, `limitations`). |
| [`schemas/source-rights.schema.json`](schemas/source-rights.schema.json) | Scoped source-rights decisions (`artifact_scope`, `permissions[]` with `field`, `operation`, `decision`, `evidence_refs`, `review_id`). |
| [`schemas/research-event.schema.json`](schemas/research-event.schema.json) | Publication-status notice events (`kind`: `correction`, `withdrawal`, `retraction`, `expression_of_concern`), `work_id`, `revision_ids`, `announced_on`, `source_id`, `locator`, `handling_review_id`. |
| [`schemas/research-inspection.schema.json`](schemas/research-inspection.schema.json) | Bounded upstream repository inspection records (`repository`, `commit`, file counts, blob digests). |
| [`schemas/planning-backlog.schema.json`](schemas/planning-backlog.schema.json) | Structural schema for `planning/project-backlog.json` (`PAPER`, `PAPER-NN`, `PAPER-NN.NN` hierarchy, Project fields, views). |
| [`schemas/planning-coverage.schema.json`](schemas/planning-coverage.schema.json) | Structural schema for `planning/coverage-matrix.json` domain coverage strata and package links. |
| [`schemas/planning-decisions.schema.json`](schemas/planning-decisions.schema.json) | Structural schema for `planning/decision-register.json` decision records. |
| [`schemas/planning-release.schema.json`](schemas/planning-release.schema.json) | Structural schema for `planning/release-manifest.json` phases, required packages, and exit criteria. |
| [`schemas/work-package-01.02.schema.json`](schemas/work-package-01.02.schema.json) | Closed historical pending observation receipt schema for `PAPER-01.02` (`research/scope/ownership-crosswalk.md`). |
| [`schemas/work-package-19.02.schema.json`](schemas/work-package-19.02.schema.json) | Closed historical pending observation receipt schema for `PAPER-19.02` (`research/engineering/planning-validation.md`). |

## Core Domain & Governance Documentation

| Path | What it defines / holds |
| --- | --- |
| [`docs/IDENTITY_AND_CITATIONS.md`](docs/IDENTITY_AND_CITATIONS.md) | Work, exact revision, and manifestation distinctions; identifier schemes; `citation_verification: metadata_checked` limits; author/affiliation provenance; typed scholarly dates. |
| [`docs/KNOWLEDGE_GRAPH.md`](docs/KNOWLEDGE_GRAPH.md) | Entity boundaries, relationship semantics (`cites` vs `supports`/`reproduces`, integrity notices `corrects`/`withdraws`/`retracts`), edge evidence requirements, and cross-repo handoff bounds. |
| [`docs/TAXONOMY.md`](docs/TAXONOMY.md) | Seven orthogonal classification axes (`Research object`, `Publication type`, `Research method`, `Research task`, `Modality`, `Scientific state`, `Access and rights`), domain coverage strata, and denominator rules. |
| [`docs/RESEARCH_METHOD.md`](docs/RESEARCH_METHOD.md) | Eight-step intake sequence, evidence packet, four claim grades (`Primary documentation`, `Vendor claim`, `Independent measurement`, `Estimate`), and validation limits. |
| [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md) | Separation of citation check, author report, artifact availability, protocol sufficiency, attempt receipt, reproduction result, and scientific validity; minimum experimental identity. |
| [`docs/PUBLICATION_RIGHTS.md`](docs/PUBLICATION_RIGHTS.md) | Default material boundary, observed `arXiv` CC0 metadata basis (2026-10-22), independent operation checks (`retrieve`, `display`, `export`, `redistribute`), mixed-source projection rules, and automated gate limits. |
| [`docs/EDITORIAL_GOVERNANCE.md`](docs/EDITORIAL_GOVERNANCE.md) | Functional roles (distinct from native GitHub Assignees), orthogonal review passes, conflict-of-interest disclosure, corrections/complaints, and acceptance/closure criteria. |
| [`docs/charter.md`](docs/charter.md) | Program mission, domain scope, non-goals, and cross-repository boundaries. |
| [`docs/WEBSITE_INTEGRATION.md`](docs/WEBSITE_INTEGRATION.md) | Proposed downstream display and consumer integration boundaries with `pick-your-ai-website`. |
| [`docs/VALIDATION.md`](docs/VALIDATION.md) | Offline validator rules, structural checks, and publication-gate semantics. |
| [`docs/MAINTENANCE.md`](docs/MAINTENANCE.md) | Ongoing maintenance, source rechecking, and schema-evolution workflow. |
| [`docs/PROJECT_SETUP.md`](docs/PROJECT_SETUP.md) | GitHub Project #9 setup, field inventory, and access-readback documentation. |
| [`docs/DELIVERY_PLAN.md`](docs/DELIVERY_PLAN.md) | Rendered delivery plan generated deterministically from `planning/project-backlog.json`. |
| [`docs/DEPENDENCIES.md`](docs/DEPENDENCIES.md) | Rendered work-package dependency summary generated from `planning/project-backlog.json`. |
| [`docs/BACKLOG.md`](docs/BACKLOG.md) | Rendered full `PAPER-*` backlog generated from `planning/project-backlog.json`. |

## Planning, Proposals, Sources, Evidence & Templates

| Path | What it defines / holds |
| --- | --- |
| [`planning/project-backlog.json`](planning/project-backlog.json) | Canonical planning hierarchy (`PAPER`, `PAPER-01`–`PAPER-20`, 144 work packages), controlled Project #9 fields, views, and dependency edges. |
| [`planning/coverage-matrix.json`](planning/coverage-matrix.json) | Planned domain coverage strata and mapped work packages (no global literature census). |
| [`planning/decision-register.json`](planning/decision-register.json) | Planning and scope decisions and open governance questions. |
| [`planning/release-manifest.json`](planning/release-manifest.json) | Release phases (`Foundation`, `Metadata Pilot`, `Evidence Pilot`, `Website Handoff`, `Maintained Index`), required packages, and non-claimed capabilities. |
| [`planning/issue-map.json`](planning/issue-map.json) | Mapping between stable `PAPER-*` planning IDs and GitHub issue numbers. |
| [`planning/project-spec.json`](planning/project-spec.json) | Generated deterministic Project #9 specification checked by `scripts/build_project_spec.py --check`. |
| [`planning/ruleset-spec.json`](planning/ruleset-spec.json) | Proposed repository branch/ruleset baseline specification. |
| [`planning/github-receipt.json`](planning/github-receipt.json) | Execution receipt recording actual GitHub setup readback. |
| [`planning/repository-readback.json`](planning/repository-readback.json) | Dated repository configuration and access readback snapshot. |
| [`planning/project-ui-readback.json`](planning/project-ui-readback.json) | Dated Project #9 view and UI configuration readback. |
| [`catalog/proposals/README.md`](catalog/proposals/README.md) | Staging rules for the four withheld arXiv metadata proposals (`arxiv-1803.09010.json`, `arxiv-2104.08663.json`, `arxiv-2402.04249.json`, `arxiv-2405.09673.json`). |
| [`sources/README.md`](sources/README.md) | Rules for [`sources/register.json`](sources/register.json) (inspected landing pages), [`sources/rights.json`](sources/rights.json) (pending per-field/operation decisions), and [`sources/RIGHTS_NOTES.md`](sources/RIGHTS_NOTES.md). |
| [`evidence/README.md`](evidence/README.md) | Canonicalization and scope of `observed_fields_sha256` and `target_sha256` in [`evidence/research-evidence.json`](evidence/research-evidence.json), empty [`evidence/research-events.json`](evidence/research-events.json), [`evidence/upstream-inspection.json`](evidence/upstream-inspection.json), and optional pending `PAPER-*` receipts. |
| [`research/README.md`](research/README.md) | Rules for [`research/graph.json`](research/graph.json), [`research/EXISTING_REFERENCES.md`](research/EXISTING_REFERENCES.md), [`research/engineering/source-security.md`](research/engineering/source-security.md), and [`research/engineering/repository-foundation.md`](research/engineering/repository-foundation.md). |
| [`examples/README.md`](examples/README.md) | Synthetic-fixture boundary keeping test fixtures separate from `catalog/proposals/`. |
| [`templates/README.md`](templates/README.md) | Contributor templates (`research-note.md`, `claim.md`, `identity-resolution.md`, `source-rights.md`, `reproducibility-assessment.md`, `correction-event.md`, `review-checklist.md`, `handoff.md`). |

## Validators, Generators, Workflows & GitHub Templates

| Path | What it defines / holds |
| --- | --- |
| [`scripts/validate_research.py`](scripts/validate_research.py) | Offline structural, schema, content-digest, rights-gate, graph-integrity, and `--publication` validator. |
| [`scripts/validate_plan.py`](scripts/validate_plan.py) | Offline planning hierarchy, dependency-graph, and manifest validator. |
| [`scripts/render_docs.py`](scripts/render_docs.py) | Deterministic documentation generator and `--check` gate for `docs/DELIVERY_PLAN.md`, `docs/DEPENDENCIES.md`, and `docs/BACKLOG.md`. |
| [`scripts/build_project_spec.py`](scripts/build_project_spec.py) | Deterministic generator and `--check` gate for `planning/project-spec.json`. |
| [`scripts/bootstrap_github.py`](scripts/bootstrap_github.py) | Read-only plan (and explicit `--apply` tooling) for GitHub setup and receipts. |
| [`scripts/verify_github.py`](scripts/verify_github.py) | Readback verification helpers for GitHub repository/Project state. |
| [`scripts/reconcile_native_relations.py`](scripts/reconcile_native_relations.py) | Native parent/blocker reconciliation script used by `.github/workflows/reconcile-native-relations.yml`. |
| [`scripts/github_support.py`](scripts/github_support.py) | Shared GitHub CLI/API helpers for planning and verification scripts. |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Required `validate` CI job running `validate_plan.py`, `validate_research.py`, `render_docs.py --check`, `build_project_spec.py --check`, and `unittest`. |
| [`.github/workflows/reconcile-native-relations.yml`](.github/workflows/reconcile-native-relations.yml) | Native parent/blocker issue reconciliation workflow calling `scripts/reconcile_native_relations.py`. |
| [`.github/workflows/brand-check.yml`](.github/workflows/brand-check.yml) | Repository brand-kit verification workflow. |
| [`.github/workflows/pullfrog.yml`](.github/workflows/pullfrog.yml) | Manually dispatched Pullfrog agent workflow (`workflow_dispatch`). |
| [`.github/ISSUE_TEMPLATE/research-finding.yml`](.github/ISSUE_TEMPLATE/research-finding.yml) | Issue form for recording a source-linked literature candidate or finding. |
| [`.github/ISSUE_TEMPLATE/correction.yml`](.github/ISSUE_TEMPLATE/correction.yml) | Issue form for reporting citation, identity, rights, or status corrections. |
| [`.github/ISSUE_TEMPLATE/work-package.yml`](.github/ISSUE_TEMPLATE/work-package.yml) | Issue form for proposing a scoped work package. |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | PR review checklist enforcing validation commands, primary evidence, and independent approval. |

## External Single Source of Truth

- [Knowledge-Base dictionary (pinned commit `74c1f2b`)](https://github.com/Pick-Your-AI/Knowledge-Base/tree/74c1f2ba70c69e483e4c109fb196c3db67f55d1d/dictionary): canonical `upper.*` classes (`upper.json`) and shared `term.*` definitions (`terms.json`).
- [Pick-Your-AI/pick-your-ai-research](https://github.com/Pick-Your-AI/pick-your-ai-research): upstream technical schemas, evaluation methodology, compatibility rules, and frozen builder contract `v1`.
- [Pick-Your-AI/pick-your-ai-datasets](https://github.com/Pick-Your-AI/pick-your-ai-datasets): upstream dataset and benchmark entity definitions; `term.dataset.dataset` and `term.benchmark.suite` live in the Datasets draft hand-back ([`Knowledge-Base@74c1f2b:vocab/pick-your-ai-datasets.yaml`](https://github.com/Pick-Your-AI/Knowledge-Base/blob/74c1f2ba70c69e483e4c109fb196c3db67f55d1d/vocab/pick-your-ai-datasets.yaml)), not in `dictionary/terms.json@74c1f2b`.
