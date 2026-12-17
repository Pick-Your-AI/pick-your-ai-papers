# Research mission and audiences

This proposed charter for PAPER-01.01 defines what a reader can learn from the scholarly directory. A useful result lets the reader identify the exact version of a work, find the evidence behind a claim, understand the conditions that limit it, and see what remains unknown. The directory supports literature discovery and evidence comparison. Individual clinical decisions, product recommendations, and purchase or deployment decisions are outside its scope.

The charter follows the [repository charter](../../docs/charter.md), the [scholarly research method](../../docs/RESEARCH_METHOD.md), and the [source-rights policy](../../docs/PUBLICATION_RIGHTS.md). The organizational coverage audit proposes a literature index and identifies the existing T0–T6 ownership and frozen builder contract as boundaries to preserve. It does not itself authorize repository creation or publication. [Research #509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509)

## Reader questions

| Reader | Starting question | Useful result |
| --- | --- | --- |
| Researcher | What work in an adjacent field bears on this research question? | The exact revision, claim locator, study conditions, and contrary evidence if it has been checked. |
| Student | How did this method or claim change over time? | A dated sequence of verified revisions and a clear indication of changed or unresolved claims. |
| Practitioner | Which methods are relevant to the task and environment I described? | A bounded comparison with observed conditions, unmet prerequisites, and applicability left unknown where evidence is missing. |
| Reviewer | Can I trace this statement and assess the kind of evidence behind it? | The primary locator, exact revision, evidence status, material-use decision, and an explicit route for corrections. |

## Reader journeys

**Paper to evidence.** Begin from a question and a candidate work. Resolve the work, revision, and publication manifestation separately. Link the claim to an exact primary locator when available. Record who made the claim, its conditions, conflicting eligible evidence, and any unknowns. Keep an inaccessible or mismatched source visible as unresolved. A verified citation establishes the source relationship it actually checks.

**Method to reproduction.** Start from an exact claim and identify the method version, relevant artifacts, task and metric, inputs, and conditions. Record the minimum missing prerequisite when a meaningful attempt is impossible. Distinguish artifact availability, a planned attempt, an attempted reproduction with an observed result, and an attempt with no usable result. A source-use decision applies to the specific material and operation.

## Observable success

Define the eligible task set before opening the sample. Count each task once, even when it has several links. Keep access failures and unresolved cases visible in their original denominator.

| Measure | Numerator | Denominator |
| --- | --- | --- |
| Evidence traceability | Tasks that reach the intended evidence at a checked, precise primary-source locator in the correct revision, with the correct evidence status and relevant study conditions | All predeclared eligible paper-to-evidence tasks |
| Reproduction triage | Tasks with a scoped next attempt or a concrete missing prerequisite and correctly stated attempt status | All predeclared eligible method-to-reproduction tasks |
| Boundary handling | Boundary fixtures whose recorded outcome retains the study limits and gives the correct evidence and applicability status | All predeclared boundary fixtures |

Report documented locator unavailability against the same denominator. A documented reason can satisfy a boundary check for the fixture. The traceability numerator requires a reached source, so unavailable, mismatched and unresolved locators receive zero traceability credit. Extra links earn no additional credit. Use separate review evidence for scientific claims and separate receiving decisions for a production handoff.

## First boundary review

The synthetic novice case traces an author-reported negative result to revision r2, Results §2, Table 2, for benchmark A. Applicability to benchmark B is unknown. The synthetic specialist case starts with a practitioner question about a different environment. The journey returns the reported conditions and the missing compatibility evidence, with no eligibility or deployment conclusion. The dated [work-package receipt](../../evidence/work-packages/PAPER-01.01.json) records the preparer walkthroughs, separate locator outcomes, and unresolved decisions.

The receipt schema admits draft records only. Formal acceptance requires a separately authorized and independently reviewed receipt contract. That contract must bind a dated independent review disposition and the receiving decision to the exact charter revision and scope.

When this charter was observed on 2026-12-02, GitHub recorded CompleteDotTech as the sole assignee. A read-back on 2026-12-17 shows a second assignee, AIalliAI, added by self-assignment on 2026-12-15. The research policy maintainer retains scope authority. Receiving acceptance and the independent review disposition are pending. Questions for that review are which initial task strata and sample sizes are representative and which applicability vocabulary the receiving team can support. No reviewer disagreement has been recorded yet.
