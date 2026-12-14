# Proposed method and algorithm identity

This draft for [#47](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/47) builds on the proposed taxonomy in [#198](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/198) at `e1123b203e11e03d836092480ce85557fa9da6e0` and work identity policy in [#201](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/201) at `1cfb759a5512612d14a5283fc0cca105df14351a`. Both are unaccepted drafts; reconcile this proposal with their accepted revisions before use. This is not scientific acceptance or a catalog admission.

## Boundaries

An algorithm is a specified procedure; an architecture is a structural design; a training recipe specifies a learning procedure and conditions; an implementation is a particular software realization. A named variant is a separately identified candidate linked to its parent only when an exact source supports that relation. A package, fork, checkpoint or model release is an artifact with its own identity; it does not automatically establish a new scientific method. An implementation change may embody a distinct method only after a separately evidenced identity decision. These categories can be related without collapsing them.

Use opaque immutable IDs scoped by entity type. Names are source-scoped observations, not keys: retain original terminology, spelling and renames with the exact source revision and locator. Bind each definition and relation to an exact work revision and passage, preserving disagreement and uncertainty. A shared name does not merge unrelated entities; a changed name does not by itself split one. Never infer scientific novelty, equivalence, or claim continuity from a package, title, or association. Conflicts remain unresolved until a reviewed evidence-based decision; retain history and never recycle IDs.

## Fictional conflict exercise

The [constructed fixture](../../tests/fixtures/paper-06-01/conflicts.json) and [checks](../../tests/test_method_identity.py) contain only invented identifiers, source revisions and locators. They model two source-documented names for one algorithm, two unrelated algorithms sharing a name, a distinct variant, and separate architecture, recipe, implementation fork and release. The checks observe that a rename retains the typed ID; the shared name resolves to two candidates; the variant remains distinct with an explicit parent assertion; and artifacts do not enter the method index. Missing evidence and unsupported parent links are rejected. These are bounded consistency checks, not real source verification, a production resolver, or evidence of scientific novelty.

Open questions include the adjudication authority, evidence thresholds, variant granularity, and migration from the final upstream policy. Real primary sources, rights, prerequisite acceptance and independent exact-revision review remain pending.
