# Fictional coverage revision exercise (PAPER-18.01)

This draft builds on the proposed [bounded denominator](../scope/coverage-denominator.md) and screening contract. It compares two independently reconciled synthetic batches; it is not research acceptance or a real completeness claim. The separate [fictional fixtures](../../tests/fixtures/paper-18.01) describe an imaginary forum.

Run `python3 scripts/coverage_revisions.py tests/fixtures/paper-18.01/v1.json tests/fixtures/paper-18.01/v2.json` and `python3 -m unittest discover -s tests -p test_coverage_revisions.py -v`. Each input must pass the predecessor's source, roster, screening, and fingerprint checks. A scope content change requires a new version; unchanged scope retains its version. The comparison reports scope change separately from candidate membership change, including additions and removals even when counts are equal. Changed observed counts alone do not change the denominator. A scope change without membership change is also distinct. The report keeps the global denominator unknown and does not calculate a cross-version percentage.

The fixture does not establish source rights, an actual query, screening decisions, dimensional coverage for a real cohort, or a dated independent research acceptance receipt. Those remain open under #143 and its prerequisites. No reporting deployment or real metrics are changed.
