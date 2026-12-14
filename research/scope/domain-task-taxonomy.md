# Proposed scientific field and task labels

Draft for [PAPER-01.05](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/7), based on the unaccepted object vocabulary in PR #198. This is a subject-label proposal, not an inclusion, rights, scientific-validity or release decision. Labels describe an inspected version and manifestation; retain the evidence and do not transfer them automatically to another revision. No real corpus has been classified.

## Independent axes (proposal v0.1)

Apply zero or more supported labels on each axis. These examples are an extensible vocabulary, not an exhaustive hierarchy. English is the canonical identifier; aliases are search aids, not proof that a source uses the same concept.

| Axis | Meaning | Example labels (English; Spanish alias) |
| --- | --- | --- |
| Domain | Field or application studied | robotics (robótica); medicine (medicina); biology (biología); mathematics (matemáticas); general AI (inteligencia artificial general) |
| Task | What the system is intended to do | perception (percepción); navigation (navegación); question answering (respuesta a preguntas); prediction (predicción); planning (planificación) |
| Modality | Form of input or output | image (imagen); video (vídeo); text (texto); audio (audio); physical action (acción física) |
| Method | Approach used | symbolic reasoning (razonamiento simbólico); probabilistic inference (inferencia probabilística); neural networks (redes neuronales); embodied AI (IA corporizada) |

Domains need not imply tasks, modalities or methods. A model family such as a language model is a method, not the sole domain. Historical names are aliases only when the inspected source supports the equivalence; retain the source wording when uncertain. Multiple methods and mixed domains can coexist. These Spanish glosses are proposed aids and need language review; they are not a complete multilingual vocabulary.

For each assertion record the axis, canonical label, source wording, evidence locator, inspected revision, taxonomy version, annotator and confidence. Do not infer labels from title alone. When evidence does not establish a label, record `unknown` for that axis with the reason; unknown is not a negative claim. If a supported label and unresolved aspect coexist, retain both and explain the uncertainty. Preserve disagreement and the evidence for each interpretation until adjudicated. Version the vocabulary; record additions, splits, merges and mappings without silently rewriting earlier annotations.

## Synthetic boundary exercise

These invented descriptions are fixtures, not scientific evidence. The preparer applied v0.1 once; no independent agreement study has occurred.

| Case | Description and preparer result | Remaining uncertainty |
| --- | --- | --- |
| Robot vision-language | A robot uses images and text to plan physical navigation. Domain: robotics; task: perception, planning, navigation; modality: image, text, physical action; method: unknown. | A model architecture was not specified. |
| Mixed scientific | A probabilistic model predicts biological outcomes. Domain: biology; task: prediction; method: probabilistic inference; modality: unknown. | Input form unspecified. |
| Historical name | A fictional paper calls its rule-based method an expert system. Method: symbolic reasoning; other axes: unknown. | Mapping is conditional on the stated rule-based description, not the historical name alone. |

## Agreement and change procedure

Two independently identified reviewers should label the same fixed, versioned set without seeing each other's labels, including mixed-domain and historical-name cases. Record each reviewer's per-axis sets, evidence and unknowns, exact taxonomy revision and disagreements; report exact-match counts per axis and per-label agreement with denominators, including unknowns, before adjudication. Record adjudication separately and retain both original annotations. This draft has one preparer and three synthetic cases: independent agreement, disagreement counts, adjudication and version-change observations are **not measured**. A future revision must report actual observations and remaining failures, not infer agreement from this exercise.

Independent exact-revision review, language review, prerequisite acceptance and a dated acceptance receipt remain pending. This proposal does not satisfy the issue's completion rule.
