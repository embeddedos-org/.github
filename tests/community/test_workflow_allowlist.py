from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "check_workflow_allowlist", ROOT / "scripts" / "check_workflow_allowlist.py"
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

POLICY_PATH = ROOT / "governance" / "workflows.json"


def write_policy(directory: Path, policy: dict) -> Path:
    path = directory / "workflows.json"
    path.write_text(json.dumps(policy), encoding="utf-8")
    return path


def make_workflows(directory: Path, names: list[str]) -> Path:
    wf = directory / ".github" / "workflows"
    wf.mkdir(parents=True)
    for name in names:
        (wf / name).write_text("on: push\n", encoding="utf-8")
    return wf


class WorkflowAllowlistTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.policy = {
            "allowed": {"ci.yml": "checks", "release.yml": "releases"},
            "exceptions": {"special": {"extra.yml": "reusable workflow"}},
        }

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_repository_policy_file_is_valid(self) -> None:
        policy = MODULE.load_policy(POLICY_PATH)
        self.assertIn("ci.yml", policy["allowed"])
        self.assertLessEqual(len(policy["allowed"]), 7)

    def test_this_repository_complies_with_its_own_policy(self) -> None:
        policy = MODULE.load_policy(POLICY_PATH)
        self.assertEqual(MODULE.check(policy, ".github", ROOT / ".github" / "workflows"), [])

    def test_allowed_files_pass(self) -> None:
        wf = make_workflows(self.tmp, ["ci.yml", "release.yml"])
        code = MODULE.main(["--repo", "any", "--workflows-dir", str(wf), "--policy", str(write_policy(self.tmp, self.policy))])
        self.assertEqual(code, 0)

    def test_unlisted_file_fails(self) -> None:
        wf = make_workflows(self.tmp, ["ci.yml", "nightly.yml"])
        policy = MODULE.load_policy(write_policy(self.tmp, self.policy))
        self.assertEqual(MODULE.check(policy, "any", wf), ["nightly.yml"])
        code = MODULE.main(["--repo", "any", "--workflows-dir", str(wf), "--policy", str(write_policy(self.tmp, self.policy))])
        self.assertEqual(code, 1)

    def test_yaml_suffix_is_checked_too(self) -> None:
        wf = make_workflows(self.tmp, ["ci.yaml"])
        policy = MODULE.load_policy(write_policy(self.tmp, self.policy))
        self.assertEqual(MODULE.check(policy, "any", wf), ["ci.yaml"])

    def test_non_workflow_files_are_ignored(self) -> None:
        wf = make_workflows(self.tmp, ["ci.yml"])
        (wf / "README.md").write_text("notes\n", encoding="utf-8")
        policy = MODULE.load_policy(write_policy(self.tmp, self.policy))
        self.assertEqual(MODULE.check(policy, "any", wf), [])

    def test_exception_applies_only_to_its_repository(self) -> None:
        wf = make_workflows(self.tmp, ["ci.yml", "extra.yml"])
        policy = MODULE.load_policy(write_policy(self.tmp, self.policy))
        self.assertEqual(MODULE.check(policy, "special", wf), [])
        self.assertEqual(MODULE.check(policy, "other", wf), ["extra.yml"])

    def test_missing_workflow_directory_passes(self) -> None:
        policy = MODULE.load_policy(write_policy(self.tmp, self.policy))
        self.assertEqual(MODULE.check(policy, "any", self.tmp / "nope"), [])

    def test_exception_without_reason_is_rejected(self) -> None:
        bad = {"allowed": {"ci.yml": "checks"}, "exceptions": {"r": {"x.yml": ""}}}
        with self.assertRaises(MODULE.PolicyError):
            MODULE.load_policy(write_policy(self.tmp, bad))

    def test_empty_allowed_is_rejected(self) -> None:
        with self.assertRaises(MODULE.PolicyError):
            MODULE.load_policy(write_policy(self.tmp, {"allowed": {}}))

    def test_malformed_policy_exits_2(self) -> None:
        path = self.tmp / "workflows.json"
        path.write_text("{not json", encoding="utf-8")
        wf = make_workflows(self.tmp, ["ci.yml"])
        self.assertEqual(MODULE.main(["--repo", "any", "--workflows-dir", str(wf), "--policy", str(path)]), 2)


if __name__ == "__main__":
    unittest.main()
