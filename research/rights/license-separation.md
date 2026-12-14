# Proposed license-classification boundary

This fictional table illustrates PAPER-13.02. Its labels are invented classifications, not actual license findings, legal advice, permission, or an authorization to ingest or publish source material. No source material was fetched or copied. The source-use register in PAPER-13.01 is a proposed prerequisite; actual source-specific decisions, authority, evidence and independent acceptance remain outstanding.

Each row describes a distinct object and field. Record the exact object, version, terms and observation date, intended operation, audience, destination, evidence, reviewer and review date for any future real assessment. A repository license applies only to the material within its actual scope; it does not automatically cover third-party material. A paper, its metadata, code, data and embedded figures do not inherit one another's terms. Unknown, conflicting or incompatible terms stay unresolved and withheld pending an authorized assessment. Attribution, redistribution and modification must be assessed separately for each object and operation; no blanket permission follows from this table.

| Fictional object / field | Proposed classification | Attribution | Redistribution | Modification | Boundary / unresolved question |
| --- | --- | --- | --- | --- | --- |
| Paper A / bibliographic title | Metadata; terms unknown | Unknown | Unknown | Unknown | Metadata access does not establish reuse terms or clear article content. |
| Paper A / article text | Fictionally open article | Not established | Not established | Not established | An open label alone does not establish the terms or clear linked code and data. |
| Paper A / third-party figure | Third-party article content; terms unknown | Unknown | Unknown | Unknown | Assess the figure independently of the article and repository. |
| Repository A / project code | Fictionally permissive code in one example; proprietary code in another | Not established | Not established | Not established | Each example requires its own decision; code terms do not clear article figures, third-party code or datasets. |
| Dataset A / records | Fictionally restricted dataset | Unknown | Unknown | Unknown | Restricted status does not specify a permission; assess exact records and intended operation. |
| Repository A / bundled third-party code | Third-party code; terms unknown | Unknown | Unknown | Unknown | Repository-level terms cannot be presumed to cover this component. |

## Validation boundary

The synthetic tests in `tests/test_license_separation.py` exercise exact object, field and operation matching. One invented example separately permits article text while denying restricted dataset records and proprietary project code for display; another exercises permissive code. Neither decision clears the other object. They model an invented reviewed decision solely to show that a match for one combination does not clear another. Missing, conflicting and unreviewed decisions are withheld in the model. The tests do not inspect real licenses, determine compatibility, authenticate evidence, or implement an operational admission gate. Actual mixed-license review and the work-package acceptance receipt remain pending.
