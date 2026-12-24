# .github: Dependency graph

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Build and runtime dependencies

The repository has no build system and no package manifest (no `pyproject.toml`, `requirements*.txt`, `package.json` or lockfile at d676dde). Its scripts use the Python standard library plus the packages below, and its workflows use GitHub Actions and tools fetched at run time. Every version below is written exactly as it appears in the file named.

### GitHub Actions

| Action | Reference | Where (file: job or step) | Pinned by full SHA? |
| --- | --- | --- | --- |
| `actions/checkout` | `11bd71901bbe5b1630ceea73d27597364c9af683` (tag v4.2.2, resolved with `git ls-remote` on 2026-12-16) | `ci.yml`: `changes`, `governance-tests`, `workflow-guard`; `reusable-workflow-guard.yml` (two steps); `reusable-approval-gate.yml`; `linked-issue-policy.yml` | Yes |
| `actions/checkout` | `v4` | `ci.yml`: `build-and-test`, `security-scan`, `canon`, `markdownlint`, `lychee`; `release.yml`; `reusable-sbom.yml`; `reusable-kev-scan.yml`; `reusable-server-json.yml` | No |
| `actions/setup-python` | `a26af69be951a213d495a4c3e4e4022e16d87065` (tag v5.6.0, resolved on 2026-12-16) | `ci.yml`: `governance-tests` | Yes |
| `actions/setup-python` | `v5` | `ci.yml`: `build-and-test`, `canon` | No |
| `actions/setup-node` | `v4` | `ci.yml`: `markdownlint`; `scheduled.yml`: `linkinator` | No |
| `actions/upload-artifact` | `v4` | `ci.yml`: `build-and-test`; `reusable-sbom.yml` | No |
| `anchore/sbom-action` | `v0` | `reusable-sbom.yml` (two steps) | No |
| `lycheeverse/lychee-action` | `v2` | `ci.yml`: `lychee` | No |
| `embeddedos-org/.github` reusable workflows | `./.github/workflows/...` (local) | `ci.yml`: `approval`; `pr-policy.yml`: `policy` | Local call |
| `embeddedos-org/.github/.github/workflows/linked-issue-policy.yml` | `@POLICY_COMMIT_SHA` (placeholder replaced by a full SHA at generation) | `templates/workflows/pr-policy.yml` | Yes, after rendering |

The header of `reusable-sbom.yml` states that its major-tag pins "will move to SHA pins with the org-wide Node-24 sweep".

### Runtimes, packages and tools

| Dependency | Reference used | Where it is declared | Used by |
| --- | --- | --- | --- |
| Python | `3.11` (`build-and-test`), `3.12` (`governance-tests`, `canon`); runner default `python3` elsewhere | `.github/workflows/ci.yml` | All scripts and tests |
| pytest, jsonschema, PyYAML | Names without versions | `.github/workflows/ci.yml` (`pip install` steps); `README.md` "Running the checks locally" | `tests/community/` |
| pytest-cov, gcovr; apt `gcc`, `cmake`, `make`, `gcovr` | Names without versions | `.github/workflows/ci.yml` job `build-and-test` | Installed; no step in this repository invokes them |
| cppcheck (apt) | Distribution package | `.github/workflows/ci.yml` job `security-scan` | Advisory static-analysis step |
| Node.js | `20` | `.github/workflows/ci.yml`, `.github/workflows/scheduled.yml` | markdownlint, linkinator |
| markdownlint-cli | Fetched by `npx --yes`, no version | `.github/workflows/ci.yml` job `markdownlint` | Markdown lint (config `.markdownlint.json`: default rules, `MD013` off) |
| linkinator | `@6` | `.github/workflows/scheduled.yml` | Live link crawl |
| GitHub REST and GraphQL APIs | Header `X-GitHub-Api-Version: 2022-11-28` | `scripts/check_pr_approval.py`, `scripts/validate_linked_issue.py`, `scripts/community_governance.py` | Reviews, closing issues, repository settings |
| `gh` CLI | Runner-provided | `.github/workflows/release.yml` | Release-branch update |
| `git`, `pip`, `curl` | Runner-provided | `.github/actions/install-eosim/action.yml`, `resolve_eosim_tag.py` | Tag check, install, wheel probe |
| EoSim | Default `3.0.2` (input `version`) | `.github/actions/install-eosim/action.yml` | install-eosim |
| CISA KEV catalog | CSV URL in the workflow | `.github/workflows/reusable-kev-scan.yml` | KEV scan |

### Vendored components

None. The repository vendors no third-party source; `audit-2026-05/` contains only this organisation's own scripts and records.

## Organisation repositories consumed and consuming

