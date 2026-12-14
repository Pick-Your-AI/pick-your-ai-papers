# Fictional source capability and coverage fixture

Draft for [PAPER-02.07](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/18), stacked on the unaccepted [subject-label proposal](../scope/domain-task-taxonomy.md) in PR #202 at `6d6fc470631b1d42aa2c457ffa6665ac5b99d967`. This is an invented exercise, not a survey, source recommendation, coverage finding, rights decision, or permission to acquire data. Neither the sources, places, records nor languages below identify real collections or regions. Retarget and reconcile this draft when the prerequisite is accepted.

## Capability comparison exercise

| Invented source | Stated fixture scope | Discovery capability supplied in fixture | Explicit unknowns |
| --- | --- | --- | --- |
| Fictional Clinical Index | Biomedical literature | Publication-type labels and identifiers; original title | Coverage, exclusions, actual mappings, metadata and full-text rights |
| Fictional Cross-Field Index | Scientific literature across disciplines | Separate source and publication-type fields | Coverage by discipline, field completeness, access and rights |
| Fictional Local Index | Literature in the invented language Luma | Original and separately attributed translated title | Any real regional or language coverage, exclusions, access and rights |

These rows describe only inputs to this exercise. An index's stated domain does not establish clinical effectiveness or regulatory suitability. A missing field is unknown, not an absence from a real source. Metadata and full text require separate material-, field-, and use-specific evidence; no access or reuse is authorized here.

## Synthetic semantic transfer cases

The preparer exercised the following invented inputs using `tests/test_domain_regional_fixture.py`. They test retention rules rather than the capabilities of any actual provider or acceptance of a mapping. The labels are source-side strings; none is silently mapped into an accepted taxonomy.

| Case | Input and expected observation |
| --- | --- |
| Biomedical | Retain both a recognized-looking and an unmapped fictional publication type and their source identifiers. Clinical effectiveness, regulatory suitability and AI relevance remain unknown. |
| Multilingual | Preserve an original title byte-for-byte and retain a supplied translation with its separate provenance. Do not promote a translation to an absent original. |
| Cross-field | Keep source and publication type distinct. Missing subject axes remain unknown, rather than inferring a domain, task, modality or method from a title. |

## Remaining work

A source curator must survey actual disciplinary and regional leads, document scoped evidence for coverage, exclusions and language support, and verify biomedical publication-type mappings against accepted taxonomy and real source documentation. The appropriate authority must assess metadata and full-text rights separately for intended uses. No source collection was fetched or published. Independent exact-revision review, prerequisite acceptance, scientific and language review, and a dated acceptance receipt remain open. This fixture alone does not satisfy the issue's completion rule.
