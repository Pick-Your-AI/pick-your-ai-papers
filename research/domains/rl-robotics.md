# Proposed map: interactive methods and robotics evidence

Partial draft for [PAPER-05.05](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/43). This map and the accompanying fictional fixture do not establish a scientific finding, physical reproduction, source rights, or acceptance. It uses the proposed independent axes in PR #202 and exact-revision attribution boundary in PR #222; both remain unaccepted and must be rechecked when their heads change.

## Classification and experimental context

Control, reinforcement learning, imitation learning and world models describe methods, not proof of a domain, task, modality or outcome. They may be combined. Robotics, embodied agents and multi-agent environments describe possible settings; a simulated agent is not automatically a physical robot. For each inspected revision record source wording and locator, domain, task, modality and method separately, retaining unknowns and disagreements. Record simulator and version, robot platform, sensors, interaction budget and evaluation conditions where supported; use unknown when absent, never zero by default. A platform named in a proposed deployment does not demonstrate a trial.

Separate a source's simulated observations, transfer hypothesis, and actual physical trial observations, with their conditions and provenance. A simulation success or sim-to-real claim alone cannot be labeled a physical reproduction. Even a reported hardware trial is an author report, not independent reproduction. Unknown hardware evidence remains unknown, not a failed trial. Do not infer a transfer across different platforms, sensors, environments or interaction budgets without evidence.

## Fictional boundary exercise

The local fixture `tests/fixtures/research/robotics/control-method.json` describes an invented tabletop sorting controller. Its simulated observations and untested transfer statement are separate; no physical trial is supplied. `tests/test_robotics_classification.py` validates the independent axes and rejects promotion of the simulated observation into a physical result, a change of revision, and unsupported physical reproduction. These are synthetic controls, not evidence of real robot performance or scientific validation. The controls report actual automated outcomes when run; independent scientific review, real source evidence, transfer assumptions, rights and the dated acceptance receipt remain outstanding.

## Prerequisite and retarget gate

This draft is based on PR #222 at `af74ddbe5694b82f32d34ea1bd88b27230ef10e4` and references PR #202 at `6d6fc470631b1d42aa2c457ffa6665ac5b99d967`; neither is accepted. The fictional axes use provisional labels, including sorting, control and simulated modalities, pending the taxonomy's accepted vocabulary. Do not merge this draft into #222's contributor branch. Retarget to the integration branch only after **both** #202 and #222 are accepted and integrated there; verify their accepted revisions, reconcile their contracts and rerun checks and exact-head review before marking this ready. A change in either prerequisite requires rechecking the draft. The source reference and locators in the fixture identify an invented scenario, not an external publication.

Research policy and model evidence remain with [the research method](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/docs/RESEARCH_METHOD.md) and [model selection inventory](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/research/T1-model-selection); [runtime calibration #61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) retains measurement acceptance. No hardware report is supplied here, so a comparison with independent reproduction remains open.
