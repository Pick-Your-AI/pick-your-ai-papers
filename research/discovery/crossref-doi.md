# DOI metadata intake and provenance (draft)

[PAPER-02.02](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/13) is stacked on the proposed [object taxonomy](../scope/object-types.md) in PR #198. This is a proposed contract, not an acquisition service, accepted source policy, or permission to use source material. No registry or publisher records were fetched for this exercise.

## Boundary and identity

Treat each provider response as a dated observation with its source, locator, retrieval time, raw identifier, field path and raw value. A deposited value is a provider-reported assertion; it is not independently verified. A DOI is an identifier for a registered object, not proof that a claim is correct or that two works, versions, manifestations, artifacts or notices are interchangeable. Preserve those distinctions and support every relationship with evidence. A missing field is unknown, not negative evidence. Reconciliation must retain competing values and their origins rather than overwrite them.

The fictional fixture exercises only a deliberately narrow lexical subset: trim whitespace, recognize a bare DOI, `doi:` prefix or HTTPS `doi.org` resolver, percent-decode the resolver path, and lowercase the resulting ASCII identifier. It returns unknown for other forms. This is a matching aid, not a complete DOI validator, a resolution check, or a rule for discarding other legitimate spellings. Keep the raw spelling with each observation; do not use a failed normalization as evidence of nonexistence.

## Proposed field provenance

| Field | Proposed treatment | Unresolved boundary |
| --- | --- | --- |
| DOI and type | Preserve raw and normalized identifier, provider and observed type separately. | A registry type does not establish work/version identity or inclusion. |
| Titles and contributors | Preserve each reported value, order, role, source and observation time. | Names, affiliations, titles and identities require independent evidence; no correction by inference. |
| Dates | Preserve field name and the exact year, month and day precision reported. | Different fields or observations can conflict; never fabricate a day or silently select a winner. |
| Relations | Preserve relation type, target identifier, source and scope as assertions. | Resolve identity and version relationships separately; a link does not verify a claim. |
| Missing or unsupported fields | Record absence in the observed response and distinguish it from an unknown provider capability. | Coverage and provider-specific omissions have not been measured. |

No field is cleared for a particular reuse, redistribution, attribution or publication. Source-specific rights and permitted purpose must be assessed before real intake or publication; public availability and DOI resolution are not grants. The source-use decision remains with the [policy owner](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/41).

## Acquisition and reconciliation proposal

Any future approved collection should persist the query and filters, provider, acquisition time, cursor and last durable checkpoint together. Commit the checkpoint only after the corresponding observations are durably stored; on restart replay safely and retain observation provenance. Cursor expiration, provider changes, partial pages and duplicate observations require explicit handling. This is a design proposal, not authorization for a recurring job, and no cursor behavior has been tested against the provider.

For an approved sample, compare each exact DOI observation to its publisher landing metadata, recording both locators, observation dates, fields, precision, discrepancies and unresolved identifiers. Do not infer a match from a title alone. Keep conflicting titles, conflicting deposited publication dates, missing dates and unresolved DOIs visible for review. A resolving DOI does not establish correctness of any scientific claim. No actual sample comparison was performed: this remains an unmet acceptance criterion, as do rights, receiving acceptance, taxonomy acceptance and independent exact-revision review.

## Fictional controls

The tracked [fixture](../../tests/fixtures/crossref/crossref_fixture.py) is the exact five-control hand-authored exercise from the prior offline receipt. It groups five synthetic Crossref-shaped observations; these are not real records or evidence of registry coverage. Run `python3 -I -S -B tests/fixtures/crossref/crossref_fixture.py -v`. It checks lexical forms, rejected out-of-scope forms, retention of duplicates and raw spellings, conflicting partial dates, and missing/full dates. The two synthetic identifiers do not establish resolution, correctness or source rights.