| Direction | Repository | What | Evidence |
| --- | --- | --- | --- |
| Consumed | EoSim | `install-eosim` clones a validated tag (default `3.0.2`) or installs a release wheel | `.github/actions/install-eosim/action.yml` |
| Consumed | embeddedos-org.github.io | Target of the weekly live link crawl | `.github/workflows/scheduled.yml` |
| Consuming | Every organisation repository (claimed) | Calls `reusable-workflow-guard.yml` from its `ci.yml` | Claimed in `README.md`; not verified. A GitHub code search on 2026-12-15 returned callers in eFirmware and eFlow only (GAP-22) |
| Consuming | EoSim, eLLM, eFlow | Call `reusable-server-json.yml` | Stated in `governance/workflows.json` (`exceptions[".github"]`); not verified from this repository |
| Consuming | EoStudio and eNI (through ebuild) | ebuild's `_reusable-orchestrator.yml`, allowed by an exception here | `governance/workflows.json` (`exceptions.ebuild`) |
| Consuming | Repositories rolled out by the generator | `pr-policy.yml` caller pinned to a policy commit; six Wiki pages | `templates/workflows/pr-policy.yml`, `wiki-templates/` |
| Consuming | Every organisation repository without its own copy | Community-health files and issue forms | `README.md` "Org profile and community defaults" |
| Design co-owners | embeddedos-stack, ebuild, EoSim, eSec, ePhysicalAI-PCB-Hardware-Designs, eFirmware, eos-health and the repositories listed in EI27, EI28, EI30, EI33 | Share EB:B13, EI01, EI04, EI06, EI10, EI16, EI18, EI27 to EI31, EI33 | Backlog `owner_repo` fields |
| Design dependency | The organisation design package | ADR register and contract index to be hosted here | Pull request [#44](https://github.com/embeddedos-org/.github/pull/44) |

## Dependency diagram

```mermaid
graph LR
  GH["embeddedos-org/.github"]
  ACTSHA["actions/checkout v4.2.2 and setup-python v5.6.0 (SHA pins)"]
  ACTTAG["actions/checkout, setup-python, setup-node, upload-artifact (major tags)"]
  ANC["anchore/sbom-action v0"]
  LYC["lycheeverse/lychee-action v2"]
  NPM["npm: markdownlint-cli (unversioned), linkinator 6"]
  PY["Python 3.11 and 3.12; pytest, jsonschema, PyYAML"]
  API["GitHub REST and GraphQL (2022-11-28)"]
  CISA["CISA KEV CSV"]
  EOSIM["EoSim tags (default 3.0.2)"]
  CALLERS["Calling repositories (eFirmware, eFlow found; others claimed)"]
  GH --> ACTSHA
  GH --> ACTTAG
  GH --> ANC
  GH --> LYC
  GH --> NPM
  GH --> PY
  GH --> API
  GH --> CISA
  GH --> EOSIM
  CALLERS -->|"uses: reusable workflows"| GH
```

## Licence notes

- Repository licence: MIT (`LICENSE`).
- `STANDARDS.md` states the organisation default (MIT for source, CC BY-SA 4.0 for documentation and books) and an exception for hardware schematics in ePhysicalAI-PCB-Hardware-Designs.
- Licences of the third-party actions and npm tools listed above are not recorded in this repository: not verified.

## Current state

Dependencies are resolved at run time from the references listed above; there is no lockfile in the repository. Eight action references are pinned by full SHA and the rest by major tag. No SBOM is generated for this repository itself; `reusable-sbom.yml` is opt-in for callers and this repository's own workflows do not call it.

## Target state (v10.2.1)

- Action references pinned by full commit SHA and hashed lockfiles, as listed in the EB:B13 acceptance criteria (shared with ebuild).
- The reusable SBOM and KEV workflows reused by producing repositories, with one named KEV owner (EB:B13).
- Callers of the reusable workflows are known from one inventory authority (EI01, OD-1), so a policy change can be checked against every consumer.
- The audited maturity label (Beta) is backed by the ADR-208 evidence floor, or the label is adjusted when maintainers ratify the floors (ADR-208 decision 4, EI16).

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-18 | Audited maturity is Beta; the ADR-208 proposed floor for Beta includes a signed release and simulation or hardware receipts for declared targets. This repository has tags but no GitHub release, no signing step and no receipts | Tags `v0.1.0`, `v1.0.0`; `gh release list -R embeddedos-org/.github` returned no releases on 2026-12-15; `.github/workflows/release.yml` has only `sync-release-branch` | EI16 ([#57](https://github.com/embeddedos-org/.github/issues/57)) |
| GAP-22 | `README.md` says every repository calls the workflow guard from its `ci.yml`; this cannot be verified from this repository | Code search found two callers; no inventory of callers exists | [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
