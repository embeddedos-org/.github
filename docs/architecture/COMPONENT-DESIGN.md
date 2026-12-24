# .github: Component design

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Component table

Owner: `.github/CODEOWNERS` assigns code owners for `/.github/workflows/` and `/governance/` only. Every other path has no CODEOWNERS entry; named owners and backups are open decision OD-7.

The repository has sixteen top-level subsystems at d676dde (from `git ls-files`; the coverage table in [README.md](README.md#subsystem-coverage) maps each one to this file). Each has its own subsection under [Subsystems](#subsystems).

| # | Subsystem | Path | Responsibility | Owner |
| --- | --- | --- | --- | --- |
| 1 | Workflow allowlist and guard | `governance/workflows.json`, `scripts/check_workflow_allowlist.py`, `.github/workflows/reusable-workflow-guard.yml` | Fixes the seven allowed workflow file names and per-repository exceptions, and fails a caller whose `.github/workflows/` holds any other file | CODEOWNERS `/governance/`, `/.github/workflows/`; script: no entry (OD-7) |
| 2 | Pull-request approval gate | `scripts/check_pr_approval.py`, `.github/workflows/reusable-approval-gate.yml` | Decides `approved=true` or `false` for a run from the event, the draft state and the latest reviews | CODEOWNERS `/.github/workflows/`; script: no entry (OD-7) |
| 3 | Linked-issue policy | `scripts/validate_linked_issue.py`, `.github/workflows/linked-issue-policy.yml`, `templates/workflows/pr-policy.yml` | Requires an open pull request to close at least one issue in the same repository; exempts only the exact `trusted_automation_actors` | CODEOWNERS `/.github/workflows/`; script and template: no entry (OD-7) |
| 4 | Repository registry | `governance/repositories.json`, `governance/repositories.schema.json`, `governance/README.md` | Inventory of 26 repositories plus organisation-wide feature, discussion and Wiki requirements | CODEOWNERS `/governance/` |
| 5 | Governance auditor and generator | `scripts/community_governance.py` | `audit` compares live repository settings with the registry; `generate` renders rollout files into a staging directory | No entry (OD-7) |
| 6 | Product canon check | `scripts/check-product-canon.py` | Fails on forbidden product names and non-canonical product, book and repository counts in tracked `.md` and `.html` files | No entry (OD-7) |
| 7 | Knowledge-base drift check | `scripts/check-llms-drift.py`, `docs/knowledge-base-standard.md` | Checks a repository's `llms.txt` and `llms-full.txt` pair against its source documents | No entry (OD-7) |
| 8 | Supply-chain workflows | `.github/workflows/reusable-sbom.yml`, `.github/workflows/reusable-kev-scan.yml` | Opt-in SBOM generation (CycloneDX, SPDX) and a CISA KEV match over an SBOM or package list | CODEOWNERS `/.github/workflows/` |
| 9 | `server.json` check | `.github/workflows/reusable-server-json.yml`, `docs/reusable-server-json-standard.md` | Opt-in structural and version check of an MCP `server.json` | CODEOWNERS `/.github/workflows/` |
| 10 | EoSim installer action | `.github/actions/install-eosim/`, `docs/install-eosim-standard.md` | Resolves a real `vX.Y.Z` EoSim tag and installs EoSim from source (default) or a wheel | No entry (OD-7) |
| 11 | Repository CI and release lanes | `.github/workflows/ci.yml`, `.github/workflows/pr-policy.yml`, `.github/workflows/scheduled.yml`, `.github/workflows/release.yml` | This repository's own checks, link crawl and release-branch sync; `release.yml` is also the reference copy for product repositories | CODEOWNERS `/.github/workflows/` |
| 12 | Community defaults and intake | `profile/README.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `COMMUNITY.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/CODEOWNERS`, `funding.json` | Files GitHub applies to every organisation repository without its own copy, plus the organisation profile and funding manifest | No entry (OD-7) |
| 13 | Wiki templates and snapshot | `wiki-templates/`, `docs/wiki/` | Six canonical Wiki pages and their rendered copy for this repository | No entry (OD-7) |
| 14 | Standards and guidance documents | `STANDARDS.md`, `README.md`, `AGENTS.md`, `docs/mcp-api-layer-audit.md` | Tag scheme, release model, framework-assertion rule, contributor and agent rules, dated MCP and API layer audit | No entry (OD-7) |
| 15 | Test suites and runner | `tests/community/`, `tests/functional/`, `tests/performance/`, `tests/simulation/`, `run_all_tests.py`, `.coveragerc`, `codecov.yml`, `docs/screenshots/` | Tests of subsystems 1 to 6 and 10; placeholder suites; coverage configuration | No entry (OD-7) |
| 16 | Historical audit record | `audit-2026-05/` | Frozen May 2026 audit: scripts, branch dispositions, per-repository notes and logs | No entry (OD-7) |

## Public interfaces

| Interface | Inputs | Outputs | Defined in |
| --- | --- | --- | --- |
| `reusable-workflow-guard.yml` (`workflow_call`) | `policy_ref` | Job pass or fail | `.github/workflows/reusable-workflow-guard.yml` |
| `reusable-approval-gate.yml` (`workflow_call`) | `policy_ref` | `approved` (`'true'` or `'false'`), `reason` | `.github/workflows/reusable-approval-gate.yml` |
| `linked-issue-policy.yml` (`workflow_call`) | `policy_ref` (required; 40-character lowercase SHA) | Job pass or fail | `.github/workflows/linked-issue-policy.yml` |
| `reusable-sbom.yml` (`workflow_call`) | `path` (default `.`), `artifact-name` (default `sbom`) | Artifact with `sbom.cyclonedx.json` and `sbom.spdx.json`, 90-day retention | `.github/workflows/reusable-sbom.yml` |
| `reusable-kev-scan.yml` (`workflow_call`) | `sbom-path` or `packages-file` | Job pass or fail; matching CVE IDs as `::error::` lines | `.github/workflows/reusable-kev-scan.yml` |
| `reusable-server-json.yml` (`workflow_call`) | `server_json_path` (default `server.json`), `expected_version` (default empty) | Job pass or fail naming the field | `.github/workflows/reusable-server-json.yml` |
| `install-eosim` composite action | `version` (default `3.0.2`), `install-mode` (`from-source` or `wheel`), `dest` | Installed `eosim` command, checked with `eosim --version` and `eosim list` | `.github/actions/install-eosim/action.yml` |
| `check_workflow_allowlist.py` | `--repo`, `--workflows-dir` (default `.github/workflows`), `--policy` | Exit 0, 1 or 2 | `scripts/check_workflow_allowlist.py` |
| `check_pr_approval.py` | Environment: `GITHUB_EVENT_NAME`, `GITHUB_EVENT_PATH`, `GITHUB_REPOSITORY`, `GITHUB_TOKEN`, `APPROVAL_POLICY` | `approved=` and `reason=` lines in `GITHUB_OUTPUT`; step summary; exit 0 or 1 | `scripts/check_pr_approval.py` |
| `validate_linked_issue.py` | `--event`, `--registry`, `--api-url`; `GITHUB_TOKEN` | Exit 0, 1 or 2 | `scripts/validate_linked_issue.py` |
| `community_governance.py` | `--registry`; `audit [--output] [--write]`; `generate --templates --output --policy-sha [--repository ...] [--write]` | JSON report; staged files; exit 0, 1 or 2 | `scripts/community_governance.py` |
| `check-product-canon.py` | None (scans the repository that contains it) | Exit 0 or 1 | `scripts/check-product-canon.py` |
| `check-llms-drift.py` | One or more repository directories | Exit 0, 1 or 2 | `scripts/check-llms-drift.py` |
| `resolve_eosim_tag.py` | `version`, `--check-remote` | Canonical tag on stdout; exit 0 or 1 | `.github/actions/install-eosim/resolve_eosim_tag.py` |
| Allowlist policy file | JSON keys `allowed`, `exceptions`, `approval.trusted_bot_reviewers` | Read by subsystems 1 and 2 | `governance/workflows.json` |
| Registry file | JSON Schema 2020-12, `schema_version` 1 | Read by subsystems 3 and 5 | `governance/repositories.schema.json` |
| Caller template | `POLICY_COMMIT_SHA` placeholder | Rendered `pr-policy.yml` per repository | `templates/workflows/pr-policy.yml` |

None of these interfaces has a row in the organisation [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv); see GAP-26.

## Component diagram

```mermaid
flowchart LR
  subgraph Policy["governance/"]
    WJ["workflows.json"]
    RJ["repositories.json"]
    RS["repositories.schema.json"]
  end
  subgraph Reusable[".github/workflows/ (reusable, called by other repositories)"]
    G["reusable-workflow-guard.yml"]
    A["reusable-approval-gate.yml"]
    L["linked-issue-policy.yml"]
    S["reusable-sbom.yml"]
    K["reusable-kev-scan.yml"]
    J["reusable-server-json.yml"]
  end
  subgraph Own[".github/workflows/ (this repository)"]
    CI["ci.yml"]
    PP["pr-policy.yml"]
    SC["scheduled.yml"]
    RL["release.yml"]
  end
  subgraph Scripts["scripts/"]
    CW["check_workflow_allowlist.py"]
    CP["check_pr_approval.py"]
    VL["validate_linked_issue.py"]
    CG["community_governance.py"]
    PC["check-product-canon.py"]
    LD["check-llms-drift.py"]
  end
  IE["actions/install-eosim"]
  TPL["templates/ and wiki-templates/"]
  G --> CW
  CW --> WJ
  A --> CP
  CP --> WJ
  L --> VL
  VL --> RJ
  CG --> RJ
  CG -->|"renders"| TPL
  RS -.->|"validates"| RJ
  K -.->|"consumes SBOM from"| S
  CI -->|"uses"| A
  CI --> CW
  CI --> PC
  PP -->|"uses"| L
```

`scheduled.yml`, `release.yml`, `reusable-server-json.yml`, `install-eosim` and `check-llms-drift.py` have no edge in the diagram because no other component of this repository calls them.

## Subsystems

### 1. Workflow allowlist and guard

- **Paths.** `governance/workflows.json`, `scripts/check_workflow_allowlist.py`, `.github/workflows/reusable-workflow-guard.yml`.
- **Responsibility.** Every organisation repository keeps its GitHub Actions jobs in seven files (`ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml`, `docs.yml`); a new file needs a reasoned exception (`governance/workflows.json` `$comment`). The end-to-end flow "CI lanes" convention names this guard as the enforcer.
- **Public interface.** CLI `check_workflow_allowlist.py --repo NAME --workflows-dir DIR --policy FILE`; reusable workflow input `policy_ref`.
- **Internal structure.** `load_policy` validates the policy shape (non-empty `allowed` object; `exceptions` map of repository to file to non-empty reason) and raises `PolicyError`. `allowed_files` unions `allowed` with the caller's exceptions. `workflow_files` lists `.yml` and `.yaml` file names. `check` returns the names not allowed. `main` prints one `::error file=...::` annotation per file and the remedy. The reusable workflow sparse-checks-out the caller's `.github/workflows` and, into `.workflow-policy/`, only `governance/workflows.json` and the checker from `embeddedos-org/.github` at `policy_ref`, then runs the checker with `--repo` set to `github.event.repository.name`.
- **Policy content at d676dde.** Exceptions: `.github` (six reusable workflows) and `ebuild` (`_reusable-orchestrator.yml`, "called @v1 by EoStudio and eNI"). `approval.trusted_bot_reviewers` holds one entry.
- **Dependencies.** Python 3 standard library; `actions/checkout` at commit `11bd719` (tag v4.2.2).
- **Tests.** `tests/community/test_workflow_allowlist.py` (11 tests).
- **Callers.** This repository's `ci.yml` job `workflow-guard` runs the checker from its own checkout, so a pull request that changes the policy is checked against its own version. Other callers: see GAP-22.

```mermaid
flowchart LR
  CALLER["Caller ci.yml job"] -->|"uses: reusable-workflow-guard.yml"| RW["Guard job, timeout 5 min"]
  RW -->|"sparse checkout"| CWF["Caller .github/workflows"]
  RW -->|"sparse checkout at policy_ref"| POL[".workflow-policy: workflows.json and checker"]
  CWF --> CHK["check_workflow_allowlist.py"]
  POL --> CHK
  CHK -->|"exit 0"| OK["Pass"]
  CHK -->|"exit 1: file not allowed"| FAIL["Fail, one ::error per file"]
  CHK -->|"exit 2: policy malformed"| ERR["Fail: PolicyError"]
```

### 2. Pull-request approval gate

- **Paths.** `scripts/check_pr_approval.py`, `.github/workflows/reusable-approval-gate.yml`.
- **Responsibility.** Pull-request CI/CD runs only after review. A run triggered by `pull_request`, `pull_request_review` or `pull_request_target` is approved when the pull request is not a draft, no reviewer's latest state-changing review is `CHANGES_REQUESTED`, and at least one trusted reviewer's latest review is `APPROVED`. Trusted reviewers are the associations `OWNER`, `MEMBER` and `COLLABORATOR` plus `approval.trusted_bot_reviewers`. Every other event is approved (module docstring).
- **Public interface.** Reusable workflow input `policy_ref`; outputs `approved` and `reason`. The header comment of the workflow gives the caller pattern (`needs: approval`, `if: needs.approval.outputs.approved == 'true'`).
- **Internal structure.** `latest_reviews` keeps the latest `APPROVED`, `CHANGES_REQUESTED` or `DISMISSED` review per login (by `submitted_at`); `is_trusted`; `decide` returns `(approved, reason)`; `load_trusted_bots` and `fetch_reviews` (REST, 100 per page) raise `GateError`; `write_outputs` appends to `GITHUB_OUTPUT` and `GITHUB_STEP_SUMMARY`. The workflow sparse-checks-out `governance/workflows.json` and the script into `.approval-policy/`.
- **Dependencies.** Python 3 standard library; GitHub REST API version `2022-11-28`; the caller must grant `contents: read` and `pull-requests: read`.
- **Tests.** `tests/community/test_pr_approval.py` (16 tests in `DecideTest` and `PolicyAndFetchTest`).
- **Design placement.** End-to-end flow, cross-stage authority row "Pull-request CI identity" (zone Z5, stages 2, 4, 5). The decision flow is drawn in [ERROR-HANDLING.md](ERROR-HANDLING.md#error-model-and-codes).

```mermaid
sequenceDiagram
  participant C as Caller ci.yml
  participant W as reusable-approval-gate.yml
  participant S as check_pr_approval.py
  participant API as GitHub REST
  C->>W: workflow_call with policy_ref
  W->>W: sparse checkout of workflows.json and script
  W->>S: run with GITHUB_EVENT_NAME and APPROVAL_POLICY
  S->>S: load_trusted_bots
  alt pull-request event and not a draft
    S->>API: list reviews, 100 per page
    API-->>S: reviews
  end
  S->>S: decide
  S-->>W: approved and reason in GITHUB_OUTPUT
  W-->>C: outputs.approved and outputs.reason
```

### 3. Linked-issue policy

- **Paths.** `scripts/validate_linked_issue.py`, `.github/workflows/linked-issue-policy.yml`, caller template `templates/workflows/pr-policy.yml`; this repository's caller `.github/workflows/pr-policy.yml`.
- **Responsibility.** An open pull request must close at least one issue in its own repository, as recognised by GitHub's closing-issue references; the only exemption is an exact match on `trusted_automation_actors` in the registry (`governance/README.md`). The scope is open pull requests only (header comment of the workflow).
- **Public interface.** Reusable workflow input `policy_ref` (required, full SHA); CLI `--event`, `--registry`, `--api-url`.
- **Internal structure.** `HttpGraphQLClient.query` (30 s timeout) implements the `GraphQLClient` protocol; `event_identity` extracts owner, name, number and author; `trusted_actors` requires a non-empty, unique list; `closing_issues` paginates `closingIssuesReferences` (100 per page) and checks that the repository ID stays constant; `evaluate` keeps only issues whose repository ID equals the pull request's repository ID. The workflow job runs only when `github.event.pull_request.state == 'open'`, rejects a `policy_ref` that is not a 40-character lowercase SHA, then checks out that commit of `embeddedos-org/.github` into `policy/`.
- **Dependencies.** Python 3 standard library; GitHub GraphQL; the caller grants read access to contents, issues and pull requests.
- **Tests.** `tests/community/test_linked_issue.py` (10 tests, including `ReusableWorkflowGatesOnPullRequestState`).
- **Open behaviour issue.** [#27](https://github.com/embeddedos-org/.github/issues/27) (tolerate GraphQL index lag; pull request [#28](https://github.com/embeddedos-org/.github/pull/28)).

```mermaid
flowchart TD
  EV["pull_request event, state open"] --> REF{"policy_ref is a full SHA?"}
  REF -->|"no"| X1["exit 1 before checkout"]
  REF -->|"yes"| CO["checkout embeddedos-org/.github at policy_ref into policy/"]
  CO --> ID["event_identity"]
  ID --> TA{"author in trusted_automation_actors?"}
  TA -->|"yes"| PASS["policy passed, exempt"]
  TA -->|"no"| GQL["closing_issues via GraphQL"]
  GQL --> SAME{"any same-repository closing issue?"}
  SAME -->|"yes"| PASS2["policy passed"]
  SAME -->|"no"| FAIL["PolicyError, exit 1"]
```

### 4. Repository registry

- **Paths.** `governance/repositories.json`, `governance/repositories.schema.json`, `governance/README.md`.
- **Responsibility.** `governance/README.md` calls the registry "the authoritative inventory for EmbeddedOS community surface rollout", reconciled from a read-only audit of 2026-09-09. The organisation design treats it as one of three competing inventories and as option A of open decision OD-1 (ADR-203 context; `open-decisions.md` OD-1).
- **Public interface (schema).** Top level: `schema_version` (const 1), `organization` (const `embeddedos-org`), `trusted_automation_actors`, `required_features` (`issues`, `wiki`, `discussions`, `projects`, each const `true`), `discussion_categories` (at least five), `wiki_pages` (at least six), `repositories` (exactly 26). Each repository entry: `name`, `visibility` (`public`, `private`, `internal`), `lifecycle` (`active`, `planned`, `partial`, `archived`), `category` (eight values from `applications` to `tooling`), `default_branch`, `documentation_source`, `project_v2` (null or `{id, url}`).
- **Internal structure.** Data only. `project_v2` stays `null` until a token with `read:project` can inventory links (`governance/README.md`).
- **Dependencies.** None at run time; validated with `jsonschema` in `tests/community/test_governance.py`.
- **Tests.** `tests/community/test_governance.py` (`GovernanceConfigurationTest`, 10 tests).
- **Design fit.** No field carries the design's owner, layer or plane, audited maturity or adoption variant (GAP-04, GAP-27).

### 5. Governance auditor and generator

- **Path.** `scripts/community_governance.py`.
- **Responsibility.** Audit and stage community governance "without mutating repositories" (module docstring).
- **Public interface.** `audit` reads `repos/{org}/{name}` for every registry entry and reports differences in `default_branch`, `visibility`, `archived`, `issues`, `wiki`, `discussions` and `projects`. `generate` renders each `wiki-templates/*.md` page and `templates/workflows/pr-policy.yml` per repository, substituting `{{repository}}`, `{{default_branch}}`, `{{documentation_source}}` and `POLICY_COMMIT_SHA`.
- **Internal structure.** `GitHubRestClient.get` (30 s timeout); `load_registry`; `audit`; `render`; `generated_files` (requires a full lowercase SHA, rejects unknown repository names); `write_staged` (two passes: the first refuses any path outside the output root or any divergent existing file, the second creates only missing files). `GovernanceError` is the single error type.
- **Dependencies.** Python 3 standard library; `GITHUB_TOKEN` for `audit`.
- **Tests.** `tests/community/test_governance.py` (`FakeRestClient`).

```mermaid
flowchart LR
  REG["repositories.json"] --> LOAD["load_registry"]
  LOAD -->|"audit"| AUD["audit: GET repos/org/name per entry"]
  AUD --> REP["JSON report: conformant, differences"]
  LOAD -->|"generate --policy-sha"| GEN["generated_files"]
  WT["wiki-templates/*.md"] --> GEN
  PT["templates/workflows/pr-policy.yml"] --> GEN
  GEN --> DRY["DRY RUN listing"]
  GEN -->|"--write"| WS["write_staged: output root only, never overwrite"]
```

### 6. Product canon check

- **Path.** `scripts/check-product-canon.py`.
- **Responsibility.** "Lock the canonical list (13 products, 14 books)" so copy-paste regressions fail CI (module docstring).
- **Public interface.** `python scripts/check-product-canon.py`; exit 0 or 1.
- **Internal structure.** `FORBIDDEN` holds 13 regular expressions (dropped and renamed product names; product, book, title, guide and repository counts other than the canonical ones). `EXCLUDE_DIR_NAMES` (including `audit-2026-05`) and `EXCLUDE_PATH_FRAGMENTS` (including `CHANGELOG.md`) are judged only on the path inside the repository (`is_excluded`). `EXPECTED_AT_LEAST_ONCE` is empty.
- **Dependencies.** Python 3 standard library.
- **Tests.** `tests/community/test_check_product_canon.py` (8 tests).
- **Design fit.** The adoption map asks that it stop forbidding the reactivated L8 agent user-interface product, and ADR-206 verification places a historical-name canon check in a `docs.yml` lane (GAP-06). This document set is itself scanned by the check, which is why that product name is not spelled out here.

### 7. Knowledge-base drift check

- **Paths.** `scripts/check-llms-drift.py`, standard `docs/knowledge-base-standard.md`.
- **Responsibility.** Implements the drift check of the organisation's `llms.txt` and `llms-full.txt` standard: the index links the full file, every relative link exists, the "Sources, in order:" list equals the `# === <path> ===` sections in order, and every section body is byte-identical to its source.
- **Public interface.** `python3 scripts/check-llms-drift.py <repo-dir> [...]`; exit 0, 1 (drift) or 2 (usage or missing pair).
- **Internal structure.** `_check_index_links`, `_sources_list`, `_sections`, `check_pair`; exceptions `DriftError` and `MissingPairError`.
- **Dependencies.** Python 3 standard library.
- **Tests.** No test module in `tests/community/`. No workflow in this repository runs it.
- **Design fit.** Not placed in the design; owner tracked by EI33 ([#63](https://github.com/embeddedos-org/.github/issues/63)).

### 8. Supply-chain workflows

- **Paths.** `.github/workflows/reusable-sbom.yml`, `.github/workflows/reusable-kev-scan.yml`.
- **Responsibility.** Opt-in building blocks for EB:B13 ("reuse reusable-sbom and reusable-kev-scan with one KEV owner") and register entries F05 and C09.
- **Public interface.** See the interface table.
- **Internal structure.** SBOM: checkout, two `anchore/sbom-action@v0` steps (`cyclonedx-json`, `spdx-json`), upload with `retention-days: 90`. KEV: an inline standard-library Python program downloads the CISA KEV CSV (`known_exploited_vulnerabilities.csv`, 60 s timeout), reads component names from CycloneDX `components` or SPDX `packages` (skipping `NOASSERTION`) or from a package list, normalises names to lowercase alphanumerics, skips KEV product names shorter than three characters, and reports a substring match in either direction.
- **Dependencies.** `actions/checkout@v4`, `anchore/sbom-action@v0`, `actions/upload-artifact@v4`; network access to cisa.gov.
- **Tests.** None in this repository. This repository's own workflows call neither workflow.

```mermaid
flowchart LR
  SRC["Caller path"] --> SB["reusable-sbom.yml"]
  SB --> CDX["sbom.cyclonedx.json"]
  SB --> SPDX["sbom.spdx.json"]
  CDX --> ART["Artifact, 90 days"]
  SPDX --> ART
  CDX -.->|"caller passes sbom-path"| KEV["reusable-kev-scan.yml"]
  CISA["CISA KEV CSV"] --> KEV
  KEV -->|"match"| F["exit 1 with CVE IDs"]
  KEV -->|"no match"| P["pass"]
```

### 9. `server.json` check

- **Paths.** `.github/workflows/reusable-server-json.yml`; standard `docs/reusable-server-json-standard.md`.
- **Responsibility.** Validate an MCP registry `server.json` before publishing: it parses as JSON; `name`, `description`, `version` and `repository` are present; `version` optionally matches exactly.
- **Internal structure.** One inline Python step; every failure is a `::error::` line naming the field.
- **Dependencies.** `actions/checkout@v4`.
- **Callers.** `governance/workflows.json` (`exceptions[".github"]`) names EoSim, eLLM and eFlow as callers (not verified from this repository).
- **Tests.** None in this repository.
- **Design fit.** Not placed in the design; EI33.

### 10. EoSim installer action

- **Paths.** `.github/actions/install-eosim/action.yml`, `.github/actions/install-eosim/resolve_eosim_tag.py`, `.github/actions/install-eosim/README.md`; standard `docs/install-eosim-standard.md`.
- **Responsibility.** Install EoSim from a pinned, validated tag; it replaces pins to a tag that never existed (`action.yml` description).
- **Internal structure.** Step 1 runs `resolve_eosim_tag.py VERSION --check-remote` (`normalize_tag` accepts `3.0.2` or `v3.0.2` and enforces `^v\d+\.\d+\.\d+$`; `tag_exists` runs `git ls-remote --tags` with a 60 s timeout). Step 2 (`from-source`) shallow-clones the tag and runs `pip install`. Step 2 (`wheel`) probes the release asset URL with `curl -L` and fails unless it answers HTTP 200. Step 3 checks that `eosim --version` contains the version and runs `eosim list`.
- **Dependencies.** `git`, `pip`, `curl` on the runner; `embeddedos-org/EoSim`.
- **Tests.** `tests/community/test_install_eosim.py` (9 tests, including the wheel redirect).
- **Design fit.** The EoSim evidence chain (EI04, EI22) runs EoSim in CI; the action itself is not placed in the design; EI33.

```mermaid
flowchart TD
  IN["inputs: version, install-mode, dest"] --> RES["resolve_eosim_tag.py --check-remote"]
  RES -->|"bad format or no remote tag"| X["exit 1"]
  RES -->|"vX.Y.Z"| MODE{"install-mode"}
  MODE -->|"from-source"| SRC["git clone --depth 1 --branch tag, then pip install"]
  MODE -->|"wheel"| WHL{"asset URL answers 200?"}
  WHL -->|"no"| X2["::error:: no wheel"]
  WHL -->|"yes"| PIP["pip install eosim from URL"]
  SRC --> VER["eosim --version matches; eosim list"]
  PIP --> VER
```

### 11. Repository CI and release lanes

- **Paths.** `.github/workflows/ci.yml`, `.github/workflows/pr-policy.yml`, `.github/workflows/scheduled.yml`, `.github/workflows/release.yml`.
- **Responsibility.** Run this repository's checks under the allowlist and approval gate it publishes, crawl the portal and the organisation profile for broken links, and move the `release` branch on a version tag.
- **Internal structure.** `ci.yml`: `approval` (calls the gate with `policy_ref: ${{ github.sha }}`), `changes` (computes `canon`, `markdown` and `governance` path filters from the commit range), `build-and-test`, `security-scan`, `governance-tests`, `canon`, `markdownlint`, `lychee`, `workflow-guard`. `pr-policy.yml`: `policy` (calls `linked-issue-policy.yml` at `github.sha`). `scheduled.yml`: `linkinator`. `release.yml`: `sync-release-branch`. Job order and triggers are in [EXECUTION-FLOW.md](EXECUTION-FLOW.md).
- **Dependencies.** See [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md).
- **Tests.** The jobs are the checks. Three test modules read workflow files: `test_linked_issue.py` (state guard on `linked-issue-policy.yml`), `test_governance.py` (the reusable `linked-issue-policy.yml` and the caller `pr-policy.yml`) and `test_workflow_allowlist.py` (this repository's `.github/workflows/` file names against the policy).

### 12. Community defaults and intake

- **Paths.** `profile/README.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `COMMUNITY.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/bug.yml`, `feature.yml`, `documentation.yml`, `config.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/CODEOWNERS`, `funding.json`.
- **Responsibility.** GitHub applies the community-health files to every organisation repository that has no copy of its own (`README.md`, "Org profile and community defaults"). The issue forms add the labels `bug`, `enhancement` or `documentation` plus `triage`; `config.yml` turns off blank issues and routes security reports to `SECURITY.md`, questions to organisation Discussions and filers to the repository directory. `funding.json` is a fundingjson.org v1.1.0 manifest (entity type `organisation`, one project `eos-rtos`); it is not a per-configuration support record (EC12).
- **Design placement.** Stage 12 owning-repository row ("shared templates and policy"). `SECURITY.md` is the default disclosure channel; EI15 runs the private-advisory track.
- **Tests.** `tests/community/test_governance.py` covers the issue forms and templates; the `governance` path filter in `ci.yml` includes `.github/ISSUE_TEMPLATE` and `.github/PULL_REQUEST_TEMPLATE.md`.

### 13. Wiki templates and snapshot

- **Paths.** `wiki-templates/` (`Home.md`, `Getting-Started.md`, `Development.md`, `Security.md`, `FAQ.md`, `_Sidebar.md`), `docs/wiki/` (rendered copy).
- **Responsibility.** Canonical Wiki pages for rollout by subsystem 5; `docs/wiki/` is this repository's rendered snapshot and has not been published as a GitHub Wiki (`AGENTS.md`).
- **Consistency.** Rendering each template with `{{repository}}` = `.github`, `{{default_branch}}` = `master` and `{{documentation_source}}` = `README.md` reproduces the six `docs/wiki/` files byte for byte (checked on 2026-12-16 at d676dde).
- **Tests.** `test_wiki_template_set_and_links_are_complete` in `tests/community/test_governance.py`.

### 14. Standards and guidance documents

- **Paths.** `STANDARDS.md`, `README.md`, `AGENTS.md`, `docs/mcp-api-layer-audit.md`.
- **Responsibility.** `STANDARDS.md`: tag scheme (`vMAJOR.MINOR.PATCH`, `-rc.N`), release model (`master`, rolling `release` pointer, immutable tags), a list of frameworks each product may target, and the assertion rule (a claim needs linked evidence and an enforcing workflow, otherwise it is labelled aspirational). `AGENTS.md`: purpose, source layout, change rules, validation. `docs/mcp-api-layer-audit.md`: a dated (2026-10-24) map of the organisation's MCP and API surfaces.
- **Reconciliation.** Each document is reconciled with this set in [README.md](README.md#in-repository-design-documents).

### 15. Test suites and runner

- **Paths.** `tests/community/` (six modules), `tests/functional/test_functional_e2e.py`, `tests/performance/test_performance_benchmarks.py`, `tests/simulation/test_emulation_simulation.py`, `run_all_tests.py`, `.coveragerc`, `codecov.yml`, `docs/screenshots/overall_dashboard.png`.
- **Counts.** `python -m pytest tests/community -q` on a clean export of d676dde (2026-12-16): 64 passed; per module 8 canon, 10 governance, 9 install-eosim, 10 linked-issue, 16 approval, 11 allowlist.
- **Runner.** `run_all_tests.py` runs `tests/community/` with pytest and the three placeholder folders with `unittest discover`; it exits 1 if any step fails.
- **Placeholders.** The functional, performance and simulation modules assert constants and exercise no repository code (`README.md`, "Status").
- **Coverage configuration.** `.coveragerc` sets `fail_under = 100`; `codecov.yml` sets 100 % targets; no CI step measures coverage (GAP-12).

### 16. Historical audit record

- **Path.** `audit-2026-05/`: Python and shell drivers for the May 2026 branch and README audit (`_build_branches_csv.py`, `_phase_cefg_fanout.py`, `_phase_b_*.sh`, `_trial_ebrowser.sh`, `_verify_session1.sh`, `_final_state.sh`), `branches.csv`, 20 files under `per-repo/`, inspection notes, `README-contract.md`, `session1-summary.md` and two action logs.
- **Responsibility.** Frozen record, not current policy (`README.md`, "Status"; `AGENTS.md`, "Change rules"). No workflow runs these scripts. `ci.yml` excludes the folder from markdownlint and lychee, and the canon check excludes it.
- **Design fit.** No home in the v10.2.1 design; the design's audit baseline is the December 2026 Phase 1 audit (issue [#41](https://github.com/embeddedos-org/.github/issues/41)).

## Extension points

- **Add a job, not a workflow file.** New CI work goes into one of the seven allowed files; a new file needs a reasoned exception in `governance/workflows.json` (`AGENTS.md`, "Change rules").
- **Trusted review bots** are added under `approval.trusted_bot_reviewers` in `governance/workflows.json` (read by `scripts/check_pr_approval.py`).
- **Trusted automation actors** for the linked-issue policy are the exact list `trusted_automation_actors` in `governance/repositories.json` (`governance/README.md`).
- **Governance contract changes** update the registry, schema, generator, templates and tests together (`AGENTS.md`).
- **Canon list** entries are the `FORBIDDEN` list in `scripts/check-product-canon.py`; presence checks go in `EXPECTED_AT_LEAST_ONCE`.
- **Rollout pages** are added to `wiki-templates/` and to `wiki_pages` in the registry (schema minimum six).

## Current state

The split above is what exists at d676dde. Policy data (`governance/`) is separate from logic (`scripts/`) and from the GitHub Actions wrappers (`.github/workflows/`). Subsystems 1 to 6 and 10 have test modules in `tests/community/`; subsystems 7, 8 and 9 have none.

## Target state (v10.2.1)

| Component | Target | Source |
| --- | --- | --- |
| Org ADR register | `decisions/` with ADR-201 to ADR-210 and ratification records | Adoption map; EI02 acceptance criteria |
| Interim contract index | `docs/ecosystem/contracts/` until OD-4 | ADR-203, OD-4 |
| Repository registry | 33 repositories with an owner field and a scope flag for organisation tooling, if OD-1 chooses this file | EI01, OD-1, ADR-210 |
| Canon check | Stops forbidding the reactivated L8 product; counts aligned with the design's inventory; historical names allowed only in the crosswalk and baseline annex | Adoption map; ADR-206 verification |
| Approval gate | Adds the release-reviewer rule: the approving reviewer of a release pull request is not its author | ADR-210 verification, EB:B13 |
| Workflow guard | Also verifies that signing steps appear only in `release.yml` and that this job is not triggered by pull requests | ADR-205 verification, EB:B13 |
| Reusable docs lane | Claim-evidence check, architecture-set check, contract index lint, text lint | EI16, EI17, EI02; ADR-208, ADR-203 and ADR-201 verification |
| CI-hygiene checks | Workflow lint, artifact hygiene, typed not-run reporting | EI18, EI28, ADR-208 |
| Release rules | Release and signing separation in reusable `release.yml` rules; one KEV owner | ADR-205 ratification, EB:B13, EI27, OD-11 |
| Shared services | A named owner, or "retire", for install-eosim, the `server.json` check and the `llms.txt` drift check | EI33 |

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-06 | The canon check forbids the reactivated L8 product name and fixes 13 products and 14 books; `STANDARDS.md` speaks of 13 canonical product repositories; the design counts 33 repositories | `scripts/check-product-canon.py` (`FORBIDDEN`); `STANDARDS.md` first paragraph | [#59](https://github.com/embeddedos-org/.github/issues/59) |
| GAP-15 | No release-reviewer rule in the approval gate policy | `governance/workflows.json` has only `approval.trusted_bot_reviewers`; ADR-210 verification row | EB:B13 ([ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563)) |
| GAP-16 | Code owners: CODEOWNERS covers two paths with one owner each; ADR-210 asks at least two code owners per first-profile repository and a scheduled CODEOWNERS check | `.github/CODEOWNERS`; `.github/workflows/scheduled.yml` has no such job | EB:B18 ([#55](https://github.com/embeddedos-org/.github/issues/55)), OD-7 |
| GAP-23 | Three shared services (install-eosim, `server.json` check, `llms.txt` drift check) have no place or owner in the design; the drift check has no test module | `.github/actions/install-eosim/`, `.github/workflows/reusable-server-json.yml`, `scripts/check-llms-drift.py` | EI33 ([#63](https://github.com/embeddedos-org/.github/issues/63)); [#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-24 | The allowlist still grants ebuild a workflow-file exception, while EI06 folds ebuild workflows into the allowlisted names | `governance/workflows.json` (`exceptions.ebuild`) | EI06 ([ebuild#569](https://github.com/embeddedos-org/ebuild/issues/569)) |
| GAP-26 | The reusable-workflow interfaces, the allowlist policy file, the `server.json` structure and the `llms.txt` pair format are cross-repository interfaces this repository defines; the contract index has no row for them and EI29 records no decision that none is needed | Interface table above; `docs/ecosystem/contracts/contract-index.csv` (no `.github` producer); EI29 acceptance list | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-27 | The registry has no field for the design's layer or plane, audited maturity or adoption variant, and OD-1 does not say which fields the inventory authority must carry beyond an owner field and a scope flag | `governance/repositories.schema.json` (`category`, `lifecycle` enums); `open-decisions.md` OD-1 | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-28 | `docs/mcp-api-layer-audit.md` names EoSim as the owning repository of the MCP gateway; architecture.md lists the optional `eos-mcpd` unit under eFlow and eSec at the Z3 boundary (EI14) | `docs/mcp-api-layer-audit.md` section 5, row 5; architecture.md gateway unit table | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-29 | The validation commands in `AGENTS.md` and `governance/README.md` use `unittest discover`, which does not collect the two pytest-style modules; CI and `run_all_tests.py` use pytest | `AGENTS.md` "Validation"; `governance/README.md`; local run on 2026-12-16: `unittest discover -s tests/community` ran 49 tests with 2 import errors, pytest collected 64 | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
