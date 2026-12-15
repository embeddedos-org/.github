#!/usr/bin/env python3
"""Decide whether a workflow run may do CI/CD work.

Pull requests get CI/CD only after review: a run triggered by a pull request
(or by a review on one) is approved when the pull request is not a draft, at
least one trusted reviewer's latest review is an approval, and no reviewer's
latest review requests changes. Trusted reviewers are repository owners,
members and collaborators, plus the review bots listed under
approval.trusted_bot_reviewers in governance/workflows.json.

Every other event (push to a long-lived branch, tag, release, schedule,
workflow_dispatch) is approved: the code is already merged, or a maintainer
started the run by hand.

Writes approved=true|false and reason=... to $GITHUB_OUTPUT.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

PR_EVENTS = {"pull_request", "pull_request_review", "pull_request_target"}
TRUSTED_ASSOCIATIONS = {"OWNER", "MEMBER", "COLLABORATOR"}
STATE_CHANGING = {"APPROVED", "CHANGES_REQUESTED", "DISMISSED"}


class GateError(RuntimeError):
    """Raised when the inputs needed for a decision cannot be trusted."""


def latest_reviews(reviews: Iterable[Mapping[str, Any]]) -> dict[str, Mapping[str, Any]]:
    """Latest state-changing review per reviewer. COMMENTED reviews do not change state."""
    latest: dict[str, Mapping[str, Any]] = {}
    for review in reviews:
        if review.get("state") not in STATE_CHANGING:
            continue
        login = (review.get("user") or {}).get("login")
        if not login:
            continue
        current = latest.get(login)
        if current is None or str(review.get("submitted_at") or "") >= str(current.get("submitted_at") or ""):
            latest[login] = review
    return latest


def is_trusted(review: Mapping[str, Any], trusted_bots: set[str]) -> bool:
    login = (review.get("user") or {}).get("login", "")
    return review.get("author_association") in TRUSTED_ASSOCIATIONS or login in trusted_bots


def decide(event_name: str, pull_request: Mapping[str, Any] | None,
           reviews: Iterable[Mapping[str, Any]], trusted_bots: set[str]) -> tuple[bool, str]:
    if event_name not in PR_EVENTS:
        return True, f"'{event_name}' run is not gated on review"
    if not pull_request:
        raise GateError(f"'{event_name}' event has no pull_request payload")
    if pull_request.get("draft"):
        return False, "pull request is a draft"
    latest = latest_reviews(reviews)
    blocking = sorted(login for login, r in latest.items() if r.get("state") == "CHANGES_REQUESTED")
    if blocking:
        return False, "changes requested by " + ", ".join(blocking)
    approvers = sorted(login for login, r in latest.items()
                       if r.get("state") == "APPROVED" and is_trusted(r, trusted_bots))
    if approvers:
        return True, "approved by " + ", ".join(approvers)
    return False, "waiting for an approving review from an owner, member, collaborator or trusted review bot"


def load_trusted_bots(policy_path: Path) -> set[str]:
    try:
        policy = json.loads(policy_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GateError(f"cannot read {policy_path}: {exc}") from exc
    bots = (policy.get("approval") or {}).get("trusted_bot_reviewers", [])
    if not isinstance(bots, list) or not all(isinstance(b, str) and b for b in bots):
        raise GateError("approval.trusted_bot_reviewers must be a list of logins")
    return set(bots)


def fetch_reviews(repository: str, number: int, token: str,
                  opener: Callable[[urllib.request.Request], Any] = urllib.request.urlopen) -> list[Mapping[str, Any]]:
    api = os.environ.get("GITHUB_API_URL", "https://api.github.com")
    reviews: list[Mapping[str, Any]] = []
    page = 1
    while True:
        request = urllib.request.Request(
            f"{api}/repos/{repository}/pulls/{number}/reviews?per_page=100&page={page}",
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                     "X-GitHub-Api-Version": "2022-11-28"},
        )
        try:
            with opener(request) as response:
                batch = json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, json.JSONDecodeError) as exc:
            raise GateError(f"cannot list reviews for {repository}#{number}: {exc}") from exc
        if not isinstance(batch, list):
            raise GateError("unexpected reviews response")
        reviews.extend(batch)
        if len(batch) < 100:
            return reviews
        page += 1


def write_outputs(approved: bool, reason: str) -> None:
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"approved={'true' if approved else 'false'}\nreason={reason}\n")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            if approved:
                fh.write(f"CI/CD runs: {reason}.\n")
            else:
                fh.write(f"CI/CD skipped: {reason}.\n\nThe pull request's CI/CD jobs start after an "
                         "approving review from an owner, member, collaborator or trusted review bot. A manual run "
                         "(Actions → the workflow → Run workflow) starts only the jobs that the "
                         "workflow allows by hand, which is not always the full pull-request set.\n")


def main() -> int:
    event_name = os.environ.get("GITHUB_EVENT_NAME", "")
    policy = Path(os.environ.get("APPROVAL_POLICY", "governance/workflows.json"))
    try:
        trusted_bots = load_trusted_bots(policy)
        pull_request = None
        reviews: list[Mapping[str, Any]] = []
        if event_name in PR_EVENTS:
            event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
            pull_request = event.get("pull_request")
            if pull_request and not pull_request.get("draft"):
                reviews = fetch_reviews(os.environ["GITHUB_REPOSITORY"], int(pull_request["number"]),
                                        os.environ.get("GITHUB_TOKEN", ""))
        approved, reason = decide(event_name, pull_request, reviews, trusted_bots)
    except (GateError, KeyError, ValueError, OSError) as exc:
        print(f"::error::approval gate: {exc}", file=sys.stderr)
        return 1
    print(f"approved={approved}: {reason}")
    write_outputs(approved, reason)
    return 0


if __name__ == "__main__":
    sys.exit(main())
