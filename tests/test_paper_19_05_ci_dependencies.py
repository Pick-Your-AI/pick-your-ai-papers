"""Offline regression tests for PAPER-19.05 CI and dependency boundaries.

The workflow checks below use stdlib-only line and indentation helpers rather
than a full third-party YAML parser or hosted GitHub Actions policy engine.
The network check patches selected Python socket/URL entry points rather than
providing OS-level network isolation.
"""

import importlib.util
import re
import socket
import sys
import unittest
import urllib.request
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
DOC_PATH = ROOT / "research/engineering/ci-dependencies.md"
CI_WORKFLOW = ROOT / ".github/workflows/ci.yml"
RECONCILE_WORKFLOW = ROOT / ".github/workflows/reconcile-native-relations.yml"
PULLFROG_WORKFLOW = ROOT / ".github/workflows/pullfrog.yml"

SPEC = importlib.util.spec_from_file_location("validate_research", ROOT / "scripts/validate_research.py")
research_validator = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules["validate_research"] = research_validator
SPEC.loader.exec_module(research_validator)

PLAN_SPEC = importlib.util.spec_from_file_location("validate_plan", ROOT / "scripts/validate_plan.py")
plan_validator = importlib.util.module_from_spec(PLAN_SPEC)
assert PLAN_SPEC.loader is not None
PLAN_SPEC.loader.exec_module(plan_validator)

APPROVED_CI_ACTIONS = ("actions/checkout", "actions/setup-python")
PINNED_USES_RE = re.compile(r"^([A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+)@([0-9a-f]{40})$")
USES_LINE_RE = re.compile(r"^\s*(?:-\s+)?uses:\s*(.+?)\s*$")
JOB_KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(?:#.*)?$")
PERMISSIONS_LINE_RE = re.compile(r"^\s*(?:-\s+)?permissions:\s*(.*)$")
PERMISSION_KV_RE = re.compile(r"^([A-Za-z0-9_-]+)\s*:\s*([A-Za-z0-9_-]+)\s*$")
REL_LINK_RE = re.compile(r"\[[^\]]+\]\((?!https?://|#)([^)#\s]+)")


def _strip_inline_comment_and_quotes(raw: str) -> str:
    value = raw.strip()
    if not value:
        return ""
    if value[0] in ("'", '"'):
        quote = value[0]
        end = value.find(quote, 1)
        if end != -1:
            return value[1:end].strip()
        return value[1:].strip()
    value = re.sub(r"\s+#.*$", "", value).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1].strip()
    return value


def extract_uses_specs(workflow_text: str) -> list[str]:
    """Extract normalized action targets from ``uses:`` and ``- uses:`` lines."""
    specs: list[str] = []
    for line in workflow_text.splitlines():
        stripped = line.lstrip()
        if not stripped or stripped.startswith("#"):
            continue
        match = USES_LINE_RE.match(line)
        if not match:
            continue
        spec = _strip_inline_comment_and_quotes(match.group(1))
        if spec:
            specs.append(spec)
    return specs


def _parse_inline_permissions(raw_value: str) -> list[str]:
    cleaned = _strip_inline_comment_and_quotes(raw_value)
    if not cleaned:
        return []
    if cleaned == "{}":
        return ["{}"]
    if cleaned.startswith("{") and cleaned.endswith("}"):
        inner = cleaned[1:-1].strip()
        if not inner:
            return ["{}"]
        entries: list[str] = []
        for part in inner.split(","):
            item = part.strip()
            kv = PERMISSION_KV_RE.match(item)
            entries.append(f"{kv.group(1)}: {kv.group(2)}" if kv else item)
        return entries
    return [cleaned]


