# Draft citation candidate boundary

This proposal is stacked on [identifier normalization #211](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/211) at `d2a13b184bf485e46e243f1ec27de78dae974ce3`. Its prerequisites are unaccepted. It defines an offline, fictional-fixture exercise, not permission to ingest real records or operate a service. Reconcile this proposal when the prerequisite changes. Version lineage is separately scoped to #25.

## Intake and comparison

A future intake must establish permission and retain the source text unchanged with provenance and a distinct parser output, parser version, field-level uncertainty and errors. Structured and user-supplied citations are possible inputs only after that permission is established. The exercise accepts already separated fictional fields; it does not parse free text or contact a resolver. Parser omissions and guesses must never replace source evidence.

The fixture comparison reports exact, case-insensitive matches and conflicts for title, author, year, venue and persistent identifier. Missing fields are unknown, not agreement; unsupported non-string values are invalid. IDs are compared only as supplied; #211's proposed normalization may later supply separately recorded candidates, not proof of identity. Truncated author lists, translated titles and noisy years cannot be inferred equal by this exercise. Every provided candidate is reported, including conflicting or incomplete candidates; there is no automatic selection, score, identity binding, or creation of a record. Multiple candidates and absent identifiers require review. The reviewer's decision must retain conflicting evidence and provenance rather than overwrite it.

## Observed boundary

Run `python3 -m unittest tests.test_citation_candidates -v` (or discovery). The fictional fixtures cover missing identifiers, multiple candidates, truncated author lists, translated titles, noisy years, conflicting fields, and a plausible unmatched reference. The last reports two nonmatching candidates with conflicting fields and makes no selection or invented paper. These checks exercise a narrow comparison representation, not parser accuracy, real-world recall, identifier validity or an accepted research finding. Input permissions, parser selection, calibrated matching, translations and human review procedure remain open. Independent exact-head review and prerequisite acceptance are pending.
