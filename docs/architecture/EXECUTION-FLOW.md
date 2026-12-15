# .github: Execution flow

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Entry points

| Entry point | Trigger | Path |
| --- | --- | --- |
| `ci.yml` | `push` to `master`, `main`, `develop`; `pull_request` (opened, synchronize, reopened, ready_for_review); `pull_request_review` (submitted); `workflow_dispatch` | `.github/workflows/ci.yml` |
| `pr-policy.yml` | `pull_request` (opened, edited, reopened, synchronize) | `.github/workflows/pr-policy.yml` |
| `scheduled.yml` | Cron `0 6 * * 1` (Mondays 06:00 UTC); `workflow_dispatch` | `.github/workflows/scheduled.yml` |
| `release.yml` | Tag push matching `v[0-9]+.[0-9]+.[0-9]+` or with `-rc.[0-9]+` | `.github/workflows/release.yml` |
| Reusable workflows | `workflow_call` from this or another repository | `.github/workflows/reusable-*.yml`, `.github/workflows/linked-issue-policy.yml` |
| Composite action | `uses:` from a caller's step | `.github/actions/install-eosim/action.yml` |
| Command-line scripts | Run by workflows or by a maintainer | `scripts/*.py`; `run_all_tests.py` runs every test suite |

## Main sequences

### Pull request on a calling repository (target pattern documented in this repository)

```mermaid
sequenceDiagram
  participant Dev as Contributor
  participant Repo as Calling repository
  participant Guard as reusable-workflow-guard.yml
  participant Gate as reusable-approval-gate.yml
  participant Pol as linked-issue-policy.yml
  participant API as GitHub API
  Dev->>Repo: open pull request
  Repo->>Guard: ci.yml workflow-guard job
  Guard->>Guard: check workflow file names against governance/workflows.json
  Repo->>Pol: pr-policy.yml policy job (policy_ref = full SHA)
  Pol->>API: GraphQL closing issue references
  Pol-->>Repo: pass or fail
  Repo->>Gate: ci.yml approval job
  Gate->>API: list reviews
  Gate-->>Repo: approved = false (waiting for review)
  Dev->>Repo: reviewer approves (pull_request_review)
  Repo->>Gate: approval job again
  Gate-->>Repo: approved = true
  Repo->>Repo: CI/CD jobs with needs approval run
```

The pattern is documented in the header comments of `.github/workflows/reusable-approval-gate.yml` and `.github/workflows/reusable-workflow-guard.yml`, in `AGENTS.md` ("Change rules") and in `README.md` ("Workflow allowlist"). This repository's own `ci.yml` follows it: `workflow-guard` runs on every event, `approval` calls the gate with `policy_ref: ${{ github.sha }}`, and every other job has `needs: approval` (directly or through `changes`).

### This repository's `ci.yml` after approval

```mermaid
flowchart TD
  E["push, approved pull request or manual run"] --> AP["approval (reusable-approval-gate.yml)"]
  E --> WG["workflow-guard (check_workflow_allowlist.py --repo .github)"]
  AP -->|"approved = true"| CH["changes (path filters)"]
  AP -->|"approved = true, base master or main"| BT["build-and-test (pytest: community, functional, performance, simulation)"]
  AP -->|"approved = true, base master or main"| SS["static analysis step (cppcheck, advisory)"]
  CH -->|"governance = true"| GT["governance-tests (pytest tests/community)"]
  CH -->|"canon = true"| CA["canon (check-product-canon.py)"]
  CH -->|"markdown = true"| ML["markdownlint"]
  CH -->|"markdown = true"| LY["lychee --offline"]
```

### Release of this repository

```mermaid
sequenceDiagram
  participant M as Maintainer
  participant GH as GitHub
  participant R as release.yml sync-release-branch
  M->>GH: push tag vX.Y.Z on master
  GH->>R: tag push event
  R->>R: checkout tagged commit, compute SHA
  R->>GH: update or create refs/heads/release (gh api)
  R-->>GH: step summary with tag, SHA, repository
```

## Build, test and release flow through the allowlisted workflows

| Allowlisted file | Present here | Jobs at d676dde |
| --- | --- | --- |
| `ci.yml` | Yes | `approval`, `changes`, `build-and-test`, `security-scan`, `governance-tests`, `canon`, `markdownlint`, `lychee`, `workflow-guard` |
| `pr-policy.yml` | Yes | `policy` (linked-issue policy) |
| `codeql.yml` | No | None |
| `scorecard.yml` | No | None |
| `scheduled.yml` | Yes | `linkinator` (live link crawl of the portal and the org profile) |
| `release.yml` | Yes | `sync-release-branch` |
| `docs.yml` | No | None |

