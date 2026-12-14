# Draft architecture and component relationships

This proposal addresses [#49](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/49) and builds on the unaccepted method identity proposal [#220](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/220) at `fa325d3a91cf9374ef452082b795866ba2cca18a`. Reconcile both with accepted prerequisites before use. This draft is not a catalog admission or scientific acceptance.

## Boundary

An architecture family describes a structural design, distinct from an individual trained artifact, its recipe, implementation, training data, and evaluation. Immediate component edges express only a cited composition at a particular design revision, not identity or behavior. Attention combines values with context-dependent weights; convolution applies shared kernels over neighborhoods; recurrence carries state between updates; state-space blocks describe state transitions and outputs. A hybrid combines distinct mechanisms; these categories are not mutually exclusive or a complete taxonomy. Granularity is a reviewed source-scoped decision, not a universal claim about how every model must be decomposed.

Retain distinct identities for source-defined variants and cite both the original composition and the change. A source-defined rename can preserve an identity when the exact revision and historical design support it. Similarity from a shared component does not establish equivalence or identical behavior. Even a claimed equivalence must specify the compared entities, scope, and evidence; unsupported equivalence remains unknown. Keep training and evaluation evidence on each artifact, never inherit it from a family or another model.

## Fictional mapping exercise

The [fixture](../../tests/fixtures/paper-06-03/graph.json), [invented source records](../../tests/fixtures/paper-06-03/fixture-sources.json), and [checks](../../tests/fixtures/paper-06-03/test_graph.py) are fictional and are not real source evidence. Canal Mix combines attention and convolution; Canal State replaces attention with a state-space block. Their shared convolution supports only limited structural similarity. The earlier Canal Pilot name is connected by an invented rename record. Two fictional artifacts in the same family retain distinct training and evaluation references, with unknown results.

Run `python3 tests/fixtures/paper-06-03/verify_graph.py` and `python3 -m unittest discover -s tests/fixtures/paper-06-03 -p test_graph.py -v`. The checks compare exact fixture citations and compositions, test the rename and variant, reject inferred identity or behavior, and reject borrowed artifact evidence. They exercise a bounded example; they do not prove real-world relationships.

Real primary-source graph evidence, rights and receiving-owner decisions, accepted upstream identity policy, and independent exact-revision research review remain open. No acceptance receipt is asserted by this draft.
