# .github: System overview

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Purpose and scope

`embeddedos-org/.github` is the organisation-wide configuration and governance repository. `README.md` and `AGENTS.md` describe it as the community-health and governance control plane. It provides:

- **Organisation defaults that GitHub applies** to repositories without their own copy: `profile/README.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `COMMUNITY.md`, `.github/ISSUE_TEMPLATE/` and `.github/PULL_REQUEST_TEMPLATE.md`.
- **Reusable CI building blocks** that other repositories call: `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/linked-issue-policy.yml`, `.github/workflows/reusable-sbom.yml`, `.github/workflows/reusable-kev-scan.yml`, `.github/workflows/reusable-server-json.yml` and the composite action `.github/actions/install-eosim/action.yml`.
- **Governance policy and tooling**: the workflow allowlist `governance/workflows.json`, the repository registry `governance/repositories.json` with its schema `governance/repositories.schema.json`, and the scripts in `scripts/`.
- **Rollout inputs and standards**: `templates/workflows/pr-policy.yml`, `wiki-templates/`, `STANDARDS.md` and the standards in `docs/` (`docs/knowledge-base-standard.md`, `docs/install-eosim-standard.md`, `docs/reusable-server-json-standard.md`).

## Out of scope

- Product source code. `README.md` and `AGENTS.md` state that product changes belong in the repository that owns the component.
- Runtime or build dependencies for any product (`README.md`, "Where it fits in EmbeddedOS").
- Signing keys and release credentials in untrusted CI (architecture.md §2 ownership row for `.github`, ADR-205).
- Changing other repositories directly. `scripts/community_governance.py` reads live settings and renders files into a staging directory; its module docstring says it audits and stages "without mutating repositories".
- Private vulnerability details (`AGENTS.md`, `SECURITY.md`).

## Context diagram

```mermaid
flowchart TB
  subgraph GH["embeddedos-org/.github"]
    POL["governance/workflows.json and repositories.json"]
    RW["Reusable workflows (.github/workflows)"]
    SCR["scripts/*.py"]
    DEF["Community defaults and templates"]
  end
  REPOS["Other organisation repositories"]
  GHA["GitHub Actions and REST or GraphQL API"]
  CONTRIB["Contributors and reviewers"]
  PORTAL["embeddedos-org.github.io (portal)"]
  EOSIM["EoSim (git tags)"]
  CISA["CISA KEV catalog (CSV)"]
  REPOS -->|"uses: reusable workflows"| RW
  RW -->|"sparse checkout of policy and scripts"| POL
  RW --> SCR
  SCR -->|"read reviews, closing issues, repo settings"| GHA
  DEF -->|"default files and forms"| CONTRIB
  RW -->|"install-eosim clones a tag"| EOSIM
  RW -->|"kev-scan downloads"| CISA
  GH -->|"scheduled link crawl"| PORTAL
```

Neighbours inside the ecosystem, from the end-to-end flow: every repository that calls the guard, gate and linked-issue workflows; embeddedos-stack (co-owner of EI01 and of the inventory decision OD-1); ebuild (co-owner of EB:B13 and EI06); EoSim (co-owner of EI04, and the target of the install-eosim action); eSec (co-owner of EI10, target owner of signing policy).

## Deployment or build targets

There is no build artifact. The repository is "deployed" in three ways:

| Target | Mechanism | Evidence |
| --- | --- | --- |
| Organisation defaults | GitHub reads the community-health files and `profile/README.md` from this repository | `README.md` table "Org profile and community defaults" |
| Reusable workflows | Callers reference a workflow by repository path and ref; the guard, gate and linked-issue workflows read policy at the `policy_ref` the caller passes | `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/reusable-approval-gate.yml` |
| Release pointer | On a `vX.Y.Z` or `vX.Y.Z-rc.N` tag, `release.yml` moves the `release` branch to the tag commit | `.github/workflows/release.yml`; tags `v0.1.0` and `v1.0.0` exist in the repository |

## Current state

- Ten workflow files exist: the four allowlisted files `ci.yml`, `pr-policy.yml`, `scheduled.yml`, `release.yml`, and six reusable workflows that `governance/workflows.json` lists as `.github` exceptions.
- Six Python scripts in `scripts/` implement the policies. `tests/community/` holds their tests (six test modules); in a local run at d676dde, 64 tests were collected and passed (`uv run --with pytest --with pyyaml --with jsonschema python -m pytest tests/community -q`).
- `tests/functional/`, `tests/performance/` and `tests/simulation/` contain placeholder tests that exercise no repository code (`README.md`, "Status").
- `governance/repositories.json` registers 26 repositories; the schema fixes that number (`governance/repositories.schema.json`, `minItems` and `maxItems` 26).
- `docs/wiki/` is a snapshot that has not been published as a GitHub Wiki (`AGENTS.md`).

## Target state (v10.2.1)

- Hosts the org ADR register (`decisions/`), the canonical standards and the architecture template (adoption map; architecture.md §14).
- Hosts the interim contract index in `docs/ecosystem/contracts/` until OD-4 names a permanent home (ADR-203, OD-4).
- One authoritative inventory of 33 repositories with an owner field, if OD-1 selects `governance/repositories.json` (EI01, GH-02).
- The canon check stops forbidding the reactivated L8 agent user-interface product (adoption map). Its name is still on the canon check's forbidden list, so this set does not spell it out.
- Shared lanes added inside the allowlisted files: `docs.yml` claim-evidence check (EI16), `scheduled.yml` inventory drift check (EI01), CI-hygiene checks (EI18).
- Runs the EI15 private-advisory track for the organisation.

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-01 | Org ADR register, design package and template not on master | `decisions/`, `docs/ecosystem/` absent at d676dde | [#43](https://github.com/embeddedos-org/.github/issues/43) |
| GAP-04 | Registry holds 26 repositories, no owner field; the design counts 33 | `governance/repositories.json`; `governance/repositories.schema.json` (`maxItems` 26) | EI01 ([embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66)), OD-1 |
| GAP-21 | `STANDARDS.md` lists `.github/dependabot-template.yml` as an inherited organisation file; no such file exists | `STANDARDS.md` section "Org-wide files"; `.github/` contains `CODEOWNERS`, `ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md`, `actions/`, `workflows/` only | [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-23 | The design is silent on three shared services this repository already provides: the install-eosim action, the `server.json` check and the `llms.txt` drift check | `.github/actions/install-eosim/action.yml`, `.github/workflows/reusable-server-json.yml`, `scripts/check-llms-drift.py`; none is named in architecture.md §2 or the adoption map | [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