The six reusable workflows are allowed for this repository by `governance/workflows.json` (`exceptions[".github"]`). Tests run locally with `python3 run_all_tests.py` or `python3 -m pytest tests/community/` (`README.md`).

## Place in the end-to-end flow

| Stage or section | What the design gives `.github` | Current state here |
| --- | --- | --- |
| Conventions (CI lanes) | The reusable-workflow-guard enforces the seven-file allowlist; the reusable-approval-gate runs pull-request CI only after an approving review; push, tag, schedule and manual runs are not gated | Implemented: `governance/workflows.json`, `scripts/check_workflow_allowlist.py`, `scripts/check_pr_approval.py` |
| Stage 2, 4, 5 (cross-stage authority) | Owner of the pull-request CI identity in zone Z5: build and test untrusted contributions after an approving review; never publish | Approval gate as above; see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) |
| Stage 7 (release) | Shared workflow guard, approval gate and reusable supply-chain workflows | Guard, gate, `reusable-sbom.yml`, `reusable-kev-scan.yml` exist; release rules for signing are target state |
| Stage 12 (feedback and change) | Org ADR register in `decisions/`, shared templates and policy; `scheduled.yml` inventory drift check (proposed); `docs.yml` claim-evidence check (proposed) | Templates exist (`.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `templates/`); register, drift check and claim check absent |
| Gate roadmap G0 | `.github` `scheduled.yml:inventory-drift` and `docs.yml:claim-evidence` as proposed G0 evidence | Neither job exists |
| Where the flow breaks, item 1 | No single organisation inventory | `governance/repositories.json` has 26 entries |

## Current state

The repository executes only inside GitHub Actions or a maintainer's shell. Its pull-request CI follows the approval-gated pattern it publishes. `scheduled.yml` runs one weekly job; `release.yml` runs one job on tags. No `docs.yml`, `codeql.yml` or `scorecard.yml` exists here.

## Target state (v10.2.1)

| Lane | Job (proposed) | Source |
| --- | --- | --- |
| `scheduled.yml` | Inventory drift: the chosen inventory equals `gh repo list embeddedos-org` and every entry has an owner field | ADR-203 verification, EI01, OD-1 |
| `scheduled.yml` | CODEOWNERS check: at least two code owners per candidate-profile repository | ADR-210 verification, EB:B18, EI12 |
| `scheduled.yml` | Artifact hygiene; maturity label check against the ADR-208 floor | ADR-208 verification, EI18, EI16 |
| `docs.yml` (reusable, called from each repository) | Claim-evidence check; architecture-set check; contract index lint | ADR-208 and ADR-203 verification; EI16, EI17, EI02 |
| `pr-policy.yml` | Workflow lint: required jobs have no `continue-on-error` and no `\|\| true` | ADR-208 verification, EI18 |
| Reusable approval gate | Release-reviewer rule | ADR-210 verification, EB:B13 |
| Reusable release rules | Signing and evidence only in `release.yml` on tag push, never in a pull-request run; checksums, SBOM and provenance | ADR-205 decision 8 and verification, EB:B13, EI06 |

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-05 | No inventory drift job | `.github/workflows/scheduled.yml` has only `linkinator` | EI01 ([embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66)) |
| GAP-07 | No `docs.yml` lane and no claim-evidence or maturity-label check | `docs.yml` absent from `.github/workflows/` | EI16 ([#57](https://github.com/embeddedos-org/.github/issues/57)) |
| GAP-08 | No architecture-set check | No reusable docs workflow in `.github/workflows/` | EI17 ([ebuild#571](https://github.com/embeddedos-org/ebuild/issues/571)) |
| GAP-09 | No contract index lint | No reusable docs workflow; contract index not on master | EI02 ([embeddedos-stack#67](https://github.com/embeddedos-org/embeddedos-stack/issues/67)) |
| GAP-10 | No workflow lint for required jobs and no artifact-hygiene job | `.github/workflows/pr-policy.yml` runs only the linked-issue policy; `.github/workflows/scheduled.yml` only the link crawl | EI18 ([#58](https://github.com/embeddedos-org/.github/issues/58)) |
| GAP-14 | No reusable release rules beyond the release-branch sync: no checksum, SBOM or provenance step and no release and signing separation rules in this repository's workflows | `.github/workflows/release.yml` | EB:B13 ([ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563)) |
