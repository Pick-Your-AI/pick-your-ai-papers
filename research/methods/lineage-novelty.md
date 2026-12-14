# Draft method relations and novelty

This conceptual exercise addresses [#52](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/52). It builds on the unaccepted method identity proposal [#220](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/220) at `fa325d3a91cf9374ef452082b795866ba2cca18a`, and refers to the separate, unaccepted revision lineage proposal [#215](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/215) at `7f2f29064bf7a18868cf2c25cb25ee19608ca268`. The latter is not in this branch's ancestry. Reconcile both proposals with their accepted revisions before using this design. The fixture is entirely invented; it makes no claim about real research.

## Assertion boundary

A relation is directed from the subject method to a related method and records its kind, exact subject source revision, locator, attribution, evidence and qualification. `explicit_derivation` requires a source explicitly describing derivation; `cited_inspiration` records a source's stated inspiration; `reviewer_inference` is attributed to a reviewer and remains an inference. A citation alone establishes none of these causal relations. A prior related method and independent contemporaneous work can be recorded without asserting influence. Method identities are distinct from implementations and names; source revisions are distinct from works. Neither a shared name nor a later revision transfers an assertion.

A novelty statement is an attributed claim scoped to a feature and time, not a verified fact. Preserve counterevidence with its exact revision and locator alongside the claim. Competing accounts leave priority disputed; timestamps alone do not resolve it. Missing counterevidence does not establish novelty. The invented example in [the fixture](../../tests/fixtures/paper-06-06/relations.json) illustrates all these distinctions, including a citation that must not become a derivation. The accompanying tests check the modeled boundary, not the truth of literature or a production graph.

## Remaining work

Review source evidence for every actual edge, reconcile exact accepted #25 and #47 inputs, resolve evidentiary thresholds and attribution, and obtain independent exact-revision research review and rights/receiving-owner acceptance. Real source evidence and a dated acceptance receipt are not supplied here. These checks cannot close #52.
