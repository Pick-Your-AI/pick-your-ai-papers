# Fictional comparison examples

These invented examples are a partial proposal for [#67](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/67), not paper observations or scientific acceptance. The [fixture](../../tests/fixtures/research/comparison-examples/examples.json) and [tests](../../tests/test_comparison_examples.py) preserve comparison conditions and nonpositive outcomes. They build on the draft metric examples in #235; reconcile them with the accepted prerequisite before real use.

Record the baseline and reference versions, tuning protocol, trial budget and data access alongside metric and study context. Link each ablation to the exact reference version and changed factors. Retain failures, omitted controls and unavailable ablations as distinct states, without inventing outcomes. A null result is not proof of equivalence; equivalence needs its own supporting design and evidence.

In the fictional fixture, the matched control has a null outcome and no supported equivalence; the filter ablation has a negative outcome; and the memory ablation failed before an outcome was recorded. The other controls have unequal trial budgets or different data access, respectively, so matching names alone cannot establish fairness. An omitted control and unavailable ablation remain visible with unknown versions and outcomes. The tests check these recorded distinctions and factor changes, not a general fairness judgment or any actual study.

Real records require exact source revisions, rights, study and metric context, a documented assessment of limitations, and independent scientific review. The prerequisite #66 remains open. This fixture does not supply the issue's canonical acceptance receipt or complete its research criteria.