def extract_permission_entries(workflow_text: str) -> list[tuple[str, str]]:
    """Extract ``(scope_context, entry)`` pairs from top-level and job-level permissions."""
    entries: list[tuple[str, str]] = []
    in_jobs = False
    job_indent: int | None = None
    current_job: str | None = None
    perm_block_indent: int | None = None
    perm_context = "top-level"

    for line in workflow_text.splitlines():
        stripped = line.lstrip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(stripped)

        if perm_block_indent is not None:
            if indent > perm_block_indent:
                kv = PERMISSION_KV_RE.match(_strip_inline_comment_and_quotes(stripped))
                entries.append((perm_context, f"{kv.group(1)}: {kv.group(2)}" if kv else stripped))
                continue
            perm_block_indent = None

        if indent == 0:
            in_jobs = False
            job_indent = None
            current_job = None
            if stripped.startswith("jobs:"):
                in_jobs = True
                continue
        elif in_jobs:
            if job_indent is None:
                job_indent = indent
            if indent == job_indent:
                job_match = JOB_KEY_RE.match(stripped)
                if job_match:
                    current_job = f"job:{job_match.group(1)}"
                    continue

        perm_match = PERMISSIONS_LINE_RE.match(line)
        if perm_match:
            context = "top-level" if indent == 0 else (current_job or "job")
            raw_value = re.sub(r"\s+#.*$", "", perm_match.group(1)).strip()
            if raw_value:
                for entry in _parse_inline_permissions(raw_value):
                    entries.append((context, entry))
            else:
                perm_block_indent = indent
                perm_context = context

    return entries


def check_read_only_ci_workflow(workflow_text: str) -> list[str]:
    """Verify read-only top/job permissions, SHA-pinned approved actions, and no secrets."""
    errors: list[str] = []
    perm_entries = extract_permission_entries(workflow_text)
    top_entries = [entry for ctx, entry in perm_entries if ctx == "top-level"]

    if not top_entries:
        errors.append("missing top-level permissions block")

    for ctx, entry in perm_entries:
        if entry == "write-all":
            errors.append(f"{ctx}: forbidden write-all permission")
            continue
        if entry == "{}":
            continue
        kv = PERMISSION_KV_RE.match(entry)
        if not kv:
            errors.append(f"{ctx}: unsupported or non-read-only permission {entry!r}")
            continue
        scope, access = kv.group(1), kv.group(2)
        if access == "write":
            errors.append(f"{ctx}: forbidden write permission {scope}: {access}")
        elif access not in ("read", "none"):
            errors.append(f"{ctx}: unsupported permission level {scope}: {access}")
        elif ctx == "top-level" and entry != "contents: read":
            errors.append(f"top-level: expected contents: read or {{}}, found {entry!r}")

    uses_specs = extract_uses_specs(workflow_text)
    if not uses_specs:
        errors.append("no uses: action steps found")
    for spec in uses_specs:
        match = PINNED_USES_RE.match(spec)
        if not match:
            errors.append(f"action ref must be pinned to a 40-hex commit SHA: {spec!r}")
            continue
        if match.group(1) not in APPROVED_CI_ACTIONS:
            errors.append(f"unapproved CI action: {match.group(1)!r}")

    for lineno, line in enumerate(workflow_text.splitlines(), 1):
        stripped = line.lstrip()
        if stripped.startswith("#"):
            continue
        code_part = re.sub(r"\s+#.*$", "", line)
        if "secrets." in code_part:
            errors.append(f"line {lineno}: unexpected secrets. reference in contributor CI")

    if not re.search(r"^\s*persist-credentials:\s*false(?:\s+#.*)?\s*$", workflow_text, re.M):
        errors.append("missing persist-credentials: false")

    return errors


