# .github: Error handling

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Error model and codes

Each script raises its own exception type for inputs it cannot trust and maps it to an exit code. Workflow steps fail when a script exits non-zero; errors are printed as `::error::` annotations where the script targets GitHub Actions.

| Component | Exception or check | Exit codes | Path |
| --- | --- | --- | --- |
| Workflow allowlist checker | `PolicyError` (unreadable JSON, empty `allowed`, malformed `exceptions`, empty reason) | 0 only allowed files; 1 at least one file not allowed (one `::error file=...::` per file); 2 `PolicyError` | `scripts/check_workflow_allowlist.py` |
| Approval gate | `GateError` (no `pull_request` payload, unreadable policy, malformed `trusted_bot_reviewers`, review listing failed or not a list); `KeyError`, `ValueError`, `OSError` caught alongside | 0 with `approved=true` or `approved=false` written to `GITHUB_OUTPUT`; 1 when a decision cannot be made (`::error::approval gate: ...`) | `scripts/check_pr_approval.py` (`main`) |
| Linked-issue policy | `PolicyError` (payload not a pull request event, missing owner, name, number or author; registry list empty or duplicated; GraphQL errors or missing data; repository identity changed while paginating; missing cursor; no same-repository closing issue) | 0 passed; 1 `PolicyError`; 2 no `GITHUB_TOKEN` | `scripts/validate_linked_issue.py` |
| Linked-issue wrapper | Non-SHA `policy_ref` | Step exits 1 before checkout | `.github/workflows/linked-issue-policy.yml` |
| Governance auditor and generator | `GovernanceError` (registry unreadable or malformed, request failed, policy SHA not 40 lowercase hex characters, unknown repository, path outside the output root, divergent staged file, missing token for `audit`) | `audit`: 0 conformant, 1 differences found; `generate`: 0; 2 on any `GovernanceError` | `scripts/community_governance.py` |
| Canon check | None (collects violations; undecodable files are read with replacement characters) | 0 no violations; 1 violations | `scripts/check-product-canon.py` |
| Knowledge-base drift check | `DriftError` (first divergence: missing link to `llms-full.txt`, dangling link, missing or empty sources list, order mismatch, missing source, byte divergence with offset); `MissingPairError` | 0 in sync; 1 `DriftError`; 2 `MissingPairError` or no arguments | `scripts/check-llms-drift.py` |
| EoSim tag resolver | `ValueError` for a malformed tag or a tag absent upstream | 0 prints the tag; 1 `install-eosim: error: ...` | `.github/actions/install-eosim/resolve_eosim_tag.py` |
| EoSim installer | Shell checks | Fails when the wheel URL does not answer 200 (wheel mode) or when `eosim --version` does not contain the tag | `.github/actions/install-eosim/action.yml` |
| `server.json` check | Inline Python | 1 when the file is missing, does not parse, lacks a required field or has a different version | `.github/workflows/reusable-server-json.yml` |
| KEV scan | Inline Python | 2 for missing input; 1 on a KEV match; a download error ends the step non-zero | `.github/workflows/reusable-kev-scan.yml` |
| Release-branch sync | `set -euo pipefail` | Non-zero if `gh api` fails to update or create the branch | `.github/workflows/release.yml` |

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

How the drift check reports (`scripts/check-llms-drift.py`, `check_pair` and `main`):

```mermaid
flowchart LR
  ARG{"arguments given?"} -->|"no"| U["usage, exit 2"]
  ARG -->|"yes"| PAIR{"llms.txt and llms-full.txt present?"}
  PAIR -->|"no"| M["MISSING, exit 2"]
  PAIR -->|"yes"| CHK["links, sources list, section order, byte equality"]
  CHK -->|"first divergence"| D["DRIFT, exit 1"]
  CHK -->|"all equal"| OK["OK, next directory or exit 0"]
```

## Timeouts and retries

| Where | Timeout | Retry | Path |
| --- | --- | --- | --- |
| Approval gate, workflow guard, linked-issue and `changes` jobs; `ci.yml` `workflow-guard` | `timeout-minutes: 5` | None | `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/linked-issue-policy.yml`, `.github/workflows/ci.yml` |
| Other jobs (`build-and-test`, `security-scan`, `governance-tests`, `canon`, `markdownlint`, `lychee`, `linkinator`, `sync-release-branch`, reusable SBOM, KEV and `server.json` jobs) | Platform default (no `timeout-minutes`) | None | The same workflow files |
| GitHub GraphQL and REST calls in the linked-issue policy and governance auditor | 30 s per request | None | `scripts/validate_linked_issue.py`, `scripts/community_governance.py` |
| EoSim remote tag check; KEV catalog download | 60 s | None | `.github/actions/install-eosim/resolve_eosim_tag.py`, `.github/workflows/reusable-kev-scan.yml` |
| Live link crawl | 10 s per link | `--retry`, `--retry-errors-count 2` on the portal crawl | `.github/workflows/scheduled.yml` |
| Concurrency | `cancel-in-progress` for pull-request runs; a non-approving review gets its own group so it does not cancel a run; release sync and link crawl never cancel | n/a | `.github/workflows/ci.yml`, `.github/workflows/release.yml`, `.github/workflows/scheduled.yml` |

An open issue asks the linked-issue policy to tolerate GitHub's GraphQL index lag on just-created pull requests: [#27](https://github.com/embeddedos-org/.github/issues/27), with pull request [#28](https://github.com/embeddedos-org/.github/pull/28).

## Pass, fail and not run (ADR-208)

ADR-208 decision 3: an unexpected timeout, missing tool, skipped, stale, incomplete or stubbed result is never a pass.

