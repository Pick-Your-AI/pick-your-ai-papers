# Synthetic work-package receipts

These fixtures use fictional observations, dates, hashes and identities to exercise the work-package receipt formats. Fixed package, issue and deliverable keys exercise receipt routing. Tests stage synthetic deliverables in temporary directories. No reviewer, signature verification, successful run, scientific result or acceptance is asserted; the `accepted` disposition in the PAPER-19.01 packet is a synthetic test value. These files are outside material intake and must never be promoted to `evidence/`.

## PAPER-19.01 repository foundation

The [proposed receipt contract](PAPER-19.01/receipt.schema.json) records the reviewed commit identifier and the SHA-256 of the foundation note. Each repository and Project readback reference records its source URL, observation time and SHA-256 of the saved JSON. The readback digest uses compact UTF-8 JSON with sorted keys, as defined by the research validator. The checked criteria link to the recorded foundation scope, the missing-readback boundary test, the verification results and the independent review. The dated review records the reviewer, scope, disposition and `reviewed_commit`; the schema requires that commit to be a 40-character lowercase hexadecimal Git object ID, and the focused fixture check requires it to equal `deliverable.commit`. This exact-value binding is synthetic and offline: it does not prove the object exists, that the reviewed bytes match it, that a real independent review occurred, or that acceptance or live readback happened. The receipt includes failures and limitations.

The [fictional packet](PAPER-19.01/packet.json) uses mock responses and a test review disposition. The fixture schema has a test-only ID and pins the fictional repository `example-foundation/papers-fixture`, owner `example-foundation` and Project `42`. The checker validates the receipt shape, hashes the staged Markdown and saved responses, and compares the saved identities to the schema-validated references. The complete packet passes. Removing the saved Project response fails even when its reference and the local note are present. Substituting a different Project also fails with a matching response digest, including when the receipt is changed to name that Project.

Run from the repository root with Python 3.12.

```bash
python3 -m unittest discover -s tests -p 'test_repository_foundation_receipt.py' -v
```

The commit identifier, source URLs and dates are checked for format. A real `evidence/work-packages/PAPER-19.01.json` requires a reviewed validation registration, verification of the deliverable bytes at the recorded Git revision, current authenticated readbacks and a dated independent disposition. The saved repository evidence should cover the default branch, governance files, issue identities and native relationships, team access and effective review rules. The saved Project evidence should cover the approved Project's identity, fields, views, membership and access. Record failed or unavailable observations explicitly so each claimed outcome can be checked against its source.
