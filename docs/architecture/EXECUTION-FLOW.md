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
| Command-line scripts | Run by workflows or by a maintainer | `scripts/*.py`, `.github/actions/install-eosim/resolve_eosim_tag.py`; `run_all_tests.py` runs every test suite |

| Script | Run by a workflow here? | Command |
| --- | --- | --- |
| `scripts/check_workflow_allowlist.py` | Yes: `ci.yml` `workflow-guard`; `reusable-workflow-guard.yml` | `--repo .github --workflows-dir .github/workflows --policy governance/workflows.json` |
| `scripts/check_pr_approval.py` | Yes: `reusable-approval-gate.yml` (called by `ci.yml` `approval`) | Environment only |
| `scripts/validate_linked_issue.py` | Yes: `linked-issue-policy.yml` (called by `pr-policy.yml` `policy`) | `--event "$GITHUB_EVENT_PATH" --registry policy/governance/repositories.json` |
| `scripts/check-product-canon.py` | Yes: `ci.yml` `canon` | No arguments |
| `scripts/community_governance.py` | No; maintainer only | `audit` or `generate --output DIR --policy-sha SHA` |
| `scripts/check-llms-drift.py` | No; maintainer or caller | `check-llms-drift.py <repo-dir>` |
| `resolve_eosim_tag.py` | Yes: `install-eosim` step 1 | `VERSION --check-remote` |

## Main sequences

### Pull request on a calling repository (pattern documented in this repository)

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
  Repo->>Pol: pr-policy.yml policy job, policy_ref is a full SHA
  Pol->>API: GraphQL closing issue references
  Pol-->>Repo: pass or fail
  Repo->>Gate: ci.yml approval job
  Gate->>API: list reviews
  Gate-->>Repo: approved = false, waiting for review
  Dev->>Repo: reviewer approves (pull_request_review)
  Repo->>Gate: approval job again
  Gate-->>Repo: approved = true
  Repo->>Repo: CI/CD jobs with needs approval run
```

The pattern is documented in the header comments of `.github/workflows/reusable-approval-gate.yml` and `.github/workflows/reusable-workflow-guard.yml`, in `AGENTS.md` ("Change rules") and in `README.md` ("Workflow allowlist"). This repository's own `ci.yml` follows it: `workflow-guard` runs on every event, `approval` calls the gate with `policy_ref: ${{ github.sha }}`, and every other job depends on `approval` directly or through `changes`.

### This repository's `ci.yml`

```mermaid
flowchart TD
  E["push, pull request, approving review or manual run"] --> AP["approval (reusable-approval-gate.yml); skipped for a non-approving review"]
  E --> WG["workflow-guard: check_workflow_allowlist.py --repo .github"]
  AP -->|"approved = true"| CH["changes: path filters from the commit range"]
  AP -->|"approved = true, base master or main"| BT["build-and-test: pytest community, functional, performance, simulation; upload test-results"]
  AP -->|"approved = true, base master or main"| SS["security-scan: cppcheck, advisory"]
  CH -->|"governance = true"| GT["governance-tests: pytest tests/community, Python 3.12"]
  CH -->|"canon = true"| CA["canon: check-product-canon.py"]
  CH -->|"markdown = true"| ML["markdownlint: npx markdownlint-cli, audit-2026-05 ignored"]
  CH -->|"markdown = true"| LY["lychee --offline, audit-2026-05 excluded"]
