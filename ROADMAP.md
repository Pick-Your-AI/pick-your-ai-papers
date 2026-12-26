# Vocabulary roadmap

This roadmap records proposed local vocabulary work. It does not establish a new owner or declare any milestone accepted.

| Milestone | Status | Evidence / exit condition |
|---|---|---|
| Publish repository-local index, glossary and roadmap | in_progress | This branch adds `INDEX.md`, `GLOSSARY.md` and `ROADMAP.md`; independent review and merge remain pending. |
| Review terminology against schemas and scholarly policies | in_progress | Confirm definitions and citations against the current files listed in `INDEX.md`; resolve ambiguous mappings with the repository maintainers. |
| Prepare a draft Knowledge-Base hand-back | in_progress | Populate `vocab/pick-your-ai-papers.yaml` with verified paths and candidate terms; keep `handback: draft` until the appropriate maintainers decide readiness. |
| Decide whether any terms should be frozen | planned | Requires explicit lead/review-leads decision after mapping review and gate readiness. No freeze is requested here. |
| Align root agent guidance and agent-readable entry point with shared guidance | in_progress | Verify the workflow's actual external-text inputs and fixtures before claiming runtime inoculation or Knowledge-Base SSOT adoption. |

## Scholarly directory delivery

The [release manifest](planning/release-manifest.json) lists the required packages and evidence for each phase. The [delivery plan](docs/DELIVERY_PLAN.md) describes their sequence.

- **Foundation** — Exact source revision passes offline validation and meaningful negative tests.
- **Metadata Pilot** — A bounded real candidate cohort has a dated denominator and exclusion log.
- **Evidence Pilot** — Claim summaries preserve study context and contradictory evidence.
- **Website Handoff** — Exact admitted snapshot and consumer revision pass actual receiving tests.
- **Maintained Index** — Actual stewardship, refresh, correction and recovery receipts exist.
