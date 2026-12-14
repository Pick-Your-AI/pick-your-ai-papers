# Draft preprint metadata intake contract

[PAPER-02.01](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/12) proposes a metadata-only discovery boundary. It depends on the unaccepted taxonomy in [PR #198](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/198); reconcile this contract with the accepted taxonomy before use. This is a design and fictional exercise, not a source assessment, permission to acquire data, or an operating ingestion service.

## Candidate record

Retain the discovery source and original identifier exactly. A bare identifier identifies a candidate without establishing which revision was inspected; a version-qualified identifier identifies only the cited revision. Do not silently substitute one for the other. Preserve title, ordered authors, source categories and cross-listings as observed, with unknown values explicit. Aliases and category overlap are candidate links, not proof that two records represent one work. Preserve contradictory observations and the evidence for any identity relation. A preprint's peer-review status remains unknown unless separately supported; a later journal manifestation does not retroactively establish review of the preprint.

Keep submission, revision and withdrawal events as separate typed dates, each with its own source locator and uncertainty. An absent date is unknown, not copied from another event. Preserve an unavailable or malformed result and its failure rather than inventing a record. For each observed field retain primary URL, source identifier, exact revision, field locator, access date and result; a discovery reference alone is not an inspection. Follow the [research method](../../docs/RESEARCH_METHOD.md) and retain independent rights and receiving-owner decisions before publication.

## Evidence and operating limits

The [arXiv API help](https://arxiv.org/help/api) is a source lead, not evidence that this draft has verified the current fields, category coverage, pagination, quotas, failure responses or permitted use. Those details remain unknown until source documentation is inspected and its revision, location and access date recorded. Do not infer rights from accessibility. No external acquisition, downloads, bulk collection or recurring job was performed or authorized by this draft. A separately authorized bounded metadata-only sample must record query, limits, access time, returned and failed cases, source observations and applicable rights evidence; no such sample is claimed here.

## Fictional exercise and remaining gates

`tests/fixtures/preprint/provenance.py` compares one constructed versioned record with its constructed provenance and 17 incomplete or mismatched cases. Run `python3 -I -S -B tests/fixtures/preprint/provenance.py`. It checks only equality to that fixture, not real arXiv identifier syntax, API behavior, acquisition, scientific validity or rights. Its version mismatch and separate withdrawal date cases exercise the boundaries above. The fixture uses an invalid domain and fictional names and dates.

Before acceptance: inspect and cite source contracts and operational limits; obtain authorization and perform the bounded sample, retaining malformed, missing-version and unavailable results; review rights and receiving decisions; and obtain independent review at the exact revision. The accompanying receipt is a draft and records no acceptance. Keep the issue open until every criterion has an evidenced disposition.