class Paper1905CIDependenciesTests(unittest.TestCase):
    def test_ci_dependencies_note_preserves_pending_acceptance_and_links_resolve(self):
        self.assertTrue(DOC_PATH.is_file(), "research/engineering/ci-dependencies.md must exist")
        text = DOC_PATH.read_text(encoding="utf-8")
        self.assertIn("PAPER-19.05", text)
        self.assertIn("Partial evidence; acceptance pending", text)
        self.assertIn("evidence/work-packages/PAPER-19.05.json` remains absent", text)
        self.assertIn("must never be reported as a hosted CI pass", text)
        self.assertFalse((ROOT / "evidence/work-packages/PAPER-19.05.json").exists())

        for target in REL_LINK_RE.findall(text):
            resolved = (DOC_PATH.parent / target).resolve()
            self.assertTrue(resolved.exists(), f"Broken relative link in ci-dependencies.md: {target}")

    def test_ci_workflow_is_least_privilege_and_sha_pinned(self):
        ci_text = CI_WORKFLOW.read_text(encoding="utf-8")
        self.assertEqual(check_read_only_ci_workflow(ci_text), [])
        self.assertNotIn("pip install", ci_text)
        self.assertIn("python-version: '3.12'", ci_text)

        uses_specs = extract_uses_specs(ci_text)
        self.assertGreaterEqual(len(uses_specs), 2)

        for required_cmd in (
            "python3 scripts/validate_plan.py",
            "python3 scripts/validate_research.py",
            "python3 scripts/render_docs.py --check",
            "python3 scripts/build_project_spec.py --check",
            "python3 -m unittest discover -s tests -v",
        ):
            self.assertIn(required_cmd, ci_text)

    def test_benign_local_workflow_fixtures_cover_job_permissions_and_step_forms(self):
        benign_workflow = """
name: Benign fixture
on: pull_request
permissions:
  contents: read
jobs:
  verify:
    runs-on: ubuntu-24.04
    permissions: { contents: read }
    steps:
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262
        with:
          persist-credentials: false
      - uses: "actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065" # pinned
"""
        self.assertEqual(check_read_only_ci_workflow(benign_workflow), [])

        escalated_flow = benign_workflow.replace(
            "permissions: { contents: read }",
            "permissions: { contents: write }",
        )
        self.assertTrue(any("job:verify" in err and "contents: write" in err for err in check_read_only_ci_workflow(escalated_flow)))

        escalated_block = benign_workflow.replace(
            "permissions: { contents: read }",
            "permissions:\n      packages: write",
        )
        self.assertTrue(any("job:verify" in err and "packages: write" in err for err in check_read_only_ci_workflow(escalated_block)))

        escalated_scalar = benign_workflow.replace(
            "permissions: { contents: read }",
            "permissions: write-all",
        )
        self.assertTrue(any("write-all" in err for err in check_read_only_ci_workflow(escalated_scalar)))

        floating_list_item = benign_workflow.replace(
            "- uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262",
            "- uses: actions/checkout@v4",
        )
        self.assertTrue(any("actions/checkout@v4" in err for err in check_read_only_ci_workflow(floating_list_item)))

        quoted_tag = benign_workflow.replace(
            'uses: "actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065"',
            'uses: "actions/setup-python@v5"',
        )
        self.assertTrue(any("actions/setup-python@v5" in err for err in check_read_only_ci_workflow(quoted_tag)))

        docker_step = benign_workflow + "      - uses: docker://alpine:3.20\n"
        self.assertTrue(any("docker://alpine:3.20" in err for err in check_read_only_ci_workflow(docker_step)))

        local_ref_step = benign_workflow + "      - uses: ./local-action\n"
        self.assertTrue(any("./local-action" in err for err in check_read_only_ci_workflow(local_ref_step)))

        missing_top_perms = benign_workflow.replace("permissions:\n  contents: read\n", "")
        self.assertTrue(any("missing top-level permissions" in err for err in check_read_only_ci_workflow(missing_top_perms)))

    def test_privileged_workflows_are_separated_from_contributor_ci(self):
        reconcile_text = RECONCILE_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn(("top-level", "{}"), extract_permission_entries(reconcile_text))
        self.assertIn("persist-credentials: false", reconcile_text)
        self.assertIn("github.event.repository.fork == false", reconcile_text)

        pullfrog_text = PULLFROG_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("on:\n  workflow_dispatch:", pullfrog_text)
        self.assertNotIn("pull_request_target", pullfrog_text)

    def test_repo_has_no_third_party_manifests_and_validators_run_offline(self):
        for manifest in ("requirements.txt", "pyproject.toml", "setup.py", "Pipfile", "package.json"):
            self.assertFalse((ROOT / manifest).exists(), f"Unexpected external dependency manifest: {manifest}")

        def _forbid_network(*_args, **_kwargs):
            raise AssertionError("Validation must not open network connections")

        with (
            patch.object(socket, "create_connection", side_effect=_forbid_network),
            patch.object(socket, "getaddrinfo", side_effect=_forbid_network),
            patch.object(socket.socket, "connect", side_effect=_forbid_network),
            patch.object(urllib.request, "urlopen", side_effect=_forbid_network),
        ):
            research_errors, stats = research_validator.validate(ROOT)
            self.assertEqual(research_errors, [], research_errors)
            self.assertGreater(stats["records"], 0)
            plan_errors = plan_validator.validate(ROOT)
            self.assertEqual(plan_errors, [], plan_errors)
            counts = plan_validator.count_backlog(plan_validator.load_bundle(ROOT)["backlog"])
            self.assertGreater(counts["work_packages"], 0)


if __name__ == "__main__":
    unittest.main()
