# Conference and venue metadata: synthetic draft

This proposal for [PAPER-02.05](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/16) is stacked on the unaccepted taxonomy in PR #198. It specifies a boundary for fictional examples, not a source inventory, acceptance decision, or permission to acquire or publish records. It does not implement a catalog consumer.

## Canonical facets

Keep a stable event series, a particular event edition, a track within that edition, a proceedings container, and a paper manifestation distinct. Each identifier is scoped to its issuing namespace; identifiers for the event, edition and proceedings need not be interchangeable. A manifestation can be linked to a proceedings container and an edition/track only with evidence for each relationship. A container can have multiple identifiers and tracks; preserve their source, scope and uncertainty. Never manufacture an identifier from a name or year.

| Field | Meaning |
| --- | --- |
| `event_id`, `edition_id`, `track_id` | Separately scoped identities for the series, edition and track. Track kind can be main, workshop, demonstration, challenge, other or unknown; a label alone does not establish acceptance. |
| `event_year` | Year in which the edition occurs, when evidenced. |
| `publication_year` | Year the particular proceedings container was published, when evidenced; it can differ from event year. |
| `proceedings_identifiers` | Zero or more namespace/value pairs for the container; an empty array means unknown, not nonexistent. |
| `submission_status`, `acceptance_status`, `presentation_status` | Independent assertions, with their own provenance and scope; unknown is an explicit state. A review-platform page or submission does not imply acceptance or presentation. Withdrawal does not by itself prove either prior acceptance or presentation. |
| `relations` | Evidence-scoped links between manifestations or works, retaining uncertainty. A duplicate listing is not automatically a duplicate work; a workshop-to-conference extension may be a version or a distinct related work. |

Every real assertion requires a source locator, observation date, and scope, including contradictory evidence. Anonymous author identity remains unknown. Record a withdrawn page as observed rather than inferring identity, acceptance or removal of other manifestations. Do not propagate statuses across tracks, editions or versions. Source rights and access are separate decisions.

## Synthetic boundary cases

The JSON fixture and tests under `tests/fixtures/conference_venues/` and `tests/test_conference_venues.py` exercise only constructed examples: differing event and publication years; independent track and status fields; a submission page with unknown acceptance; anonymous and withdrawn records; a duplicate listing whose identity remains unresolved; and a workshop extension whose work identity is unresolved. Each fictional record names its edition; only the constructed demo and challenge records name a proceedings container. A null container link means unknown. The fixture uses simplified flat statuses and an `anonymous` boolean solely for these examples; it does not model the provenance, scope, contradiction handling, or unknown anonymity required for real assertions. The tests check this limited fixture contract, not truth about a venue or real-world reconciliation.

## Outstanding work

ACL Anthology, PMLR, NeurIPS, CVF and OpenReview are leads listed in the issue, not sources reviewed here. Source inventory and rights decisions, real-record reconciliation, independent exact-revision review, and prerequisite acceptance remain open. No acceptance receipt is claimed. Retarget and reconcile this draft after #198 merges and repeat review and validation.
