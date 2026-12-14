# Repository, thesis and report metadata proposal

Status: **draft**, for [PAPER-02.06](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/17). This proposal builds on the unaccepted inclusion criteria in PR #197. It does not admit records, authorize source use or publication, or establish a harvesting service. All examples below are fictional; no institutional records or files were consulted.

## Classification and provenance

Classify the research object from evidence about the object, not the repository that stores it. A thesis or dissertation remains a thesis when archived; a lab report remains a technical report even without a DOI. A monograph is a distinct book-length work, not automatically a thesis or journal article. Mark the kind **unknown** when evidence is insufficient. Distinguish the intellectual work, its revision, and each manifestation (for example, a deposited author manuscript, a thesis PDF, or a formally published article). A repository copy alone does not turn a manuscript into a formal publication. Record a proposed relationship with evidence and confidence; shared authors or a similar title alone do not prove identity. Do not merge records merely because titles resemble each other.

For each candidate, the proposed metadata is: local candidate ID; work type and basis; title and creators as observed; institution or lab as asserted, with its role; revision and manifestation type; source record locator and access date; identifier, identifier type and scope when known; release date and precision or explicit unknown; relation to another manifestation and its evidence; availability and embargo details when supported; metadata terms and evidence; and disposition, reason and reconsideration trigger under the draft inclusion criteria. Each assertion needs its own source and observation date. A persistent identifier is useful for a particular work, version or record only when its scope is established; absence of a DOI is not a rejection, and a URL alone is not a guarantee of persistence.

## Access and terms boundary

Treat public metadata, an accessible file and permission to reuse either as separate facts. Record the observed metadata terms and their source, or `unknown` if absent; do not infer a license from accessibility or a repository's name. Record embargo start/end and availability only when evidenced, preserving uncertain dates as unknown. An embargoed, restricted, unavailable or uncertain file is not copied into the public index; do not infer its contents, bypass access controls, or substitute a private copy. A metadata proposal is not permission to publish a record or file. Source-specific rights and receiving decisions remain separate gates.

## Fictional verification fixtures

The preparer applied the proposed classification and fields to these constructed inputs; this is a design exercise, not an observation of a real repository.

| Fixture | Input | Observed proposal output | Remaining uncertainty |
| --- | --- | --- | --- |
| Archived dissertation and later article | A fictional repository describes a doctoral dissertation with a restricted file; a later journal article explicitly cites it as its basis. | Work A: `dissertation`; manifestation: `archived thesis`; file: `restricted`, no copy. Work B: `journal article`; relation: `derived from A`, supported by the fictional citation. Keep both identities and publication manifestations separate. | Exact reuse terms and whether all content is shared are unknown. |
| Lab report | Fictional lab metadata calls an object a technical report, gives no DOI, and says “circa 2020” without a release day. | `technical report`; DOI: `unknown`; release date: `circa 2020` with year-level uncertainty; disposition: `undecided` until content and relevance can be assessed. | No identifier or exact release date may be invented. |
| Monograph | A fictional catalogue calls a book-length research work a monograph; its repository provides metadata only. | `monograph`; manifestation: `metadata record`; file availability and reuse terms: `unknown`. | Its relevance and rights require separate evidence. |
| Author manuscript | A fictional deposit calls a revision an author manuscript and separately links a later publisher version. | `author manuscript` and `publisher version` are separate manifestations; record only the asserted link and its fixture evidence. | The relationship does not prove identical text or reuse rights. |

## Unresolved work

The examples demonstrate proposed handling only. Actual institutional provenance comparison, metadata terms, embargo status, source-specific rights, and receiving-owner acceptance have not been established. Independent review must identify the exact revision and assess the boundary and results; the upstream admission criteria and its own prerequisite remain drafts. Revisit this proposal after #197 is accepted and recheck any changed assumptions. No real-source verification or acceptance is claimed here.
