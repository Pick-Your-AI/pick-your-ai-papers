# Foundational literature: discovery exercise

This is a partial, fictional exercise for [#96](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/96), not a historical bibliography. The work, source names, dates and locators in the fixture are invented. No real source or rights status is asserted.

For real research, search books, proceedings, technical reports and early journals as well as indexed preprints. Record language, digitization, archive access and identifier gaps. Use attributed historical surveys as leads and inspect the underlying sources before presenting their accounts as evidence. Prioritize gaps and diverse traditions rather than current citation counts alone. Review symbolic, statistical, connectionist and probabilistic traditions; record missing primary material and unresolved findings explicitly.

## Checked fictional chronology

The separate fixture `tests/fixtures/paper_12_02/chronology.json` gives a 1932 publication event anchored to an invented issue ledger and a 1950 interpretation attributed to an invented survey. The ledger is an archival record of issuance; the later survey's possible predecessor claim is an interpretation, not proof of influence or invention. The fictional report has no DOI but remains eligible for identity research using its alternate locator. These observations do not establish real historical coverage.

Run `python3 scripts/check_foundational_fixture.py tests/fixtures/paper_12_02/chronology.json` and `python3 -m unittest discover -s tests -p test_paper_12_02.py -v`. The checks exercise source roles and the no-DOI boundary, not the truth or availability of any source. Real representative-era observations, source and rights assessment, accepted prerequisites and independent exact-revision acceptance remain open. This draft does not close #96.
