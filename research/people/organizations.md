# Draft organizational identity contract

This proposal is stacked on the unaccepted work-identity proposal in #201. It is a fictional boundary exercise, not a source-backed registry of real organizations, an accepted research result, or permission to publish real records. The fixture uses invented entities and source snapshots; country codes AA and BB are fictional placeholders.

## Boundaries and provenance

An institution, department, laboratory, company and consortium are distinct entity kinds. Give each an opaque stable identifier; a name, host, country, or identifier from a source alone does not establish equivalence. Store each observed name and source-scoped alias with its issuer, exact value, source snapshot and observation date. Keep conflicting or ambiguous assertions and their provenance; do not silently retarget an alias. Matching names or alias values across issuers do not establish identity.

Represent host affiliations as sourced assertions with explicit effective dates and unknown boundaries, distinct from the date a source was observed. Do not treat an undated observation as current or infer continuous affiliation. A rename preserves the entity and earlier names only when the source supports the link. Record a move as separate dated hosting assertions, retaining the former host. A merger, closure or predecessor relation requires its own dated, sourced assertion and a reviewed decision; it must not erase predecessor identities or imply a merger from similar names. Unsupported boundaries and relationships remain unresolved.

## Fictional exercise and limits

The [fixture](../../tests/fixtures/paper-04-03/organizations.json) asserts that one lab changes name and moves from host A to host B, with dated source snapshots. A different similarly named lab in another fictional country remains distinct, with an unknown host. Alias values coincide across two fictional issuers and remain separately scoped. The [checks](../../tests/test_organization_fixture.py) verify these declared facts and retain the unknown end date; they do not prove real-world identity or validate a production resolver. They do not exercise an actual merger or closure. The proposed handling of those cases remains to be reviewed against accepted prerequisites and rights-cleared evidence.

Independent exact-head review, prerequisite acceptance, real source and rights decisions, and a receiving-owner decision remain open. No synthetic test or receipt accepts those gates.
