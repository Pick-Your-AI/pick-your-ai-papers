# Proposed evidence confidence and qualification, version 0.1

This draft for [PAPER-01.06](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/8) depends on the proposed admission boundary in [PAPER-01.03](inclusion.md), PR #197 at `ad3a3dfec4ccac2b08b3509c4332d046a2a16738`. Admission is not scientific validation. This is a proposed contract for review, not accepted policy, accreditation, a real assessment or a claim of reproduction.

## Separate dimensions

Record each assertion against the exact work, revision, manifestation and, for a substantive result, the specific claim and conditions. Keep citation identity (does the citation identify this object?), claim support (what evidence supports or contradicts this particular claim?), and reproduction (was this result independently obtained under specified conditions?) as separate fields. Never combine them into a score or let a state in one dimension promote another.

Each field is **unresolved** when evidence is absent, inaccessible, conflicting or insufficient to assess it. **Inspected** means a reviewer examined identified evidence for that field and recorded observations and limits; it does not imply the claim is true. **Corroborated** means a qualified independent reviewer found explicitly identified, independent evidence that corroborates the scoped assertion, with contrary evidence and limitations recorded. It is not a guarantee of truth, generality or future reproducibility. A negative or inconclusive result is recorded as such, not silently converted into corroboration. Unknown identity, independence, version, conditions or outcome remains unresolved for the affected assertion.

## Proposed promotion and provenance

For every field retain evidence locator, access date, exact version, observed result, scope, limitations, conflicts and provenance: author, vendor, independent, or unknown. Preserve each source's role and relationships; an author-hosted copy or vendor statement is not independent merely because it has another URL. Independence must be evidenced, not inferred from a label. Promotion to corroborated requires exact-version support and an identified independent reviewer receipt recording revision reviewed, scope, evidence, disposition, date, conflicts and limitations. If any required element is unknown or disputed, do not promote. Corrected versions and new contradictory evidence trigger reassessment; retain prior decisions and reasons.

For reproduction, record the claim, target version, materials, methods, environment, outcome and deviations. Code availability, an author's run, or a vendor demonstration is not successful independent reproduction. An independently executed attempt with an inconclusive or failed outcome is evidence of an attempt, not corroboration. Citation count measures neither correctness nor replication. Rights, access and applicability remain separate questions.

## Fictional boundary exercises

The preparer ran the scoped deterministic cases in `tests/test_evidence_levels.py`; the observations below are toy contract checks, not evaluations of papers or scientific review.

| Constructed case | Observed reproduction state | Reason |
| --- | --- | --- |
| Highly cited work, no independent experiment | unresolved | Popularity supplies no reproduction evidence. |
| Code available, no execution | unresolved | Availability is not execution. |
| Independent execution with exact version and receipt, successful scoped result | corroborated | Selected necessary fixture inputs are supplied; this does not establish qualification. |
| Successful execution against a different version | unresolved | Exact-version support is missing. |
| Successful independent execution, reviewer receipt missing | unresolved | Promotion requires a receipt. |
| Independence unknown | unresolved | The fixture cannot establish independence, so the required input is absent. |
| Independence asserted, reviewer receipt unverified | unresolved | The fixture cannot establish the receipt, so the required input is absent. |
| Independent attempt with a failed result | inspected | The attempt was examined but does not corroborate success. |

The unknown-independence and unverified-receipt cases are distinct reasons for the same unresolved state; the fixture encodes each unestablished requirement as false, not as a finding that it is false in reality. The positive fixture tests only selected necessary conditions. It omits evidence locators, provenance, conditions, limitations and an identified qualified reviewer, so it cannot establish qualification. A separate fictional claim-support check varies citation count with no supporting evidence and remains unresolved. These outcomes test only the stated inputs. They cannot verify a reviewer's independence, source authenticity, scientific methods, rights, or a real-world claim. Independent exact-revision review, acceptance of #197, research policy and receiving decisions remain open. The definitions of sufficient corroboration and how disagreements are resolved require independent review.
