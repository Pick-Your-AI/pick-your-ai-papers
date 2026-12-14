# Proposed research-object vocabulary

This draft for [PAPER-01.04](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/6) depends on the proposed [inclusion boundary](inclusion.md) in PR #197, itself contingent on PR #171. It is a modeling vocabulary, not an admission, publication, rights, or policy decision. Assess an exact work, revision and manifestation under the applicable inclusion criteria; an object type alone does not establish eligibility.

## Facets and relationships

| Facet | Meaning and boundary |
| --- | --- |
| Work | An intellectual research contribution, distinct from its particular expressions and releases. |
| Version | A specific revision of a work. Claims and evidence are scoped to the revision inspected; do not assume they persist across versions. |
| Manifestation | A particular released expression of a version, such as a preprint, journal article, proceedings article or thesis. Multiple manifestations may express one version; retain each rather than silently deduplicating. A proceedings *volume* is a venue/container, not automatically a paper. |
| Venue | A journal, conference, proceedings volume or institution associated with a release. Venue and peer-review status are separate, evidenced attributes, not object identity or proof of quality. |
| Artifact | A separately identifiable supplement, code release or dataset, linked to a work or version with a supported relation. Its type, revision, rights and availability are independent of the paper's publication status. A dataset paper is a research work; its archived dataset is an artifact. |
| Claim | A scoped assertion made in a particular version, with evidence and provenance. A claim is not an artifact or a verified result. |
| Notice | A separately identified correction, retraction or other notice, linked to its target and scope when supported. It does not replace a paper merely because it corrects it. |

A preprint and a journal article may be manifestations of versions of the same work when evidence supports that relationship; otherwise leave it unresolved. A conference extension may be a later version or a distinct related work, depending on evidence of the contribution and relationship; do not infer either from venue or title. Preserve source locators, dates, relation scope, uncertainty and contradictory evidence. Identifiers and their implementation are outside this draft (#23). A replacement article is a new manifestation or version only when the release evidence establishes that relationship; a notice and its target remain separately identifiable. Never carry a claim or status forward automatically.

## Fictional boundary exercise

The following constructed cases are not real sources or catalog entries. The preparer evaluated the assertions using the vocabulary above; they are not independent acceptance.

| Case | Observed result | Limit |
| --- | --- | --- |
| A dataset paper describes a method; an archive separately releases its dataset. | One work and its paper manifestation are linked to a separately typed dataset artifact. The paper's publication status does not determine the dataset's status. | The relation and each status require evidence in a real case. |
| An editorial correction names a specific article and corrects one table. | A notice targets the article and scoped correction; both remain distinct. | No claim that all versions are corrected. |
| A replacement article explicitly supersedes an earlier release. | Preserve both manifestations and the evidenced supersession relation; inspect the revisions independently. | Whether the intellectual work is unchanged remains an evidence-dependent judgment. |
| A preprint and a journal release are explicitly identified as the same contribution. | Link manifestations to evidenced versions of one work; retain both releases. | No automatic claim equivalence or review inference. |
| A conference extension adds substantial new contributions. | Record a related-work assertion; whether it is a new work or version remains undecided without adequate evidence. | A title or venue alone is insufficient. |

Open questions: the policy maintainer and receiving reviewers must decide whether these boundaries and relations are suitable and how contested work/version identity is adjudicated. Independent review at the exact revision and acceptance are pending. This exercise contains no real-corpus or scientific validation.
