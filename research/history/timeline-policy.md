# Historical research timelines and milestone criteria

Offline draft for [PAPER-12.01](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/95). The runnable example uses invented works, dates, archives, and geographic perspectives.

## Historical scope and inclusion

For each timeline, record the historical question, period, relevant traditions and geographic perspectives, candidate selection method, source access limits, and coverage gaps. Include a milestone when the exact event bears on the question and a locatable record supports its identity, actor, event type, and date at the precision shown. Keep traceable leads with missing dates or provenance as unresolved. Record the reason for exclusions. Books, journals, proceedings, technical reports, release records, and records of actual use or retrospective attribution may qualify within the declared scope.

The fixture examines the public appearance and later use of slate-routing work from 1930 through 1949. It samples proceedings, release registers, users’ minutes, and retrospective programs across four fictional region-and-tradition pairs. Its denominator is the four declared perspectives. A confirmed event counts toward placement only if its entire date interval falls within the declared window.

| Milestone | Evidence for inclusion |
| --- | --- |
| Publication | A publisher, archive, or comparable record dates the public scholarly appearance of the specified revision and manifestation. Preserve different public appearances as distinct events where the evidence supports them. |
| Release | A record dates when the named issuer made a specified artifact version available. |
| Adoption | A named adopter’s record or an independent observation dates actual use of the specified version in a described context. Attribute the use to that adopter. |
| Retrospective recognition | A dated retrospective, survey, program, or comparable source identifies the recognition, who gave it, and the work it concerns. Attribute the recognition to that source. |

## Dates, anchors, and historical claims

Store each source-reported date as a calendar day, month, year, inclusive day range, or unknown. Retain its attribution and locator. Treat coarse dates as closed intervals in comparisons and display the original precision. Keep separately attributed reports when dates conflict or sources describe the same event at different, overlapping precisions. Hold both cases for reconciliation. Keep an interval crossing the scope boundary visible as unresolved, and record an interval wholly outside it as an exclusion.

The exercise checks two pinned local observation catalogs. The cited source anchor and the independent corroborating anchor must agree on the work, exact version and manifestation or artifact, named actor, event kind, and date at the stated precision. Check both exact locators. Records with a common origin count as one source. Keep singly sourced and unmatched reports visible with their dispositions. For real intake, a reviewer must verify the original material, the applicable date and observation scope, and whether the corroborating record has independent provenance.

Summarize chronology by milestone kind. Describe a unique earliest placement as the earliest independently anchored indexed event of that kind within the named sample. Require its interval to end before the start of every other comparable indexed event. When date intervals overlap or tie for the earliest position, show the competing candidates and leave the unique placement unknown. Keep unresolved candidates and gaps visible beside the summary. Release, adoption, and retrospective recognition each have their own date and evidence.

Preserve a predecessor or parallel-work link with its exact source and endpoints. Treat the link as the source’s historical assertion. Require separately reviewed evidence for derivation or causal influence. A timeline comparison or a citation can help locate evidence for that review. Preserve source-attributed priority claims alongside disputes or counterevidence. A first-invention finding requires a separate historical evidence review covering the stated field, period, prior work, and unresolved claims. The fixture leaves first invention unknown even when it can identify an earliest indexed event.

## Review timeline omissions

Compare all declared perspectives and list their placed records, unresolved candidates, and excluded records. Flag perspectives with only unresolved candidates or zero in-scope candidates. A historical review should also record source gaps from language, digitization, geography, and archival access, along with the search procedure and what would change the result.

The fixture produced six placed milestones, four unresolved candidates, and one out-of-window exclusion. The Merewick Coast’s diagrammatic and Lintel River Basin’s tabular traditions each had independently anchored items. The Kestfell Uplands had an earlier publication report corroborated by a mirror of the same source and an independently corroborated interval that crosses the scope boundary. Both remain unplaced. The only Sable Headlands record falls after the scope window, leaving that perspective missing. The Basin’s disputed release retains both dated accounts, and its undated publication remains visible.

The output places *Pocket Slate* first among the independently anchored publications in the sample. First invention remains unknown. Removing the independent anchor for *Pocket Slate* leaves the year-only *Folded Slate* and month-only *River Tables* as overlapping earliest candidates. The fixture retains one predecessor link and one parallel link with their exact source attribution. A borrowed predecessor citation and a borrowed priority citation remain unresolved. The omissions review reports incomplete coverage. The reproducible fixture output and tests record these observations.

## Reproduce the exercise

Run from the root of the local packet with Python 3.12.

```bash
python3 -IB scripts/check_fictional_timeline.py tests/fixtures/paper_12_01
python3 -B -m unittest discover -s tests -p test_paper_12_01.py -v
```

`timeline.json` declares the sample, kinds, dates and source anchor IDs. `primary.json` and `corroboration.json` store keyed observations with original-source labels, locators, and origin groups. The timeline pins the exact bytes of both catalogs. The tests independently specify expected placements, source dispositions, and omissions. Hash checks bind the local fixture bytes. They provide integrity evidence for the exercise.

## Acceptance and linked work

Version lineage and method attribution are prerequisites for the real timeline. The foundational literature and narrative handoffs depend on its accepted policy. [Version lineage #25](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/25), [method attribution #52](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/52), [history epic #94](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/94), [foundational literature #96](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/96), [historical narratives #101](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/101).

Formal acceptance requires accepted prerequisite outputs and a dated receipt at `evidence/work-packages/PAPER-12.01.json` identifying an independent reviewer, immutable revision, scope, criterion dispositions, failures, and remaining limits. The planned packet is absent from this draft; it will record the observed fixture checks and pending review separately. Real historical breadth, source and rights review, and receiving-owner decisions remain open. [pinned papers research method](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/ee46ebf0ee11bef73a4eb12e5817d39cd0504cea/docs/RESEARCH_METHOD.md), [parent coverage audit #509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509).
