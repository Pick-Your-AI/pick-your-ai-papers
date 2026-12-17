# PAPER-19.02 planning validation

## Scope and source

This note records offline validation of the repository planning baseline at signed `12a9948799ed73e6efe468418e9d339dc5a1ff14`. The run used Python 3.12.3 from a clean checkout on 2026-12-02 UTC. The dated [work-package receipt](../../evidence/work-packages/PAPER-19.02.json) records the exact commands, observed diagnostics, artifact hashes, and review disposition. [Signed source commit](https://github.com/Pick-Your-AI/pick-your-ai-papers/commit/12a9948799ed73e6efe468418e9d339dc5a1ff14)

The canonical package belongs to `PAPER-19` and is required for Foundation. On 2026-12-02 UTC, #152 (under #150) had CompleteDotTech as sole assignee from event `38022211904`; live ownership is read separately from the issue. Canonical planning and native issue ownership are separate records. [Issue #152](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/152) · [Native parent #150](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/150) · [Assignment event](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-papers/issues/events/38022211904)

## What the checks establish

| Area | Observed result and boundary |
| --- | --- |
| Hierarchy and prerequisites | The plan validator checked shape, unique stable IDs, parentage, checklist structure, stored counts, and an acyclic prerequisite graph. It reported one program, 20 epics, 144 packages, 165 planned issue records, 164 planned parent edges, 432 tasks, 864 subtasks, and 270 prerequisite edges. |
| Coverage | The 102 entries across seven dimensions mapped all 144 packages. `PAPER-COV-019` maps this package. Workstream denominators describe planning scope. The global literature denominator is unknown. |
| Decisions and releases | The 17 decision records and the release manifest passed reference checks. `PAPER-DEC-017` affects this package. The manifest lists it in Foundation and leaves the accepted release, reviewer, and acceptance reference unset. |
| Generated views | Both `docs/DELIVERY_PLAN.md` and `docs/BACKLOG.md` matched the renderer on signed inputs. For changed canonical input in scratch, two regenerations produced identical bytes. |
| Issue links | The renderer requires a verified recorded readback and a matching public issue URL. The signed receipt contains #152 but leaves `live_readback.verified` false, so the generated backlog displays the plain stable ID. Signed tests exercise unverified receipts, foreign destinations, and an exact issue URL using local fixtures. |

[Plan validator](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/validate_plan.py) · [Planning inputs](https://github.com/Pick-Your-AI/pick-your-ai-papers/tree/12a9948799ed73e6efe468418e9d339dc5a1ff14/planning) · [Renderer](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/render_docs.py) · [Signed render tests](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/tests/test_plan.py#L158-L190)

## Offline execution

Run from the repository root with Python 3.12. In the December 2 run on the signed baseline, the five CI commands exited 0 and the unit run passed 139 tests. The publication guard exited 1 as expected, reporting 80 unmet checks across four withheld proposals and zero eligible or published records. [Signed CI workflow](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/.github/workflows/ci.yml#L25-L39)

```bash
python3 scripts/validate_plan.py
python3 scripts/validate_research.py
python3 scripts/render_docs.py --check
python3 scripts/build_project_spec.py --check
python3 -m unittest discover -s tests -v
python3 scripts/validate_research.py --publication
```

### Original candidate on 2026-12-02

These results describe the original two-file candidate at signed `5e2d1214471c7f65bfb865279ba0636a1a98bad2`.

| Check | Observed result |
| --- | --- |
| Plan, generated docs, and Project specification | Exit 0 for all three commands. |
| Research validation | Exit 1 with `evidence/work-packages/PAPER-19.02.json: unregistered JSON artifact; define its validation contract`. |
| Unit discovery | Exit 1. It ran 139 tests and reported 21 failures. Each failure trace includes the same JSON registration diagnostic. |
| Publication guard | Exit 1 with 81 findings, including the registration error in addition to the 80 baseline findings. |

The December 2 validator rejected JSON paths that had no registered schema. In a fresh scratch copy, the Markdown alone passed research validation. Adding an empty JSON object at the receipt path reproduced exactly the registration error. [Historical registry](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/validate_research.py#L21-L28) · [Historical inventory check](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/validate_research.py#L395-L401)

### Signed refresh on 2026-12-12

PR #181 registered the `PAPER-19.02.json` receipt and its schema on December 8. At signed PR #172 head `86a45d65dad2a69e50c702290467c90ea4f9f986`, all five CI commands passed and hosted `validate` passed 164 tests. Offline publication mode exited 1 with 80 findings across four withheld proposals and zero eligible or published records. [Merged PR #181](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/181) · [Registered receipt paths](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea/scripts/validate_research.py#L29-L32) · [Receipt inventory check](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea/scripts/validate_research.py#L406-L415) · [Hosted validate](https://github.com/Pick-Your-AI/pick-your-ai-papers/actions/runs/48926523961/job/150478252726)

### Exercise negative cases

Each case starts from a separate copy of the December 2 signed baseline. To reproduce, create the directories from that revision and apply just the change in the corresponding row. Run the signed scripts from the source checkout with `--root "$SCRATCH/<case>"`.

```bash
BASE=12a9948799ed73e6efe468418e9d339dc5a1ff14
SCRATCH=$(mktemp -d)
for case in missing-package invalid-options stale-count stale-mapping stale-docs; do
  mkdir "$SCRATCH/$case"
  git archive "$BASE" | tar -x -C "$SCRATCH/$case"
done
```

| Case | Single fixture change | Observed result |
| --- | --- | --- |
| `missing-package` | Remove `PAPER-01.01` from the `PAPER-01` work packages in `planning/project-backlog.json`. Retain stored counts and references. | `validate_plan.py` exited 1. It reported the missing required package, stale counts, and dangling coverage, prerequisite, and decision references. |
| `invalid-options` | Append `Synthetic invalid status` to `options.status` in `planning/project-backlog.json`. | `validate_plan.py` exited 1 with `Required Project options differ for status`. |
| `stale-count` | Add one to `counts.work_packages` in `planning/project-backlog.json`. | `validate_plan.py` exited 1 with `Derived backlog counts do not match records`. |
| `stale-mapping` | Replace `PAPER-19.02` with `PAPER-99.99` in the `PAPER-COV-019` mapping in `planning/coverage-matrix.json`. | `validate_plan.py` exited 1. It reported the unknown package and failed completeness. |
| `stale-docs` | Append ` [synthetic fixture]` to the `PAPER-19` epic title in `planning/project-backlog.json`. Retain the original generated documents. | `validate_plan.py` exited 0. `render_docs.py --check` exited 1 and identified both files. After two fixture-local regenerations, the byte hashes matched each other and `--check` exited 0. |

The plan validator catches planning inconsistencies. The renderer's `--check` catches stale documents after a structurally valid change. The receipt links each mutation to its exact command, exit code, and diagnostics. [Signed validator](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/validate_plan.py) · [Signed drift check](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/scripts/render_docs.py#L149-L181)

## Acceptance

The registered historical schema fixes `receipt_status` to the December 2 candidate's state. Scientific claims, literature completeness, source rights, and release authorization require their own evidence. The Project specification check covers the local specification. Repository configuration and issue state are separately observed at the source. [Historical receipt schema](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea/schemas/work-package-19.02.schema.json#L4-L13) · [Research method](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/docs/RESEARCH_METHOD.md) · [Publication rights](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/docs/PUBLICATION_RIGHTS.md)

Substantive acceptance of #152 is pending. Pullfrog flagged the stale wording on the December 12 head. An independent reviewer must record the corrected revision, reviewed scope, criteria, limitations, and disposition. The latest push also requires eligible different-account GitHub approval and a hosted `validate` pass on that revision. PR #170 is the separate partial `tests/test_plan.py` contribution. [Pullfrog review](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/172#pullrequestreview-6310522142) · [Review checklist](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/12a9948799ed73e6efe468418e9d339dc5a1ff14/templates/review-checklist.md) · [Main review ruleset](https://github.com/Pick-Your-AI/pick-your-ai-papers/rules/25725691)
