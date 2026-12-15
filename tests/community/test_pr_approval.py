from __future__ import annotations

import importlib.util
import io
import json
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("check_pr_approval", ROOT / "scripts" / "check_pr_approval.py")
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

BOTS = {"coderabbitai[bot]"}
PR = {"number": 7, "draft": False}


def review(login, state, at, association="MEMBER"):
    return {"user": {"login": login}, "state": state, "submitted_at": at, "author_association": association}


class DecideTest(unittest.TestCase):
    def test_non_pull_request_events_are_approved(self):
        for event in ("push", "schedule", "workflow_dispatch", "release", "merge_group"):
            approved, _ = MODULE.decide(event, None, [], BOTS)
            self.assertTrue(approved, event)

    def test_no_reviews_waits(self):
        approved, reason = MODULE.decide("pull_request", PR, [], BOTS)
        self.assertFalse(approved)
        self.assertIn("waiting", reason)

    def test_member_approval_runs(self):
        approved, reason = MODULE.decide("pull_request", PR, [review("alice", "APPROVED", "2026-01-01T00:00:00Z")], BOTS)
        self.assertTrue(approved)
        self.assertIn("alice", reason)

    def test_untrusted_approval_does_not_count(self):
        reviews = [review("stranger", "APPROVED", "2026-01-01T00:00:00Z", association="NONE")]
        self.assertFalse(MODULE.decide("pull_request_review", PR, reviews, BOTS)[0])

    def test_trusted_bot_approval_counts(self):
        reviews = [review("coderabbitai[bot]", "APPROVED", "2026-01-01T00:00:00Z", association="NONE")]
        self.assertTrue(MODULE.decide("pull_request_review", PR, reviews, BOTS)[0])

    def test_untrusted_bot_approval_does_not_count(self):
        reviews = [review("otherbot[bot]", "APPROVED", "2026-01-01T00:00:00Z", association="NONE")]
        self.assertFalse(MODULE.decide("pull_request_review", PR, reviews, BOTS)[0])

    def test_changes_requested_blocks_even_with_approval(self):
        reviews = [review("alice", "APPROVED", "2026-01-01T00:00:00Z"),
                   review("bob", "CHANGES_REQUESTED", "2026-01-02T00:00:00Z")]
        approved, reason = MODULE.decide("pull_request", PR, reviews, BOTS)
        self.assertFalse(approved)
        self.assertIn("bob", reason)

    def test_latest_review_per_reviewer_wins(self):
        reviews = [review("bob", "CHANGES_REQUESTED", "2026-01-01T00:00:00Z"),
                   review("bob", "APPROVED", "2026-01-02T00:00:00Z")]
        self.assertTrue(MODULE.decide("pull_request", PR, reviews, BOTS)[0])

    def test_comment_does_not_change_state(self):
        reviews = [review("alice", "APPROVED", "2026-01-01T00:00:00Z"),
                   review("alice", "COMMENTED", "2026-01-02T00:00:00Z")]
        self.assertTrue(MODULE.decide("pull_request", PR, reviews, BOTS)[0])

    def test_dismissed_approval_no_longer_counts(self):
        reviews = [review("alice", "APPROVED", "2026-01-01T00:00:00Z"),
                   review("alice", "DISMISSED", "2026-01-02T00:00:00Z")]
        self.assertFalse(MODULE.decide("pull_request", PR, reviews, BOTS)[0])

    def test_draft_waits_even_if_approved(self):
        reviews = [review("alice", "APPROVED", "2026-01-01T00:00:00Z")]
        approved, reason = MODULE.decide("pull_request", {"number": 7, "draft": True}, reviews, BOTS)
        self.assertFalse(approved)
        self.assertIn("draft", reason)

    def test_pull_request_event_without_payload_is_an_error(self):
        with self.assertRaises(MODULE.GateError):
            MODULE.decide("pull_request", None, [], BOTS)


class PolicyAndFetchTest(unittest.TestCase):
    def test_repository_policy_lists_trusted_bots(self):
        bots = MODULE.load_trusted_bots(ROOT / "governance" / "workflows.json")
        self.assertIn("coderabbitai[bot]", bots)

    def test_bad_bot_list_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "w.json"
            p.write_text(json.dumps({"approval": {"trusted_bot_reviewers": "coderabbitai[bot]"}}), encoding="utf-8")
            with self.assertRaises(MODULE.GateError):
                MODULE.load_trusted_bots(p)

    def test_fetch_reviews_paginates(self):
        pages = [[review(f"u{i}", "COMMENTED", "t") for i in range(100)], [review("last", "APPROVED", "t")]]
        seen = []

        class Resp(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        def opener(request):
            seen.append(request.full_url)
            return Resp(json.dumps(pages[len(seen) - 1]).encode())

        reviews = MODULE.fetch_reviews("o/r", 7, "tok", opener=opener)
        self.assertEqual(len(reviews), 101)
        self.assertIn("page=2", seen[1])

    def test_skip_summary_does_not_promise_a_full_manual_run(self):
        # In several repositories a manual run starts only some jobs, so the
        # summary must not present it as an equivalent of approval.
        with tempfile.TemporaryDirectory() as tmp:
            out, summary = Path(tmp) / "out", Path(tmp) / "summary"
            env = {"GITHUB_OUTPUT": str(out), "GITHUB_STEP_SUMMARY": str(summary)}
            with unittest.mock.patch.dict("os.environ", env):
                MODULE.write_outputs(False, "waiting for an approving review")
            self.assertIn("approved=false", out.read_text(encoding="utf-8"))
            text = summary.read_text(encoding="utf-8")
            self.assertIn("approving review", text)
            self.assertIn("not always the full pull-request set", text)


if __name__ == "__main__":
    unittest.main()
