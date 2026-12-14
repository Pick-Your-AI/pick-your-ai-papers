# Vocabulary and source index

This index points to the files that define or constrain terminology in Pick Your AI Papers. Paths are repository-relative. Schemas and policies are authoritative within their scoped layer; Knowledge-Base vocabulary entries remain proposals until accepted there.

| Path | Vocabulary or evidence defined |
|---|---|
| `schemas/scholarly-record.schema.json` | Proposed scholarly work/revision/manifestation record fields and constraints. |
| `schemas/research-source.schema.json` | Typed source identity and observation fields. |
| `schemas/research-evidence.schema.json` | Citation checks, experiments, scoped reviews and publication receipts. |
| `schemas/graph-edge.schema.json` | Typed scholarly graph relationships; edge types carry distinct meanings. |
| `schemas/source-rights.schema.json` | Material/use-specific rights decision vocabulary. |
| `schemas/research-event.schema.json` | Dated research and editorial event types. |
| `schemas/research-inspection.schema.json` | Bounded inspection of the upstream Research and Website repositories, including pinned commits, counts and reported limitations. |
| `schemas/planning-backlog.schema.json`, `schemas/planning-decisions.schema.json`, `schemas/planning-coverage.schema.json`, `schemas/planning-release.schema.json` | Planning identifiers, decisions, declared coverage and release state. |
| `schemas/work-package-*.schema.json` | Closed historical pending observation receipt schemas for `PAPER-01.02` and `PAPER-19.02`; see `evidence/README.md` and synthetic examples in `tests/fixtures/work-packages/`. |
| `docs/IDENTITY_AND_CITATIONS.md` | Identity levels, scholarly identifiers and citation evidence. |
| `research/graph.json`, `evidence/research-evidence.json`, `evidence/research-events.json`, `evidence/upstream-inspection.json` | Instances of graph edges, evidence checks, review events and upstream inspection observations. |
| `planning/release-manifest.json`, `docs/DELIVERY_PLAN.md` | Canonical phase gates and their generated description. |
| `docs/RESEARCH_METHOD.md` | Intake stages, source checking, evidence grades and claim interpretation. |
| `docs/PUBLICATION_RIGHTS.md`, `sources/rights.json` | Source/material/field/use rights boundaries and current scoped observations. |
| `docs/KNOWLEDGE_GRAPH.md` | Relationship semantics and provenance expectations. |
| `docs/TAXONOMY.md` | Scholarly object and domain taxonomy. |
| `docs/EDITORIAL_GOVERNANCE.md` | Editorial statuses and review responsibilities. |
| `docs/REPRODUCIBILITY.md` | Reproduction state and its distinction from artifact availability. |
| `planning/project-backlog.json`, `planning/decision-register.json`, `planning/coverage-matrix.json` | Canonical planning identifiers, recorded decisions and coverage strata. |
| `catalog/proposals/*.json` | Proposed records; each proposal's declared status and schema are authoritative for that record. |
| `sources/register.json`, `sources/rights.json` | Source registry and rights observations. |
| `templates/` | Contribution templates; templates do not establish facts or permissions. |
| `SECURITY.md` | Untrusted-input and security boundaries. |
| `AGENTS.md`, `CONTRIBUTING.md` | Agent and contributor workflow constraints. |

See [GLOSSARY.md](GLOSSARY.md) for normalized meanings and [ROADMAP.md](ROADMAP.md) for planned vocabulary work. This index documents current repository sources; it does not claim Knowledge-Base acceptance or freeze.