```

Details from `.github/workflows/ci.yml`:

- **Concurrency.** Group `ci-<pull request number or ref>`, with a separate group per run for a non-approving review so it never cancels a run in progress; `cancel-in-progress` for every event except `push`.
- **Path filters (`changes`).** For pull-request events the range is `HEAD^1..HEAD`; for a push it is `before..sha`, or "select every job" when `before` is all zeros or unknown; manual runs select every job. `canon` watches `**/*.html`, `**/*.md`, the canon script and `ci.yml`; `markdown` watches `**/*.md` and `ci.yml`; `governance` watches the issue and pull request templates, `.github/workflows`, `governance`, three scripts, `templates`, `tests/community` and `wiki-templates`.
- **Base-branch filter.** `build-and-test` and `security-scan` run for pull requests into `master` or `main` only.

### Release of this repository

```mermaid
sequenceDiagram
  participant M as Maintainer
  participant GH as GitHub
  participant R as release.yml sync-release-branch
  M->>GH: push tag vX.Y.Z on master
  GH->>R: tag push event
  R->>R: checkout tagged commit, compute SHA
  R->>GH: update or create refs/heads/release with gh api
  R-->>GH: step summary with tag, SHA, repository
```

The job has `concurrency: sync-release-branch` without cancellation. Its header says product repositories carry it verbatim and that drift from this copy is a bug.

### Governance rollout (maintainer, outside CI)

```mermaid
sequenceDiagram
  participant M as Maintainer
  participant G as community_governance.py
  participant API as GitHub REST
  participant FS as Staging directory
  M->>G: audit
  G->>API: GET repos/embeddedos-org/name for 26 entries
  G-->>M: JSON report, exit 0 conformant or 1 differences
  M->>G: generate --policy-sha SHA --output DIR --write
  G->>FS: write missing files only, never overwrite
  M->>M: review staged files and roll them out by pull request
```

## Build, test and release flow through the allowlisted workflows

| Allowlisted file | Present here | Jobs at d676dde |
| --- | --- | --- |
| `ci.yml` | Yes | `approval`, `changes`, `build-and-test`, `security-scan`, `governance-tests`, `canon`, `markdownlint`, `lychee`, `workflow-guard` |
| `pr-policy.yml` | Yes | `policy` (linked-issue policy) |
| `codeql.yml` | No | None |
| `scorecard.yml` | No | None |
| `scheduled.yml` | Yes | `linkinator` (live link crawl of the portal and the organisation profile) |
| `release.yml` | Yes | `sync-release-branch` |
| `docs.yml` | No | None |

The six reusable workflows are allowed for this repository by `governance/workflows.json` (`exceptions[".github"]`). Tests run locally with `python3 run_all_tests.py` or `python3 -m pytest tests/community/` (`README.md`).

## Place in the organisation flow diagrams

```mermaid
flowchart LR
  subgraph D05["diagram 05 build DAG"]
    V5["VERIFY: declared test suites + manifests"] --> R5["REL: candidate + SBOM + provenance"]
    R5 --> A5["APPROVE: independent review and signature"]
  end
  subgraph D07["diagram 07 update and feedback"]
    I7["ISSUE: triage + issue + org ADR"] --> P7["PLAN"]
    P7 --> T7["TEST: build, tests, evidence in allowlisted workflows"]
    T7 --> A7["APPROVE: approving review + release signature"]
  end
  subgraph D08["diagram 08 qualification lanes"]
    E0["E0: G0 inventory, contracts, ownership, EI15, EI16"]
    REL8["REL: EI06 independent tools release"]
  end
  SBOM[".github reusable-sbom.yml"] -.->|"SBOM part only"| R5
  GATE[".github approval gate (pull-request level)"] -.->|"approving review, not release review"| A7
  GUARD[".github allowlist guard"] -.->|"allowlisted workflows"| T7
  FORMS[".github issue forms, linked-issue policy"] -.-> I7
  CANON[".github canon check"] -.->|"partial G0 truth"| E0
  GUARD -.->|"co-owner EI06"| REL8
```

| Diagram and node | What `.github` contributes today | Missing for the node | Tracked by |
| --- | --- | --- | --- |
| 05 REL "Release candidate + SBOM + provenance" | Opt-in `reusable-sbom.yml` | Provenance, checksums, component manifest | EB:B13, EI27 |
| 05 APPROVE "Independent review and signature" | Nothing at release level; the gate approves pull-request CI only | Release-reviewer rule; signing policy | EB:B13 (ADR-210), OD-11 |
| 07 ISSUE "Triage + issue + org ADR + change-impact analysis" | Issue forms (`.github/ISSUE_TEMPLATE/`), linked-issue policy | Org ADR register on master | [#43](https://github.com/embeddedos-org/.github/issues/43) |
| 07 TEST "Build, affected tests and evidence in allowlisted workflows" | Allowlist guard and approval gate | Typed evidence (EC06) from shared lanes | EI18, EI28 |
| 07 APPROVE "Approving review + release signature" | Approving review for pull-request CI | Release signature | EB:B13 |
| 08 E0 "G0: inventory, contracts, ownership, security track EI15, claims EI16" | Canon check | Inventory drift, CODEOWNERS, claim-evidence and EI15 records | EI01, EB:B18, EI16, EI15 |
| 08 REL "EI06: independent tools release" | Allowlist that ebuild's lane must fit | ebuild workflow exception removed | EI06 |

## ADR verification rows assigned to this repository

Every verification row in ADR-201 to ADR-210 that names a `.github` workflow:

| ADR | Check | Lane named by the ADR | Status at d676dde | Backlog |
| --- | --- | --- | --- | --- |
| ADR-201 | Text lint: no old plane names and no bare backlog references in `docs/ecosystem/**` and `decisions/**` | `.github` `docs.yml` | Not implemented: no `docs.yml`, package not on master | EI02, EI16 |
| ADR-201 | Backlog schema check: every `id` matches the EB:Bnn or EInn pattern | `.github` `ci.yml` | Not implemented | EI02 |
| ADR-203 | Inventory drift: the chosen inventory equals `gh repo list embeddedos-org` and every entry has an owner field | `.github` `scheduled.yml` | Not implemented (GAP-05) | EI01 |
| ADR-203 | Contract index lint | `.github` `docs.yml` | Not implemented (GAP-09) | EI02 |
| ADR-203 | Workflow guard in embeddedos-stack | `.github` reusable guard in embeddedos-stack `pr-policy.yml` | Guard exists (`reusable-workflow-guard.yml`); its use in embeddedos-stack is not verified from here | EI18 |
| ADR-204 | Backlog dependency check: the closure of EI06 and EI11a holds no hardware-rights items | `.github` `ci.yml` on the backlog file | Not implemented | EI06, EI11a, EB:B02a |
| ADR-205 | Signing steps appear only in `release.yml`, and that job is not triggered by pull requests | `.github` reusable workflow guard | Not implemented; target state of the guard (GAP-14) | EB:B13 |
| ADR-206 | Canon check: historical hardware repository names appear only in `crosswalk.md` and `baseline/` | `.github` `docs.yml` (product canon check) | Partial: the canon check runs in `ci.yml` job `canon` and forbids those names everywhere outside its exclusions (`scripts/check-product-canon.py`) | EI02 |
| ADR-206 | Inventory check: no repository named eHAL, eDrivers or another CAD engine | `.github` `scheduled.yml` | Not implemented | EI01 |
| ADR-208 | Claim-evidence check | `.github` reusable `docs.yml` | Not implemented (GAP-07) | EI16 |
| ADR-208 | Workflow lint: required jobs have no `continue-on-error` and no `\|\| true` | `.github` `pr-policy.yml` | Not implemented (GAP-10) | EI18 |
| ADR-208 | Artifact hygiene | `.github` `scheduled.yml` | Not implemented (GAP-10) | EI18 |
| ADR-208 | Architecture set check | `.github` reusable `docs.yml` | Not implemented (GAP-08) | EI17 |
| ADR-208 | Maturity label check | `.github` `scheduled.yml` | Not implemented (GAP-07) | EI16, EI17 |
| ADR-209 | Every backlog item with an ES increment appears in the increments table, and vice versa | `.github` `ci.yml` on the backlog | Not implemented | EI02 |
| ADR-210 | CODEOWNERS check: at least two code owners per candidate-profile repository | `.github` `scheduled.yml` | Not implemented (GAP-16) | EI12, EB:B18 |
| ADR-210 | Release reviewer check: the approving reviewer of a release pull request is not its author | `.github` reusable approval gate | Not implemented (GAP-15) | EB:B13 |

Pull request [#44](https://github.com/embeddedos-org/.github/pull/44), not merged at d676dde, adds a package consistency checker for the backlog, contract index, ADR headings and links; it does not change any workflow file.

## Place in the end-to-end flow

| Stage or section | What the design gives `.github` | Current state here |
| --- | --- | --- |
| Conventions (CI lanes) | The reusable-workflow-guard enforces the seven-file allowlist; the reusable-approval-gate runs pull-request CI only after an approving review; push, tag, schedule and manual runs are not gated | Implemented: `governance/workflows.json`, `scripts/check_workflow_allowlist.py`, `scripts/check_pr_approval.py` |
| Stages 2, 4, 5 (cross-stage authority) | Owner of the pull-request CI identity in zone Z5: build and test untrusted contributions after an approving review; never publish | Approval gate as above; see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) |
| Stage 7 (release) | Shared workflow guard, approval gate and reusable supply-chain workflows; signing-policy owner OD-11 | Guard, gate, `reusable-sbom.yml`, `reusable-kev-scan.yml` exist; release rules for signing are target state |
| Stage 12 (feedback and change) | Org ADR register in `decisions/`, shared templates and policy; `scheduled.yml` inventory drift check (proposed); `docs.yml` claim-evidence check (proposed) | Templates exist (`.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `templates/`); register, drift check and claim check absent |
| Gate roadmap G0 | `.github` `scheduled.yml:inventory-drift` and `docs.yml:claim-evidence` as proposed G0 evidence | Neither job exists |
| Where the flow breaks, item 1 | No single organisation inventory | `governance/repositories.json` has 26 entries |
| Where the flow breaks, item 31 | Three shared `.github` services have no target owner | EI33 |

## Current state

The repository executes only inside GitHub Actions or a maintainer's shell. Its pull-request CI follows the approval-gated pattern it publishes. `scheduled.yml` runs one weekly job; `release.yml` runs one job on tags. No `docs.yml`, `codeql.yml` or `scorecard.yml` exists here. None of the ADR verification rows above is implemented, except the guard file-name check and a partial canon check.

## Target state (v10.2.1)

| Lane | Job (proposed) | Source |
| --- | --- | --- |
| `scheduled.yml` | Inventory drift and inventory name check; CODEOWNERS check; artifact hygiene; maturity label check | ADR-203, ADR-206, ADR-210, ADR-208 verification; EI01, EB:B18, EI18, EI16 |
| `docs.yml` (reusable, called from each repository) | Claim-evidence check; architecture-set check; contract index lint; text lint; historical-name canon check | ADR-208, ADR-203, ADR-201, ADR-206 verification; EI16, EI17, EI02 |
| `ci.yml` | Backlog schema, dependency-closure and increment checks on the backlog file | ADR-201, ADR-204, ADR-209 verification; EI02, EI06 |
| `pr-policy.yml` | Workflow lint: required jobs have no `continue-on-error` and no `\|\| true` | ADR-208 verification, EI18 |
| Reusable approval gate | Release-reviewer rule | ADR-210 verification, EB:B13 |
| Reusable workflow guard | Signing-step placement check | ADR-205 verification, EB:B13 |
| Reusable release rules | Signing and evidence only in `release.yml` on tag push, never in a pull-request run; one tag-triggered path; tag equals version; checksums, SBOM, provenance and EC07 manifest | ADR-205 decision 8, EB:B13, EI06, EI27 |

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-05 | No inventory drift job | `.github/workflows/scheduled.yml` has only `linkinator` | EI01 ([embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66)) |
| GAP-07 | No `docs.yml` lane and no claim-evidence or maturity-label check | `docs.yml` absent from `.github/workflows/` | EI16 ([#57](https://github.com/embeddedos-org/.github/issues/57)) |
| GAP-08 | No architecture-set check | No reusable docs workflow in `.github/workflows/` | EI17 ([ebuild#571](https://github.com/embeddedos-org/ebuild/issues/571)) |
| GAP-09 | No contract index lint | No reusable docs workflow; contract index not on master | EI02 ([embeddedos-stack#67](https://github.com/embeddedos-org/embeddedos-stack/issues/67)) |
| GAP-10 | No workflow lint for required jobs and no artifact-hygiene job | `.github/workflows/pr-policy.yml` runs only the linked-issue policy; `.github/workflows/scheduled.yml` only the link crawl | EI18 ([#58](https://github.com/embeddedos-org/.github/issues/58)) |
| GAP-14 | No reusable release rules beyond the release-branch sync: no checksum, SBOM or provenance step and no release and signing separation rules in this repository's workflows | `.github/workflows/release.yml` | EB:B13 ([ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563)), EI27 ([#60](https://github.com/embeddedos-org/.github/issues/60)) |
| GAP-30 | The rolling `release` branch and its sync job, which product repositories copy, have no place in the stage 7 release lane | `.github/workflows/release.yml` header; `STANDARDS.md` "Release model"; end-to-end flow stage 7 | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
