# Evidence manifests

`research-evidence.json` contains four bibliographic checks performed during setup. Reviews, experiments and publication receipts are empty. `research-events.json` is empty because correction/retraction status has not been assessed; it does not assert that no notices exist. `upstream-inspection.json` records exact upstream snapshots, blob hashes, selected-file scope and count qualifications.

Manifests refer to permitted public evidence. Do not store private correspondence, credentials, full article text, copyrighted figures, datasets or model binaries. Automation checks consistency and explicit evidence links; reviewers must inspect source meaning and the scope of any permission.

## Content-bound checks and reviews

Each matched source check records `observed_fields_sha256`, the SHA256 of canonical JSON mapping its observation pointers to the actual stored values. This prevents a changed title, author list, identifier or integrity status from retaining an unchanged check. Canonical JSON uses sorted object keys, compact separators and UTF-8 with non-ASCII characters preserved. The digest binds the recorded observation; it does not authenticate an external source or prove the checker was correct.

A check supports a `metadata_checked` graph edge only when it observed that exact edge. It must be matched, cite one of the edge's sources and belong to the asserted revision. Shared sources or revisions are not enough. A `has_revision` or `has_manifestation` edge needs the subject record's own revision check, with `/revision` or `/manifestation` among its observations, and must point to that record's actual object. Every other predicate needs the exact `{subject, predicate, object}` in the check's optional `observed_relations`, and the subject must be the checked revision or its work. A check cannot record a relation for another revision, and it can never directly observe `supports`, `contradicts`, `reproduces`, `corrects`, `withdraws`, `retracts` or identity predicates; those need their own review or notice evidence. Until an observation is recorded, keep the relationship `source_asserted`. No current check records an observed relation.

Each accepted review records `target_sha256`, computed by `review_scope_sha256(kind, target_id, documents)`. A record review binds the full record and related source observations, rights decisions, citation/integrity checks, experiments, integrity events and owned graph nodes/edges. A rights review binds its decision, terms-source observations and every affected record snapshot. An integrity review binds its event, authoritative source, scoped checks and affected record snapshot. A reviewed scientific edge binds that exact edge, endpoints and their evidence and record snapshots. Claim content is included in its record snapshot. Review objects are excluded to avoid digest cycles; their IDs remain in target content. Changing a substantive value, term observation, right, status or projection requires a newly scoped independent review. A published record additionally needs an exact-byte publication receipt.

These are consistency controls, not cryptographic signatures or proof of a human review. Actual reviewer identity, independence, source meaning and execution evidence require the contribution and governance process. No actual approvals or experiments are present in this scaffold.

## Pending work-package observation receipts

Three optional paths have narrowly scoped contracts:

| Receipt | Schema | Bound deliverable |
| --- | --- | --- |
| `work-packages/PAPER-01.02.json` | `schemas/work-package-01.02.schema.json` | `research/scope/ownership-crosswalk.md` |
| `work-packages/PAPER-19.02.json` | `schemas/work-package-19.02.schema.json` | `research/engineering/planning-validation.md` |
| `work-packages/PAPER-19.03.json` | `schemas/work-package-19.03.schema.json` | `research/engineering/source-security.md` |

These contracts describe the historical and pending observation formats proposed in PRs #173,
#172, and #268 (advancing issue #153). They are not a general receipt format or an exemption for the directory.
Every other JSON path still needs its own registered contract. These receipts are
optional; when present, the normal `validate_research.py` entry point validates
them, including with `--root`. Unknown fields and missing structure fail closed.
Named fixture maps and check-result variants are bounded to these formats; changing
their shape or adding a work package requires a reviewed contract change.

Package, issue and deliverable identity are fixed per contract. Review state stays
pending and reviewer/acceptance fields remain null. SHA256 binds the exact local
Markdown bytes; PAPER-01.02 also binds its synthetic input using sorted-key compact
UTF-8 JSON, without a terminal newline. Dates must be valid calendar dates;
timestamps use whole seconds with `T` and an explicit `Z` or numeric offset.

Recorded commands, results, counts, signature observations and assignee observations
are historical assertions. Structural validation does not rerun those commands,
authenticate a commit signature, verify an assignee or validate the observations'
substantive truth. A historical failure must not be rewritten as a current success.
These receipts do not enter the scholarly checks, reviews, experiments or publication
receipt registries, cannot satisfy publication gates, and do not establish independent
acceptance. Future acceptance receipts need a separately reviewed contract and actual
review evidence. Synthetic regression fixtures live only under `tests/fixtures/`.
