# .github: Component design

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Component table

Owner: `.github/CODEOWNERS` assigns code owners for `/.github/workflows/` and `/governance/` only. Every other path has no CODEOWNERS entry; named owners and backups are open decision OD-7.

| Component | Path | Responsibility | Owner |
| --- | --- | --- | --- |
| Workflow allowlist policy | `governance/workflows.json` | Lists the seven allowed workflow file names, per-repository exceptions with reasons, and `approval.trusted_bot_reviewers` | CODEOWNERS `/governance/` |
| Workflow allowlist checker | `scripts/check_workflow_allowlist.py` | Compares a repository's `.github/workflows/` file names with the policy; exit 0, 1 or 2 | No entry (OD-7) |
| Workflow guard (reusable) | `.github/workflows/reusable-workflow-guard.yml` | Checks out the caller's workflow directory and the policy, then runs the checker | CODEOWNERS `/.github/workflows/` |
| Approval gate logic | `scripts/check_pr_approval.py` | Decides `approved=true` or `false` from the event, the pull request draft state and the latest reviews | No entry (OD-7) |
| Approval gate (reusable) | `.github/workflows/reusable-approval-gate.yml` | Runs the gate logic and exposes `approved` and `reason` outputs | CODEOWNERS `/.github/workflows/` |
| Linked-issue logic | `scripts/validate_linked_issue.py` | Requires a same-repository closing issue on an open pull request; exempts only `trusted_automation_actors` from the registry | No entry (OD-7) |
| Linked-issue policy (reusable) | `.github/workflows/linked-issue-policy.yml` | Requires a 40-character `policy_ref`, checks out that commit and runs the linked-issue logic | CODEOWNERS `/.github/workflows/` |
| Repository registry | `governance/repositories.json`, `governance/repositories.schema.json` | Inventory of 26 repositories (visibility, lifecycle, category, default branch, documentation source); trusted automation actors; required features; Wiki page list | CODEOWNERS `/governance/` |
| Governance auditor and generator | `scripts/community_governance.py` | `audit`: compares live repository settings with the registry. `generate`: renders `wiki-templates/` and `templates/workflows/pr-policy.yml` into a staging directory | No entry (OD-7) |
| Canon check | `scripts/check-product-canon.py` | Fails on forbidden product names and on product, book and repository counts other than the canonical 13 products and 14 books | No entry (OD-7) |
| Knowledge-base drift check | `scripts/check-llms-drift.py` | Checks that a repository's `llms.txt` and `llms-full.txt` pair matches its sources (`docs/knowledge-base-standard.md`) | No entry (OD-7) |
| SBOM workflow (reusable, opt-in) | `.github/workflows/reusable-sbom.yml` | Generates CycloneDX and SPDX SBOMs and uploads them as an artifact | CODEOWNERS `/.github/workflows/` |
| KEV scan workflow (reusable, opt-in) | `.github/workflows/reusable-kev-scan.yml` | Matches SBOM component names against the CISA KEV catalog and fails on a match | CODEOWNERS `/.github/workflows/` |
| `server.json` check (reusable, opt-in) | `.github/workflows/reusable-server-json.yml` | Validates required fields and an optional exact version of an MCP `server.json` | CODEOWNERS `/.github/workflows/` |
| EoSim installer action | `.github/actions/install-eosim/action.yml`, `.github/actions/install-eosim/resolve_eosim_tag.py` | Resolves and validates a `vX.Y.Z` EoSim tag, installs from source or wheel, verifies the installed version | No entry (OD-7) |
| Release-branch sync | `.github/workflows/release.yml` (`sync-release-branch`) | Moves `release` to the tagged commit; reference copy for product repositories (`STANDARDS.md`) | CODEOWNERS `/.github/workflows/` |
| Repository CI | `.github/workflows/ci.yml`, `.github/workflows/pr-policy.yml`, `.github/workflows/scheduled.yml` | Tests, canon, markdownlint, offline link check, workflow guard; linked-issue policy; weekly live link crawl | CODEOWNERS `/.github/workflows/` |
| Community defaults and intake | `profile/README.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `COMMUNITY.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` | Organisation-wide defaults and issue and pull request forms | No entry (OD-7) |
| Rollout templates | `templates/workflows/pr-policy.yml`, `wiki-templates/`, rendered copy `docs/wiki/` | Canonical caller workflow and six Wiki pages | No entry (OD-7) |
| Standards | `STANDARDS.md`, `docs/*.md` | Tag scheme, release model, rules for asserting a framework; org standards | No entry (OD-7) |

## Public interfaces

| Interface | Inputs | Outputs | Defined in |
| --- | --- | --- | --- |
| `reusable-workflow-guard.yml` (`workflow_call`) | `policy_ref` | Job pass or fail | `.github/workflows/reusable-workflow-guard.yml` |
| `reusable-approval-gate.yml` (`workflow_call`) | `policy_ref` | `approved` (`'true'` or `'false'`), `reason` | `.github/workflows/reusable-approval-gate.yml` |
| `linked-issue-policy.yml` (`workflow_call`) | `policy_ref` | Job pass or fail | `.github/workflows/linked-issue-policy.yml` |
| `reusable-sbom.yml` (`workflow_call`) | `path`, `artifact-name` | Artifact with `sbom.cyclonedx.json` and `sbom.spdx.json` | `.github/workflows/reusable-sbom.yml` |
| `reusable-kev-scan.yml` (`workflow_call`) | `sbom-path` or `packages-file` | Job pass or fail with matching CVE IDs | `.github/workflows/reusable-kev-scan.yml` |
| `reusable-server-json.yml` (`workflow_call`) | `server_json_path`, optional `expected_version` | Job pass or fail naming the field | `.github/workflows/reusable-server-json.yml` |
| `install-eosim` composite action | `version` (default `3.0.2`), `install-mode`, `dest` | Installed `eosim` command | `.github/actions/install-eosim/action.yml` |
| `check_workflow_allowlist.py` CLI | `--repo`, `--workflows-dir`, `--policy` | Exit 0, 1 or 2 | `scripts/check_workflow_allowlist.py` |
| `community_governance.py` CLI | `audit [--output --write]`, `generate --output --policy-sha [--repository] [--write]` | JSON report; staged files | `scripts/community_governance.py` |
| Policy file schema | JSON keys `allowed`, `exceptions`, `approval.trusted_bot_reviewers` | Read by checker and gate | `governance/workflows.json` |
| Registry schema | JSON Schema 2020-12 | Read by linked-issue logic and the auditor | `governance/repositories.schema.json` |

## Component diagram

```mermaid
flowchart LR
  subgraph Policy["governance/"]
    WJ["workflows.json"]
    RJ["repositories.json"]
    RS["repositories.schema.json"]
  end
  subgraph Reusable[".github/workflows/ (reusable)"]
    G["reusable-workflow-guard.yml"]
    A["reusable-approval-gate.yml"]
    L["linked-issue-policy.yml"]
    S["reusable-sbom.yml"]
    K["reusable-kev-scan.yml"]
    J["reusable-server-json.yml"]
  end
  subgraph Scripts["scripts/"]
    CW["check_workflow_allowlist.py"]
    CP["check_pr_approval.py"]
    VL["validate_linked_issue.py"]
    CG["community_governance.py"]
    PC["check-product-canon.py"]
    LD["check-llms-drift.py"]
  end
  G --> CW
  CW --> WJ
  A --> CP
  CP --> WJ
  L --> VL
  VL --> RJ
  CG --> RJ
  RS -.->|"validates"| RJ
  K -.->|"consumes SBOM from"| S
  CG -->|"renders"| TPL["templates/ and wiki-templates/"]
```

## Extension points

- **Add a job, not a workflow file.** New CI work goes into one of the seven allowed files; a new file needs a reasoned exception in `governance/workflows.json` (`AGENTS.md`, "Change rules").
- **Trusted review bots** are added under `approval.trusted_bot_reviewers` in `governance/workflows.json` (read by `scripts/check_pr_approval.py`).
- **Trusted automation actors** for the linked-issue policy are the exact list `trusted_automation_actors` in `governance/repositories.json` (`governance/README.md`).
- **Governance contract changes** update the registry, schema, generator, templates and tests together (`AGENTS.md`).
- **Canon list** entries are the `FORBIDDEN` list in `scripts/check-product-canon.py`.

## Current state

The component split above is what exists at d676dde. Policy data (`governance/`) is separated from logic (`scripts/`) and from the GitHub Actions wrappers (`.github/workflows/`), and each script has a test module in `tests/community/` (`test_workflow_allowlist.py`, `test_pr_approval.py`, `test_linked_issue.py`, `test_governance.py`, `test_check_product_canon.py`, `test_install_eosim.py`). `scripts/check-llms-drift.py` has no test module in `tests/community/`.

## Target state (v10.2.1)

| Component | Target | Source |
| --- | --- | --- |
| Org ADR register | `decisions/` with ADR-201 to ADR-210 and ratification records | Adoption map; EI02 acceptance criteria |
| Interim contract index | `docs/ecosystem/contracts/` until OD-4 | ADR-203, OD-4 |
| Repository registry | 33 repositories with an owner field and a scope flag for org tooling, if OD-1 chooses this file | EI01, OD-1, ADR-210 |
| Canon check | Stops forbidding the reactivated L8 agent user-interface product; counts aligned with the design's inventory | Adoption map |
| Approval gate | Adds the release-reviewer rule: the approving reviewer of a release pull request is not its author | ADR-210 verification, EB:B13 |
| Reusable docs lane | Claim-evidence check, architecture-set check and contract index lint | EI16, ADR-208, ADR-203 |
| CI-hygiene checks | Workflow lint and artifact hygiene | EI18, ADR-208 |
| Release rules | Release and signing separation in reusable `release.yml` rules; one KEV owner | ADR-205 ratification, EB:B13 |

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-06 | The canon check forbids the reactivated L8 product name and fixes 13 products and 14 books; `STANDARDS.md` speaks of 13 canonical product repositories; the design counts 33 repositories | `scripts/check-product-canon.py` (`FORBIDDEN`); `STANDARDS.md` first paragraph | [#59](https://github.com/embeddedos-org/.github/issues/59) |
| GAP-15 | No release-reviewer rule in the approval gate policy | `governance/workflows.json` has only `approval.trusted_bot_reviewers`; ADR-210 verification row | EB:B13 ([ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563)) |
| GAP-16 | Code owners: CODEOWNERS covers two paths with one owner each; ADR-210 asks at least two code owners per first-profile repository and a scheduled CODEOWNERS check | `.github/CODEOWNERS`; `.github/workflows/scheduled.yml` has no such job | EB:B18 ([#55](https://github.com/embeddedos-org/.github/issues/55)), OD-7 |
| GAP-24 | The allowlist still grants ebuild a workflow-file exception, while EI06 folds ebuild workflows into the allowlisted names | `governance/workflows.json` (`exceptions.ebuild`) | EI06 ([ebuild#569](https://github.com/embeddedos-org/ebuild/issues/569)) |
