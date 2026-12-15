"""Offline regression tests for PAPER-19.05 CI and dependency boundaries."""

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

SHA_USES_RE = re.compile(r"^\s*uses:\s*([A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+)@([0-9a-f]{40})(?:\s|$)")
ANY_USES_RE = re.compile(r"^\s*uses:\s*(\S+)")
REL_LINK_RE = re.compile(r"\[[^\]]+\]\((?!https?://|#)([^)#\s]+)")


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
        self.assertIn("permissions:\n  contents: read", ci_text)
        self.assertNotIn("write-all", ci_text)
        self.assertNotIn("issues: write", ci_text)
        self.assertNotIn("pull-requests: write", ci_text)
        self.assertNotIn("id-token: write", ci_text)
        self.assertNotIn("secrets.", ci_text)
        self.assertNotIn("pip install", ci_text)
        self.assertIn("persist-credentials: false", ci_text)
        self.assertIn("python-version: '3.12'", ci_text)

        uses_lines = [line for line in ci_text.splitlines() if ANY_USES_RE.match(line)]
        self.assertGreaterEqual(len(uses_lines), 2)
        for line in uses_lines:
            match = SHA_USES_RE.match(line)
            self.assertIsNotNone(match, f"ci.yml action must be pinned to a 40-hex commit SHA: {line!r}")
            self.assertIn(match.group(1), ("actions/checkout", "actions/setup-python"))

        for required_cmd in (
            "python3 scripts/validate_plan.py",
            "python3 scripts/validate_research.py",
            "python3 scripts/render_docs.py --check",
            "python3 scripts/build_project_spec.py --check",
            "python3 -m unittest discover -s tests -v",
        ):
            self.assertIn(required_cmd, ci_text)

    def test_privileged_workflows_are_separated_from_contributor_ci(self):
        reconcile_text = RECONCILE_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("permissions: {}", reconcile_text)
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
