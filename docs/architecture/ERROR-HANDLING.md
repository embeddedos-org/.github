# .github: Error handling

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Error model and codes

Each script raises one module-specific exception type for inputs it cannot trust and maps it to an exit code. Workflow steps fail when a script exits non-zero; errors are printed as `::error::` annotations where the script targets GitHub Actions.

| Component | Exception | Exit codes | Path |
| --- | --- | --- | --- |
| Workflow allowlist checker | `PolicyError` (malformed policy) | 0 only allowed files; 1 at least one file not allowed; 2 policy cannot be read or is malformed | `scripts/check_workflow_allowlist.py` |
| Approval gate | `GateError` (missing payload, unreadable policy, review listing failed) | 0 with `approved=true` or `approved=false` written to `GITHUB_OUTPUT`; 1 when a decision cannot be made | `scripts/check_pr_approval.py` |
| Linked-issue policy | `PolicyError` (bad payload, GraphQL errors, pagination inconsistency, no closing issue) | 0 passed; 1 policy error; 2 no `GITHUB_TOKEN` | `scripts/validate_linked_issue.py` |
| Linked-issue wrapper | Non-SHA `policy_ref` | Step exits 1 before checkout | `.github/workflows/linked-issue-policy.yml` |
| Governance auditor and generator | `GovernanceError` | `audit`: 0 conformant, 1 differences found; 2 on any `GovernanceError` (including a divergent staged file or a path outside the output root) | `scripts/community_governance.py` |
| Canon check | None (reports violations) | 0 no violations; 1 violations | `scripts/check-product-canon.py` |
| Knowledge-base drift check | `DriftError` | 0 in sync; 1 drift; 2 usage error or missing pair | `scripts/check-llms-drift.py` |
| EoSim tag resolver | `ValueError` for a malformed tag; remote check | Non-zero on a malformed or nonexistent tag | `.github/actions/install-eosim/resolve_eosim_tag.py` |
| EoSim installer | Shell checks | Fails when no wheel exists (wheel mode) or when `eosim --version` does not match the tag | `.github/actions/install-eosim/action.yml` |
| `server.json` check | Inline Python | 1 when the file is missing, does not parse, lacks a required field or has a different version | `.github/workflows/reusable-server-json.yml` |
| KEV scan | Inline Python | 2 for missing input; 1 on a KEV match | `.github/workflows/reusable-kev-scan.yml` |

There is no organisation status or error code namespace in this repository. EC17 (status and error) concerns runtime components, not CI tooling.

How the approval gate turns inputs into a result (`scripts/check_pr_approval.py`, functions `decide` and `main`):

```mermaid
flowchart TD
  START["Workflow event"] --> POL{"Policy file readable and valid?"}
  POL -->|"no"| ERR["::error:: annotation, exit 1 (fail)"]
  POL -->|"yes"| EV{"Pull request event?"}
  EV -->|"no: push, tag, schedule, manual"| OK["approved = true, exit 0"]
  EV -->|"yes"| PL{"pull_request payload present?"}
  PL -->|"no"| ERR
  PL -->|"yes"| DR{"Draft?"}
  DR -->|"yes"| NO["approved = false, exit 0 (CI/CD not run)"]
  DR -->|"no"| RV{"Reviews listed?"}
  RV -->|"no"| ERR
  RV -->|"yes"| CR{"Latest review of any reviewer requests changes?"}
  CR -->|"yes"| NO
  CR -->|"no"| AP{"Trusted approving review?"}
  AP -->|"yes"| OK2["approved = true, exit 0"]
  AP -->|"no"| NO
```

## Timeouts and retries

| Where | Timeout | Retry | Path |
| --- | --- | --- | --- |
| Approval gate, workflow guard, linked-issue and `changes` jobs | `timeout-minutes: 5` | None | `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/linked-issue-policy.yml`, `.github/workflows/ci.yml` |
| GitHub GraphQL and REST calls in the linked-issue policy and governance auditor | 30 s per request | None | `scripts/validate_linked_issue.py`, `scripts/community_governance.py` |
| EoSim remote tag check; KEV catalog download | 60 s | None | `.github/actions/install-eosim/resolve_eosim_tag.py`, `.github/workflows/reusable-kev-scan.yml` |
| Live link crawl | 10 s per link | `--retry`, `--retry-errors-count 2` on the portal crawl | `.github/workflows/scheduled.yml` |
| Concurrency | `cancel-in-progress` for pull-request runs; a non-approving review gets its own group so it does not cancel a run | n/a | `.github/workflows/ci.yml` (`concurrency`) |

