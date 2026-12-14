#!/usr/bin/env python3
"""Fail when a repository has workflow files that governance/workflows.json does not allow.

Every embeddedos-org repository keeps its GitHub Actions jobs in a small fixed
set of workflow files. New jobs go into one of those files; a new file needs an
exception, with a reason, in governance/workflows.json.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Mapping

WORKFLOW_SUFFIXES = (".yml", ".yaml")


class PolicyError(RuntimeError):
    """Raised when the allowlist file is malformed."""


def load_policy(path: Path) -> Mapping[str, object]:
    try:
        policy = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PolicyError(f"cannot read {path}: {exc}") from exc
    allowed = policy.get("allowed")
    exceptions = policy.get("exceptions", {})
    if not isinstance(allowed, dict) or not allowed:
        raise PolicyError("'allowed' must be a non-empty object of file name -> purpose")
    if not isinstance(exceptions, dict):
        raise PolicyError("'exceptions' must be an object of repository -> {file: reason}")
    for repo, files in exceptions.items():
        if not isinstance(files, dict):
            raise PolicyError(f"exceptions[{repo!r}] must be an object of file -> reason")
        for name, reason in files.items():
            if not isinstance(reason, str) or not reason.strip():
                raise PolicyError(f"exceptions[{repo!r}][{name!r}] needs a non-empty reason")
    return policy


def allowed_files(policy: Mapping[str, object], repo: str) -> set[str]:
    allowed = set(policy["allowed"])  # type: ignore[arg-type]
    exceptions = policy.get("exceptions", {})
    allowed |= set(exceptions.get(repo, {}))  # type: ignore[union-attr]
    return allowed


def workflow_files(directory: Path) -> list[str]:
    if not directory.is_dir():
        return []
    return sorted(p.name for p in directory.iterdir() if p.is_file() and p.name.endswith(WORKFLOW_SUFFIXES))


def check(policy: Mapping[str, object], repo: str, directory: Path) -> list[str]:
    allowed = allowed_files(policy, repo)
    return [name for name in workflow_files(directory) if name not in allowed]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="repository name, without the owner")
    parser.add_argument("--workflows-dir", type=Path, default=Path(".github/workflows"))
    parser.add_argument("--policy", type=Path, required=True, help="path to governance/workflows.json")
    args = parser.parse_args(argv)

    try:
        policy = load_policy(args.policy)
    except PolicyError as exc:
        print(f"::error::{exc}", file=sys.stderr)
        return 2

    unexpected = check(policy, args.repo, args.workflows_dir)
    if not unexpected:
        print(f"OK: {args.repo} uses only allowed workflow files.")
        return 0

    allowed = ", ".join(sorted(allowed_files(policy, args.repo)))
    for name in unexpected:
        print(f"::error file={args.workflows_dir / name}::{name} is not an allowed workflow file. "
              "Move its jobs into one of the allowed files instead of adding a new one.")
    print(f"Allowed for {args.repo}: {allowed}", file=sys.stderr)
    print("To request an exception, open a pull request to embeddedos-org/.github that adds it, "
          "with a reason, to governance/workflows.json.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