| Situation in this repository | Classification under ADR-208 | Evidence |
| --- | --- | --- |
| A pull-request run before approval: CI/CD jobs are skipped because `approved` is `false` | Not run (blocked by policy), never pass | `.github/workflows/ci.yml` (`if: needs.approval.outputs.approved == 'true'`); `scripts/check_pr_approval.py` |
| A non-approving review: `approval` itself is skipped | Not run | `.github/workflows/ci.yml` (`approval` `if:`) |
| Path-filtered jobs (`governance-tests`, `canon`, `markdownlint`, `lychee`) skipped because no matching file changed | Not run | `.github/workflows/ci.yml` job `changes` |
| `build-and-test` and `security-scan` skipped on a pull request into a base other than `master` or `main` | Not run | `.github/workflows/ci.yml` |
| Gate cannot read reviews or the policy | Fail (exit 1), not an approval | `scripts/check_pr_approval.py` (`main`) |
| Linked-issue policy on a closed or merged pull request | Not run (`if: github.event.pull_request.state == 'open'`) | `.github/workflows/linked-issue-policy.yml` |
| Trusted automation actor on the linked-issue policy | Pass by exemption, reported as such in the output line | `scripts/validate_linked_issue.py` (`evaluate`) |
| `tests/functional/`, `tests/performance/`, `tests/simulation/` | Placeholder tests: a green result is not evidence of any behaviour (stub, never pass). `README.md` states they exercise no repository code | `tests/functional/test_functional_e2e.py`, `tests/performance/test_performance_benchmarks.py`, `tests/simulation/test_emulation_simulation.py` |
| cppcheck step in `ci.yml` | Advisory: `README.md` states it never fails the build; its green status is not pass evidence | `.github/workflows/ci.yml`, `README.md` |
| KEV scan with no match | Pass for the names matched; matching is a normalised substring check, so a pass is not a statement about every vulnerability | `.github/workflows/reusable-kev-scan.yml` header |
| `server.json` check without `expected_version` | Pass for structure only, stated in the output line | `.github/workflows/reusable-server-json.yml` |
| `tests/community/` | Real tests of the scripts; a run on a clean export of d676dde on 2026-12-16 collected and passed 64 tests | `tests/community/` |

## Recovery and rollback

- Policy changes are ordinary pull requests to `governance/`; rollback is a revert. Callers keep the policy of the commit they reference until they bump the reference (`templates/workflows/pr-policy.yml` uses `POLICY_COMMIT_SHA`).
- A maintainer can start CI by hand with `workflow_dispatch` (`.github/workflows/ci.yml`); the gate approves non-pull-request events (`scripts/check_pr_approval.py`).
- `release` is a movable pointer: re-tagging a commit and re-running `release.yml` moves it; tags themselves are immutable (`STANDARDS.md`, "Release model").
- The generator never overwrites a divergent file and checks every destination before writing any (`scripts/community_governance.py`, `write_staged`).

## Logging

- Scripts print a one-line result to stdout and errors to stderr, using `::error::` annotations in workflow contexts (`scripts/check_workflow_allowlist.py`, `scripts/check_pr_approval.py`, `.github/workflows/reusable-kev-scan.yml`, `.github/workflows/reusable-server-json.yml`).
- The gate and the release job write Markdown to `GITHUB_STEP_SUMMARY` (`scripts/check_pr_approval.py`, `.github/workflows/release.yml`).
- `scripts/validate_linked_issue.py` prints `policy passed: ...` or `policy error: ...`; `scripts/check-llms-drift.py` prints `OK:`, `DRIFT:` or `MISSING:`.
- Logs are retained by GitHub Actions under its default retention; this repository sets no log retention.

## Current state

Policy scripts fail closed on unreadable or malformed inputs and distinguish a policy failure from a tool or input error by exit code. The repository's `ci.yml` also runs placeholder suites and an advisory step whose green status carries no evidence. Results are job statuses and log lines, not typed records.

## Target state (v10.2.1)

- Shared lanes record results with the ADR-208 vocabulary (pass, fail, blocked, not run, unsupported, cancelled) and the EC06 receipt fields (EI18, EI28, EI04).
- Required jobs contain no `continue-on-error` and no `|| true`, enforced by a workflow lint in `pr-policy.yml` (ADR-208 decision 5 and verification, EI18).
- Stubs are never a pass: placeholder suites are removed, replaced with real tests, or reported as not run (ADR-208 decision 3, EI28).
- Coverage targets that CI never measures are removed or measured (EI28).
- The evidence store, its retention and its owner are named (EI18, EC06).

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-11 | Placeholder suites run as steps of the `build-and-test` job, and the files describe themselves as end-to-end, benchmark and hardware-in-the-loop tests | `.github/workflows/ci.yml`; `tests/functional/`, `tests/performance/`, `tests/simulation/` | EI18 ([#58](https://github.com/embeddedos-org/.github/issues/58)), EI28 ([#61](https://github.com/embeddedos-org/.github/issues/61)) |
| GAP-12 | Coverage configuration sets 100 % targets that no CI step measures | `.coveragerc` (`fail_under = 100`), `codecov.yml` (target 100 %); `ci.yml` runs pytest without `--cov` | EI28 ([#61](https://github.com/embeddedos-org/.github/issues/61)); [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-20 | `README.md` says the community suite has 36 tests; 64 are collected at d676dde | `README.md` "Running the checks locally"; local pytest run | [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-29 | `AGENTS.md` and `governance/README.md` give `unittest discover` as the validation command; it does not collect the pytest-style modules `test_check_product_canon.py` and `test_install_eosim.py`, which CI and `run_all_tests.py` run with pytest | `AGENTS.md` "Validation"; `governance/README.md`; run on 2026-12-16: 49 tests and 2 import errors with `unittest discover -s tests/community`, 64 passed with pytest | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
