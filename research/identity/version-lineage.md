# Draft preprint, publication and revision lineage

This proposal stacks on [#211](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/211) at `d2a13b184bf485e46e243f1ec27de78dae974ce3`, itself based on [#201](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/201). Both prerequisites and this proposal await acceptance. Reconcile them if their reviewed boundaries change. Identifier normalization supplies comparison candidates, not evidence of identity or a relation.

## Relation and evidence boundary

A work, its revisions, and their manifestations remain distinct. A directed `supersedes` assertion runs from a newer revision to the older revision it replaces; it never deletes or transfers the older revision's claims. `is-version-of` links a revision to its work. `is-extended-by` links a work to a distinct work where evidence warrants that boundary; an extension is not automatically the same work or a successor revision. Preprint and journal manifestations can express revisions without implying either identity or extension. Each assertion retains its exact source, target, relation, source evidence and scope, observation time, decision status and any conflicting assertions. Neither similar titles nor chronology alone establishes a relation. Preserve disagreements and mark them unresolved, with no automatic winning value or relation.

Store first-posted, revised, accepted and published dates as separate sourced assertions on their applicable revision or manifestation, retaining unknown values and precision. Do not invent missing dates or collapse conflicting dates. When comparable exact dates violate a claimed chronological sequence, flag the conflict for review rather than rewriting the source. Corrections and claims reference the exact version and their own evidence. A newer manuscript cannot silently replace that reference; an explicit, evidenced review is required to link a claim to another version. Keep historical identifiers and assertions.

## Synthetic boundary exercise

The [fictional fixture](../../tests/fixtures/paper-03-03/lineage.json) and [tests](../../tests/test_version_lineage_03_03.py) exercise a supersession edge, a version-of edge, a separate extended work, a version-specific claim and correction, and a retained conflicting date assertion. They reject reversed comparable dates and circular supersession, and verify that adding a later revision to the fictional fixture leaves its earlier claim reference unchanged; they do not exercise a catalog update operation. These checks use constructed data, not literature records, and do not adjudicate real sources or implement a production catalog.

Open decisions include evidence thresholds, date precision and event scoping, conflict adjudication, and migration after prerequisite acceptance. Independent exact-head review, rights decisions and acceptance remain pending.