An open issue asks the linked-issue policy to tolerate GitHub's GraphQL index lag on just-created pull requests: [#27](https://github.com/embeddedos-org/.github/issues/27), with pull request [#28](https://github.com/embeddedos-org/.github/pull/28).

## Pass, fail and not run (ADR-208)

ADR-208 decision 3: an unexpected timeout, missing tool, skipped, stale, incomplete or stubbed result is never a pass.

| Situation in this repository | Classification under ADR-208 | Evidence |
| --- | --- | --- |
| A pull-request run before approval: CI/CD jobs are skipped because `approved` is `false` | Not run (blocked by policy), never pass | `.github/workflows/ci.yml` (`if: needs.approval.outputs.approved == 'true'`); `scripts/check_pr_approval.py` |
| Path-filtered jobs (`governance-tests`, `canon`, `markdownlint`, `lychee`) skipped because no matching file changed | Not run | `.github/workflows/ci.yml` job `changes` |
| Gate cannot read reviews or the policy | Fail (exit 1), not an approval | `scripts/check_pr_approval.py` (`main`) |
| Linked-issue policy on a closed or merged pull request | Not run (`if: github.event.pull_request.state == 'open'`) | `.github/workflows/linked-issue-policy.yml` |
| `tests/functional/`, `tests/performance/`, `tests/simulation/` | Placeholder tests: a green result is not evidence of any behaviour (stub, never pass). `README.md` states they exercise no repository code | `tests/functional/test_functional_e2e.py`, `tests/performance/test_performance_benchmarks.py`, `tests/simulation/test_emulation_simulation.py` |
| cppcheck step in `ci.yml` | Advisory: `README.md` states it never fails the build; its green status is not pass evidence | `.github/workflows/ci.yml`, `README.md` |
| `tests/community/` | Real tests of the scripts; a local run at d676dde collected and passed 64 tests | `tests/community/` |

## Recovery and rollback

- Policy changes are ordinary pull requests to `governance/`; rollback is a revert. Callers keep the policy of the commit they reference until they bump the reference (`templates/workflows/pr-policy.yml` uses `POLICY_COMMIT_SHA`).
- A maintainer can start CI by hand with `workflow_dispatch` (`.github/workflows/ci.yml`); the gate approves non-pull-request events (`scripts/check_pr_approval.py`).
- `release` is a movable pointer: re-tagging a commit and re-running `release.yml` moves it; tags themselves are immutable (`STANDARDS.md`, "Release model").
- The generator never overwrites a divergent file (`scripts/community_governance.py`, `write_staged`).

## Logging

- Scripts print a one-line result to stdout and errors to stderr, using `::error::` annotations in workflow contexts (`scripts/check_workflow_allowlist.py`, `scripts/check_pr_approval.py`, `.github/workflows/reusable-kev-scan.yml`).
- The gate and the release job write Markdown to `GITHUB_STEP_SUMMARY` (`scripts/check_pr_approval.py`, `.github/workflows/release.yml`).
- Logs are retained by GitHub Actions under its default retention; this repository sets no log retention.

## Current state

Policy scripts fail closed on unreadable or malformed inputs and distinguish a policy failure from a tool or input error by exit code. The repository's `ci.yml` also runs placeholder suites and an advisory step whose green status carries no evidence.

## Target state (v10.2.1)

- Shared lanes record results with the ADR-208 vocabulary (pass, fail, blocked, not run, unsupported, cancelled) and the EC06 receipt fields (EI18, EI04).
- Required jobs contain no `continue-on-error` and no `|| true`, enforced by a workflow lint in `pr-policy.yml` (ADR-208 decision 5 and verification, EI18).
- Stubs are never a pass: placeholder suites are removed, replaced with real tests, or kept out of required jobs (ADR-208 decision 3, EI18).
- The evidence store, its retention and its owner are named (EI18, EC06).

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-11 | Placeholder suites run as steps of the `build-and-test` job, and the files describe themselves as end-to-end, benchmark and hardware-in-the-loop tests | `.github/workflows/ci.yml`; `tests/functional/`, `tests/performance/`, `tests/simulation/` | EI18 ([#58](https://github.com/embeddedos-org/.github/issues/58)) |
| GAP-12 | Coverage configuration sets 100 % targets that no CI step measures | `.coveragerc` (`fail_under = 100`), `codecov.yml` (target 100 %); `ci.yml` runs pytest without `--cov` | [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-20 | `README.md` says the community suite has 36 tests; 64 are collected at d676dde | `README.md` "Running the checks locally"; local pytest run | [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
