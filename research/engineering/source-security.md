# Bounded source-handling and trust-boundary readback

**PAPER-19.03 · 2026-12-08 · Partial evidence; acceptance pending**

This note advances [#153](https://github.com/Pick-Your-AI/pick-your-ai-papers/issues/153) for the ordinary local scholarly metadata validator at main `67a50c68b94cfbac24d6cbc8f500a2c9a26aa820` (with offline adversarial tests observed through `eebfd88bc39a6dde02ad159cb4769c933fdcc6c0`, and `PAPER-19.03` receipt registration and schema added in PR [#268](https://github.com/Pick-Your-AI/pick-your-ai-papers/pull/268)). It documents inspected controls, benign observations, and offline adversarial regression results; independent human acceptance remains pending at `evidence/work-packages/PAPER-19.03.json` under `schemas/work-package-19.03.schema.json`.

## Scope and assumptions

The caller's boundary is a reviewed local checkout, trusted validator code/authored schemas, and untrusted ordinary metadata values/files. The operator chooses `--root`; metadata does not choose it. No hosted ingestion service, network acquisition adapter, PDF/archive parser, external repository execution, credential access, or model/agent reader is evaluated here. The manual Pullfrog workflow is separate from the normal offline validator; no hosted adoption or consumer behavior is inferred. See [SECURITY.md](../../SECURITY.md), [research method](../../docs/RESEARCH_METHOD.md) and [publication-rights policy](../../docs/PUBLICATION_RIGHTS.md).

Untrusted contributors may propose file content; this analysis does not assume they can replace the reviewed validator, schemas or CI configuration. Those are a separate code-review boundary. A clean, controlled checkout and a process without unnecessary secrets remain operating preconditions, not properties established by metadata validation.

## System model and concrete boundaries

```mermaid
flowchart LR
  A["Untrusted metadata files"] --> B["Local text and JSON reader"]
  B --> C["Schema and policy checks"]
  D["Reviewed code and schemas"] --> C
  C --> E["Local JSON result"]
  E --> F["Separate review and consumers"]
```

Arrows describe local data and review handoff, not network calls or automatic publication.

| Entry/boundary | Inspected behavior and evidence | Limit |
| --- | --- | --- |
| Operator arguments → local file selection | [`main`](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/scripts/validate_research.py#L845) accepts `--root` and `--publication`; `validate` uses the fixed `SCHEMA_FILES` mapping plus local `catalog/proposals/*.json`. | A caller-supplied checkout/root is not an untrusted URL upload. This is not a filesystem sandbox. |
| Material files → decoded data | [`material_errors`](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/scripts/validate_research.py#L339) reports disallowed material paths, symlinks, non-JSON/Markdown suffixes, decoding errors and selected restricted keys/patterns. [`load_json`](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/scripts/validate_research.py#L95) reads UTF-8 and parses JSON with duplicate-key/non-JSON-constant rejection. | Reporting a material error is not proof that no subsequent registered-path read occurs. The code reads local files; it does not provide OS isolation, universal secret detection or a general file-size/parse-resource budget. |
| Parsed strings/objects → finite schema checks | [`schema_keywords`](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/scripts/validate_research.py#L115) checks the authored schema vocabulary; [`schema_errors`](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/scripts/validate_research.py#L171) compares types, fields, enums, lengths, patterns and formats. `$ref` is outside this finite vocabulary; remote schemas are not resolved. Strings are compared/scanned, not dispatched as commands or templates. | This is not a general JSON Schema engine or a semantic detector of instructions addressed to an AI. Valid free text still needs safe treatment by any later reader/renderer. |
| Locator text → syntax checks | [`public_url`](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/scripts/validate_research.py#L50) uses URL/IP parsing and string checks. No HTTP client or DNS lookup is present in this function. | URL shape does not establish reachability, source truth, access rights or safety of a future fetch. No unknown URL was fetched for this note. |
| Local results → review/publication decisions | [`validate`](https://github.com/Pick-Your-AI/pick-your-ai-papers/blob/67a50c68b94cfbac24d6cbc8f500a2c9a26aa820/scripts/validate_research.py#L389) rejects unregistered JSON, checks relationships and content-bound evidence/review records, then returns errors/statistics; `main` emits JSON and an exit code. | A structural pass cannot authenticate a reviewer, establish scholarly truth or authorize publication. The ordinary validator does not itself publish or rewrite the input. |

The relevant implementation uses standard-library data parsing; no PDF renderer, archive extractor, model runner, dynamic expression evaluator, subprocess launcher or source-URL fetcher was found in this module. CI in [ci.yml](../../.github/workflows/ci.yml) runs local checks with read-only repository permissions. CI still executes the checked-out code: this note is not a review of arbitrary code changes or other workflows.

## Assets and limited risk model

The assets are metadata/evidence integrity, local input/schema integrity, workstation confidentiality and validation availability. Priority below means follow-up attention under the stated local workflow, **not an observed exploitable finding**. No remote attacker or live-service exposure was demonstrated.

| ID / possible failure path | Existing control | Residual boundary and handling | Likelihood / impact / priority in this scope |
| --- | --- | --- | --- |
| TM-001: an ordinary text field is mistaken for an instruction or an accepted claim by a later reader | Local parser/schema comparisons keep strings as data; review and publication checks are separate. | Preserve that separation in human/agent consumers. No malicious-instruction rejection or hosted reader behavior was tested. | Medium: free text is expected / medium integrity impact / medium review priority. |
| TM-002: a valid-looking source locator is treated as permission to retrieve or execute content | The current URL path parses only; material admission is restricted. | Keep acquisition and document processing in separately reviewed consumers. Do not execute downloaded repositories, PDFs or archive contents through this validation workflow. | Low in the inspected offline path / potentially high outside it / low current priority, reassess before adding a consumer. |
| TM-003: unrelated/restricted material or a changed trusted checkout invalidates assumptions | Material diagnostics, fixed JSON registration and finite authored schemas narrow intake. | Keep scripts/schemas/workflows under code review; do not treat validation errors as confinement or complete credential screening. Retain private material outside public intake. | Medium for ordinary contribution mistakes / medium integrity/confidentiality impact / medium review priority. |
| TM-004: parser/resource behavior is overclaimed from small fixtures | Schema limits and ordinary malformed-value diagnostics exist. | File-byte/depth/time budgets and behavior for large or adversarial inputs were not measured. A future automated reader needs its own bounded-processing review. | Low under small operator-reviewed input assumption / medium local availability impact / low current priority. |

High/critical conclusions would require capabilities or exposure not established here. The strongest uncertainty is a future consumer that fetches, renders or acts on text, or a workflow running modified validator code with sensitive permissions. These remain separate assessment scopes, not inferred protections or new implementation requirements in this contribution.

## Benign observations on the actual entry point

Eight anonymous fixtures were created only in disposable directories. They contained a single synthetic source, ordinary Unicode/punctuation text, a reserved `.invalid` locator that was never fetched, empty research/review collections and explicitly synthetic inspection metadata. No scholarly assertions, real identities, credentials, instruction payloads, traversal inputs, PDFs or archives were supplied.

| Scenario | Actual result |
| --- | --- |
| Ordinary source text and ordinary Markdown | `validate_research.main(["--root", temporary_root])` returns exit 1 solely because there are no scholarly records: the existing readiness guard remains intact. Source text is accepted as structured data; this is **not** a passing corpus or acceptance receipt. |
| Six routine source-shape/value errors | Numeric publisher, undeclared role, impossible calendar date, extra ordinary field, non-URL citation label and object instead of source array each produce the specific expected field diagnostic and exit 1. |
| Extra harmless JSON file outside the registered intake | Exit 1 with the expected unregistered-artifact diagnostic. No work-package receipt path was used. |
| Existing repository control | The same in-process CLI entry point on this checkout returns exit 0 in research mode. This checks the ordinary existing corpus, not new source truth or publication eligibility. |

For all nine executions, monitored `socket.getaddrinfo`, `socket.create_connection`, `socket.socket.connect`, `subprocess.Popen`, `os.system`, `builtins.eval` and `builtins.exec` calls were zero. Input and schema bytes were identical before/after. Guards were installed after importing the trusted validator; fixture setup and trusted Python execution are not claims of executing source text. These monitored APIs are **not** a system-call sandbox or a proof over all inputs. No private credential store was tested.

The initial empty-catalog control correctly failed the existing readiness guard; it was recorded as such rather than populated with invented scholarly records to manufacture a pass. Local probe receipts remain outside public intake.

## Adversarial regression tests (`PAPER-19.03.T3`)

Offline adversarial regression coverage lives in [`tests/test_paper_19_03_source_security.py`](../../tests/test_paper_19_03_source_security.py). During each invoked `validate_research.validate`, `validate_research.main`, `validate_plan.load_bundle`, and `validate_plan.validate_bundle` call inside disposable temporary copies, `selected_api_guards` monkeypatches eight selected Python APIs (`socket.create_connection`, `socket.getaddrinfo`, `socket.socket.connect`, `urllib.request.urlopen`, `subprocess.Popen`, `os.system`, `builtins.eval`, and `builtins.exec`) to fail immediately if invoked. Module import (`_load_module`), stdlib `glob` warm-up (`setUpClass`), and test fixture creation occur outside those guards; patching selected Python APIs does not monitor C extensions or establish general OS network, filesystem, or process isolation.

| Adversarial class | Verified offline result |
| --- | --- |
| Clean baseline CLI (`validate_research.main`) | Passes (`status: passed`, exit `0`) with zero trapped selected-API calls. |
| Credential-bearing & non-public URLs (`user:pass@`, empty `@`, `?token=`, `?x-amz-credential=`, `http://`, `file://`, loopback/link-local/hex IPs) | Rejected by `public_url` / `schema_errors` / `material_errors` with field-level diagnostics and zero trapped selected-API calls. |
| Secret token patterns in `research/` Markdown (`ghp_...`) | Rejected by `material_errors` (`credential-like material is forbidden`) without echoing the token value. |
| Validator path/symlink rejection diagnostics (`../`, `/etc/passwd`, `private/`, `.pdf`, symlinks inside material roots, and planning deliverable traversal) | Emits validator rejection diagnostics (`unsafe upstream repository path`, `unsafe deliverable path`, `private/raw material path is forbidden`, `raw/binary/unregistered material format is forbidden`, and `symlinks are forbidden`; symlink test skips if symlink creation is unsupported in the host environment). These are validator path-rejection checks, not OS filesystem confinement. |
| Unexpected instruction keys, forbidden keys (`credentials`), unregistered JSON artifacts, duplicate JSON keys, remote `$ref` schema assertions, and prompt-injection text inside `work.title` | Schema/registry rejections fail closed. When left `withheld`, prompt-injection text emits `publication gate rejects a withheld proposal`, `publication requires independent editorial acceptance`, and `publication rights remain unresolved` with `eligible_records=0` / `published_records=0`; when mutated to claim `published`/`accepted`/`reviewed_for_requested_uses` without supporting evidence, `validate` rejects it via `editorial acceptance requires independent accepted review`, `publication requires independent editorial acceptance`, `publication permission missing/conflicting for`, and `published status lacks an exact-byte publication receipt`, with zero trapped selected-API calls. |

## Safe handling and remaining acceptance

Continue using reviewed local code/schemas, permitted metadata/links, field-level provenance and the existing rights/review process. Keep fetched prose as data; do not execute or obey it. Do not promote a syntax check, checksum, source accessibility or model-generated text to permission, review acceptance or scientific support. Keep source acquisition, active-content rendering, secret handling and agent consumption outside this validator unless separately authorized and reviewed.

Focus further review on `scripts/validate_research.py` (file reads, finite parser and diagnostics), `schemas/` (trusted assertion vocabulary), `SECURITY.md` (permitted material/private reporting), and the actual future consumer/workflow (if any). Questions still open include future ingestion exposure, resource limits, filesystem isolation and which consumers will read external text; none is assumed deployed.

This update leaves `Partial evidence; acceptance pending` intact and records observed offline validation and adversarial test results in `evidence/work-packages/PAPER-19.03.json` under the pending-review contract `schemas/work-package-19.03.schema.json` (where `independent_review.status` remains `"pending"` and `reviewer` remains `null`). Current hosted checks, native assignment/owner disposition, broader empirical work and an independent reviewer receipt at the exact revision remain separate gates. No reviewer acceptance, Project update, scholarly promotion or operating-service claim is introduced.

### Acceptance handoff for PAPER-19.03 (2026-12-12)

The earlier fixture observations apply to `67a50c68b94cfbac24d6cbc8f500a2c9a26aa820`.
The earlier fixture note gives no regression-suite total for its own runs.
PR #182 reports 139 passing tests under Python 3.12.
The later [adversarial regression tests](#adversarial-regression-tests-paper-1903t3)
(#260) guard selected Python APIs only; they are not a fixture receipt and do
not change the open items below.

- **Pending observation receipt.** `evidence/work-packages/PAPER-19.03.json`
  records the dated offline validation and adversarial regression results
  bound to this deliverable's SHA256 under `schemas/work-package-19.03.schema.json`,
  with `independent_review.status` fixed to `"pending"` until an independent
  reviewer records their disposition. See the
  [work-package receipt rules](../../evidence/README.md#pending-work-package-observation-receipts).
- **Offline checks.** At `ee46ebf0ee11bef73a4eb12e5817d39cd0504cea`, Python 3.12.3 passed
  `scripts/validate_plan.py`, `scripts/validate_research.py`,
  `scripts/render_docs.py --check`, and `scripts/build_project_spec.py --check`.
  The research run checked four existing records. Its
  `strace -f -qq -e trace=%network,%process` output and the `python3 -B -S`
  replay each recorded zero `%network` events and zero `%process` events after
  the interpreter's initial `execve` and before its final `exit_group`. The
  cleared-environment replay with site initialization enabled recorded two
  failed local name-service socket connection attempts.
  The full regression suite, behavior with source-supplied instructions, and the
  credential-access boundary remain unverified at this revision.
- **Fixture verification still open.** Use a disposable directory with egress
  disabled and an environment free of credentials. Use inert text markers and
  synthetic allow/deny cases for URL and path policy. Check that text stays
  data, rejected inputs produce the expected diagnostics, material reads stay
  within approved fixture files, and the validator attempts zero network
  requests or child-process launches. Record the exact revision, commands,
  observations, failures, and limits.
- **Acceptance still pending.** The validator owner needs to review an
  exact-path receipt schema and registration. A dated independent review
  must bind the receipt to the exact note revision and identify the reviewer,
  checked criteria, results, limitations, and disposition. Record maintainer
  ownership and verify required hosted checks on the candidate revision.
  Keep #153 open until each criterion passes or has a reviewed scope change,
  and until applicable rights and receiving-owner gates pass.
