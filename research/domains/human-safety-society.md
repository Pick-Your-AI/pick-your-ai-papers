# Fictional human-centered and socio-technical classification exercise

Partial draft for [PAPER-05.07](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/45). This invented exercise composes the subject-label proposal in [#202](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/202) at `6d6fc470631b1d42aa2c457ffa6665ac5b99d967` and method exercise in [#232](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/232) at `544579658486296c9a123d2d556a44b377c33268`. Both prerequisites are drafts; reconcile this example if either changes. It contains no actual participants, external data, findings, or privacy approvals.

## Boundary and invented context

A fictional team explores a text-based scheduling assistant for two invented groups of workers. The imagined evaluation takes place in a simulated workplace, not an actual deployment. The system proposes a schedule; a human may revise it. One value assumption is that equal access to a desirable shift matters, while another is that workers with a stated preference should be served equally. These objectives can disagree. The invented threat model is unequal assignment of desirable shifts between groups, not every possible harm to workers. These groups are labels in a fabricated table, not demographic categories or claims about people.

Under #202's independent axes, the domain is a proposed socio-technical workplace study, the task is scheduling, modality is text, and system method is unknown. Scheduling and the domain are proposed extensions, not accepted vocabulary entries. Do not infer model architecture. Under #232, the research components are an experiment and qualitative interviews; the manually described outcome is descriptive, not causal. An experiment label alone does not validate design or identify effects.

## Contrasting measurements

The invented table below counts desirable shifts and stated preferences. It is constructed solely to show that definitions matter; it is not a fairness finding.

| Group | Workers | Desirable shift assigned | Stated preference | Preference and assignment |
| --- | ---: | ---: | ---: | ---: |
| A | 10 | 6 | 5 | 4 |
| B | 10 | 4 | 5 | 4 |

Assignment rates are 6/10 and 4/10, a 0.2 difference; among those stating a preference, assignment rates are 4/5 and 4/5, a zero difference. Neither definition establishes the appropriate fairness criterion. These overlapping counts are consistent but omit individual records, other preferences, outcomes and confounders. The table cannot show whether a disparity is justified or caused by the assistant. A separate invented interview exercise with three participants can surface different experiences but is too small to estimate prevalence; nonresponses and alternative interpretations remain unknown. Counterevidence and conflicting accounts should be retained rather than collapsed into a global ranking.

## Coverage and limits

| Tradition | Question or method boundary |
| --- | --- |
| HCI and accessibility | Qualitative interaction and access barriers depend on task, setting and participants. |
| Labor and participatory studies | Workers' agency and selection into participation matter; the fictional exercise does not establish representation. |
| Interpretability and alignment | Conceptual examination of explanations and stated objectives does not establish faithful explanations or alignment. |
| Robustness and privacy | Formal or experimental threat models must state perturbations, data and assumptions; none is evaluated here. |
| Fairness and governance | Measurement and oversight choices are contextual and contestable; the toy table only illustrates two definitions. |

Formal, experimental, qualitative and conceptual traditions may coexist. This example checks only arithmetic and the presence of the stated context; it is not a complete map, an empirical study, a rights determination, or an acceptance receipt. Real evidence, sources, actual contested findings, independent exact-revision research review and the prerequisites remain open.
