# Source-use register — draft template

This is a fictional training template for PAPER-13.01, not a source assessment or permission grant. No publisher records were consulted. The ownership crosswalk in PAPER-01.02 is a proposed prerequisite, not an acceptance of rights. Actual source use requires a separately authorized, evidence-backed decision and review.

## One row per source, material, field and operation

Copy a row for each combination; do not carry a decision across fields, sources, versions or operations. Record the exact source and version, material (metadata, abstract, figure, manuscript, code, data or original summary), field, intended operation, audience and destination. Operations include display, cache, index and export independently. Record the terms or permission evidence location, version/effective date and actual review date; preserve conflicting evidence and unresolved questions. Link the decision, conditions and actual reviewer/revision when they exist. Leave missing information unknown. Public access or an API response does not establish reuse permission.

| Source/version | Material/field | Intended operation | Audience/destination | Evidence/version/review date | Conflict or question | Decision/conditions | Reviewer/revision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fictional source A/v1 | metadata/title | display | fictional public catalog | none | terms not reviewed | unknown; withhold | pending |
| Fictional source A/v1 | abstract/text | export | fictional public catalog | none | permission not established | unknown; withhold | pending |
| Fictional source A/v1 | original project summary | display | fictional public catalog | none | source-use context not reviewed | unknown; withhold | pending |

## Admission controls

Unknown, conflicting, incomplete or stale evidence leaves the affected combination withheld pending review. A decision on metadata display does not authorize metadata caching, indexing or export, an abstract, a figure, another source, or the whole article. Original summaries are distinct from copied source text and still need source-use context and editorial review. Record changed terms and their discovery date, identify affected projections and reassess the exact combinations; do not silently overwrite conflicting history. These controls express the intended boundary and cannot authenticate a permission or make a legal determination.

The synthetic tests in `tests/test_source_use_controls.py` exercise the boundary using invented decisions only. They do not validate real evidence or authorize publication. Actual acceptance, source rights authority and the work-package receipt remain pending.
