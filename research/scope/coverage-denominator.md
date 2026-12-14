# Coverage denominator and completeness tracking

PAPER-01.07 is a proposed work-package design. The exercise uses a fictional venue and original synthetic metadata. The policy baseline is Papers main `ee46ebf0ee11bef73a4eb12e5817d39cd0504cea`, including its charter, research method, source-rights rules, and bounded-coverage decision PAPER-DEC-009. [Cached issue reference](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/9) · [Research method at the pinned revision](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea/docs/RESEARCH_METHOD.md)

## Bounded universe and counting units

The `paper-01.07-synthetic-v1` universe is the Fictional Methods Symposium, with publication dates from January 1 through December 31, 2025, inclusive. It covers English and French candidates in the fictional `learning-methods` category. The fixed source set comprises proceedings, a companion index and a supplement. The independently declared roster contains five candidate works, including candidates later excluded or awaiting a decision. Its membership is an input to the exercise and stays fixed across the nine capture batches. The [universe manifest](../../tests/fixtures/paper-01.07/universe.json) and [capture batches](../../tests/fixtures/paper-01.07/snapshots.json) pin the boundary and evidence.

- **Source coverage** counts available captures over expected source identities. An unavailable source has a recorded failure and unknown row count. A missing source has no capture and unknown row count. An available empty capture records zero observed rows for that capture. Repeated delivery of the same capture is counted separately and contributes no extra source or row coverage. Conflicting captures for one source in the same batch fail validation.
- **Observed candidate coverage** counts distinct roster work IDs with at least one resolved observation over the five independently enumerated works. The ledger lists the known unobserved work IDs. It keeps unresolved observations and their evidence outside the observed numerator, with no implied additional unique-work count. The size of the global population and its unobserved portion remain unknown.
- **Discovery and screening** retain every distinct accepted capture row. Raw discoveries reconcile as unique observed works plus duplicate observations plus unresolved observations. Multiple resolved observations for one work retain their source, capture and row locators. Observed works are screened or unscreened. Screened works reconcile to admitted, excluded and undecided decisions with reasons. Fixture publication is a subset of admission. These lifecycle totals describe the observed fixture cohort.
- **Scope versions** bind the roster, date, venue, language, domain and source set. Capture batches carry the exact version and canonical JSON SHA-256 of the enrolled universe. A changed boundary or roster requires a new version and a separately referenced baseline before comparisons. The runner rejects mismatched versions or fingerprints.

## Test coverage claims

Run from the repository root with Python 3.12.

```bash
env -i PATH=/usr/bin:/bin LANG=C.UTF-8 python3 -IB tests/test_coverage_denominator.py

python3 -IB scripts/coverage_denominator.py \
  tests/fixtures/paper-01.07/universe.json \
  tests/fixtures/paper-01.07/snapshots.json all-available --claim bounded-complete

python3 -IB scripts/coverage_denominator.py \
  tests/fixtures/paper-01.07/universe.json \
  tests/fixtures/paper-01.07/snapshots.json source-outage --claim bounded-complete
```

The first claim exits 0. The second emits the full ledger and exits 1. Supply `--claim global-complete` to exercise the global rejection, including against the all-available baseline. Invalid inputs exit 2. Omit the claim flag to reproduce the ledger for a valid batch independently of claim eligibility.

| Independent capture batch | Sources observed | Candidate works observed | Recorded difference | Bounded claim |
| --- | --- | --- | --- | --- |
| All available | 3/3 | 5/5 | Six discovery rows include one cross-source duplicate | Pass |
| Source outage | 2/3 | 4/5 | Index is unavailable with an unknown row count. One known work goes unobserved | Reject |
| Duplicate source | 3/3 | 5/5 | One replay with two rows contributes no new evidence | Pass |
| Missing source | 2/3 | 4/5 | No index capture. Index row count is unknown and one known work goes unobserved | Reject |
| Available empty source | 3/3 | 4/5 | Index capture records zero rows while one known work remains unobserved | Reject |
| Available source omission | 3/3 | 4/5 | Index has one row and omits a known work | Reject |
| Unresolved observation | 3/3 | 5/5 | An extra discovery row has no resolved work ID | Reject |
| Duplicate with missing source | 2/3 | 4/5 | Replaying the proceedings cannot stand in for the missing index | Reject |
| Missing redundant source | 2/3 | 5/5 | The supplement capture is missing even though the other sources cover every roster member | Reject |

The baseline screened four of five discovered works. Two were admitted, one was excluded and one remained undecided. One of the two admitted works was marked published within the fixture. The outage removed the index-only work from the observed numerator, leaving the known candidate denominator at five and the global gap unknown.

The nine report batches reproduced byte-for-byte and all 18 claim exit codes matched their independently specified expectations. Global completeness was rejected for every batch. The negative tests also rejected conflicting captures, an outage encoded as zero rows, an out-of-roster work, a changed scope fingerprint, roster entries outside the boundary, and a publication without admission.

## Outstanding acceptance

The native prerequisites for admission criteria (PAPER-01.03, #5) and classification (PAPER-01.05, #7) are open in the cached issue record. An authorized source roster and venue-year enumeration, applicable rights and receiving-owner decisions, a registered receipt validation contract, and an identified independent reviewer with a dated exact-revision disposition remain pending. The synthetic ledger demonstrates counting behavior only.
