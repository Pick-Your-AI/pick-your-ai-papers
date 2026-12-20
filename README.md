<!-- showcase:banner:start -->
<p align="center">
  <img src="docs/images/banner.png" alt="pick-your-ai-papers by Pick Your AI" width="100%">
</p>
<!-- showcase:banner:end -->

<!-- showcase:nav:start -->
**Pick Your AI** · [All repositories](https://github.com/Pick-Your-AI) · [Docs](docs/) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)
<!-- showcase:nav:end -->

<div align="center">

# Pick Your AI — AI Papers & Research Index

<!-- showcase:badges:start -->
![Language Python](https://img.shields.io/badge/language-Python-115E59)
![Type Workspace](https://img.shields.io/badge/type-Workspace-0F766E)
![License MIT](https://img.shields.io/badge/license-MIT-115E59)
[![CI](https://github.com/Pick-Your-AI/pick-your-ai-papers/actions/workflows/ci.yml/badge.svg)](https://github.com/Pick-Your-AI/pick-your-ai-papers/actions/workflows/ci.yml)
<!-- showcase:badges:end -->

<!-- showcase:tagline:start -->
**Track source-linked AI literature, methods, authors, labs, scholarly evidence and reproducibility for Pick Your AI.**
<!-- showcase:tagline:end -->

</div>

---

## About

A source-linked scholarly directory workspace connecting AI literature, authors, laboratories, methods, experimental claims, research artifacts, and corrections to the wider Pick Your AI ecosystem.

> [!NOTE]
> **Status: planning foundation merged on `main`; scholarly admission and production release remain open.** Four arXiv CC0 bibliographic seed proposals remain **withheld** from production catalog release (`eligible_records: 0`, `published_records: 0`). This repository does not operate a research search engine or claim an admitted scholarly catalog or independent reproductions.

- **GitHub Project:** [Pick Your AI — Research — AI Papers & Index (#9)](https://github.com/orgs/Pick-Your-AI/projects/9) — 165 planned issues (1 program, 20 epics, 144 work packages; 164 internal native parents, 270 blockers, 17 controlled fields, 2,805 verified values in dated readbacks).
- **Program hierarchy:** [Program #1](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/1) has native parent [research #509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509).
- **Merged foundation & recent work:** The planning foundation merged via [PR #166](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/166) on 2026-10-23. Subsequent PRs landed work-package receipt validation (`PAPER-01.01`, `PAPER-19.01`, `PAPER-19.02`), offline source-security adversarial tests (`PAPER-19.03`), offline CI/workflow controls (`PAPER-19.05`), and full six-check `brand-check` compliance. See [setup](docs/PROJECT_SETUP.md), [validation](docs/VALIDATION.md), and the [execution receipts](planning/github-receipt.json) for dated evidence and remaining foundation acceptance work.

## Install

Clone the repository locally. Validation uses Python 3.12 and the standard library only:

```bash
git clone https://github.com/Pick-Your-AI/pick-your-ai-papers.git
cd pick-your-ai-papers
```

## Quick Start

Use Python 3.12 (standard library only; no package installation required):

```bash
python3 scripts/validate_plan.py
python3 scripts/validate_research.py
python3 scripts/render_docs.py --check
python3 scripts/build_project_spec.py --check
python3 -m unittest discover -s tests -v
```

These validators inspect submitted files offline; they do not remotely verify citations, access permissions, experimental results, or GitHub settings. The explicit publication gate must continue rejecting withheld proposals:

```bash
python3 scripts/validate_research.py --publication
```

Do not weaken a gate or promote a record solely to obtain a passing command. No pilot is approved for public data delivery by this repository.

## Usage

### Repository Map

| Location | Contents and limits |
| --- | --- |
| `planning/` | Stable program, epic, work-package, task and subtask identifiers; coverage matrix, decision register, release gates, and dated GitHub readback receipts |
| `docs/` | Scholarly identity, taxonomy, knowledge-graph semantics, evidence, editorial governance, publication rights, integration, validation, and maintenance policies |
| `schemas/` | Independent scholarly intake and work-package review schemas (leaves upstream research's frozen builder `contracts/v1` unchanged) |
| `catalog/proposals/` | Research proposals; publication eligibility is explicit and currently withheld |
| `sources/` | Source observations and material/use rights decisions, with dates and limitations |
| `research/` | Original scope notes ([audiences](research/scope/audiences.md)), engineering readbacks ([foundation](research/engineering/repository-foundation.md), [planning validation](research/engineering/planning-validation.md), [source security](research/engineering/source-security.md), [CI dependencies](research/engineering/ci-dependencies.md)), and chronology policy |
| `evidence/` | Sanitized work-package receipts and metadata manifests; external artifacts remain at their authorized source |
| `templates/` | Research, identity, rights, reproduction, correction, and handoff record templates |
| `examples/`, `tests/` | Clearly marked synthetic examples, adversarial security tests, and regression fixtures; never real scientific evidence |
| `scripts/` | Offline validation, deterministic documentation/project-spec generators, fictional timeline checks, and read-only-by-default setup tooling |

### Start Here

1. Read the [charter](docs/charter.md), [research method](docs/RESEARCH_METHOD.md), and [publication-rights policy](docs/PUBLICATION_RIGHTS.md).
2. Find an independently reviewable outcome in the [delivery plan](docs/DELIVERY_PLAN.md) and [rendered backlog](docs/BACKLOG.md); canonical scope lives in [planning/project-backlog.json](planning/project-backlog.json).
3. Check the [coverage matrix](planning/coverage-matrix.json), [decision register](planning/decision-register.json), and [dependencies](docs/DEPENDENCIES.md). Coverage is measured against declared samples and strata, never an invented universe of all AI papers.
4. Prepare notes with [templates/research-note.md](templates/research-note.md), keeping incomplete facts and unresolved identities explicit.
5. Run the local validation commands above and follow [CONTRIBUTING.md](CONTRIBUTING.md). Passing checks is structural evidence; scientific review, permissions, and receiving acceptance remain separate.

## Notes

### What This Repository Owns

This repository plans and researches scholarly identities and relationships: works and preprints; exact revisions and publication manifestations; authors and dated affiliations; research organizations; methods and architectures; claim-level evidence; references to datasets, benchmarks, models, and code; independent reproduction assessments; correction and retraction histories; and open research questions.

Original summaries and permitted metadata and links are the default. A paper's presence means it has an explicitly recorded research status, not that its conclusions are correct. A checked citation, peer-review event, available code repository, and reproduced experiment are distinct observations. The four bibliographic seed proposals use arXiv's observed CC0 metadata basis and original project summaries ([publication rights](docs/PUBLICATION_RIGHTS.md)); **withheld** means withheld from production catalog release, not private.

| Companion repository | Boundary preserved here |
| --- | --- |
| [pick-your-ai-research](https://github.com/Pick-Your-AI/pick-your-ai-research) | Canonical technical research, accepted source/evidence policy, evaluation methodology, and frozen builder contracts remain upstream. |
| [pick-your-ai-datasets](https://github.com/Pick-Your-AI/pick-your-ai-datasets) | Dataset and benchmark directory entities and their rights/version lifecycle remain separate; verify explicit handoff contracts before exchange. |
| [pick-your-ai-applications](https://github.com/Pick-Your-AI/pick-your-ai-applications) | Application and service product facts remain outside scholarly work identity; verify explicit handoff contracts before exchange. |
| [pick-your-ai-catalog-pipeline](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline) | Shared acquisition, admission, and publishing machinery remains separate; no live integration is implied. |
| [pick-your-ai-website](https://github.com/Pick-Your-AI/pick-your-ai-website) | Public interface, search experience, accessibility, SEO, and receiving integration remain in the website repository. |
| [pick-your-ai-leaderboard](https://github.com/Pick-Your-AI/pick-your-ai-leaderboard) | Contributor recognition remains independent of scientific merit, citation counts, and evidence acceptance. |

### Delivery and Research Status

The plan follows **Program -> Epic -> Work Package -> Task -> Subtask**. Independently reviewable program, epic, and work-package outcomes become native GitHub issues and sub-issues; small tasks and subtasks are nested checklists. Stable IDs such as `PAPER-01.01.T1.S1` do not encode GitHub issue numbers, and native Assignees determine actual ownership.

The initial enumeration ended during item `02.05`; the remainder of the backlog is an explicit proposed decomposition recorded in the decision register rather than a recovered continuation of missing instructions. Publication, scientific validity, reproducibility, citation verification, rights, editorial acceptance, and delivery status remain independent.

### Governance

The [organization contribution rules](https://github.com/Pick-Your-AI/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/Pick-Your-AI/.github/blob/main/CODE_OF_CONDUCT.md) apply. Repository access is team-based, and changes to `main` require the organization's independent review process. The prepared [bootstrap script](scripts/bootstrap_github.py) defaults to a read-only plan, and [planning/github-receipt.json](planning/github-receipt.json) records observed readbacks rather than intended configuration alone. Report security-sensitive issues via [SECURITY.md](SECURITY.md).

### Contributor routing

For a blocked decision, use [the repository routing procedure](CONTRIBUTING.md#routing-decisions).
Start with the existing issue and its accepted owner; preserve its scope and evidence requirements.

## License

Original code and documentation are licensed under the [MIT License](LICENSE). That license does not relicense cited articles, third-party metadata, figures, code, or datasets; see [docs/PUBLICATION_RIGHTS.md](docs/PUBLICATION_RIGHTS.md).
