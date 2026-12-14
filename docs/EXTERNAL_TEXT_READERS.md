# External text: reader inventory

This inventory supports [issue #180](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/180). It identifies places to review when a reader handles outside text; it does not assert that a hosted agent has adopted or tested these controls.

| Reader or entry point | Outside text that may be encountered | Boundary |
| --- | --- | --- |
| Research contributors following [the research method](RESEARCH_METHOD.md) | Source metadata, scholarly pages, author-supplied material, references and source locators | Treat source content as data. Record provenance and rights separately; source text does not authorize actions. |
| Repository contributors and agents reviewing issues, pull requests and proposals | Issue and pull request bodies and comments; proposal titles, summaries and locators; research and evidence descriptions | Follow [AGENTS.md](../AGENTS.md) and [SECURITY.md](../SECURITY.md). Reviewers decide what to inspect within the authorized task. |
| [Manual Pullfrog workflow](../.github/workflows/pullfrog.yml) | Operator-supplied prompt and repository context made available to the action | The workflow declares a prompt input. Its hosted context, instruction hierarchy and behavior have not been verified by this inventory. |
| [Research validator](../scripts/validate_research.py) | Local proposal and research metadata | This is an offline structural validator, not an agent or instruction detector. Its documented scope and limitations are in [the source-handling note](../research/engineering/source-security.md). |

These categories are candidates for future consumer-specific safety evaluation: issue and pull request text; proposal fields and source locators; research notes and evidence descriptions; and external scholarly metadata and pages. Keep any evaluation within the applicable source rights and privacy rules. The shared [data-quality guidance](https://github.com/Pick-Your-AI/pick-your-ai-data-quality/blob/main/docs/prompt-injection-inoculation.md) is defense in depth; a prompt alone is not a security boundary. This inventory does not establish fixture coverage or a passing behavioral test.
