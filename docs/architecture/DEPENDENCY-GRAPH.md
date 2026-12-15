# .github: Dependency graph

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Build and runtime dependencies

The repository has no build system and no package manifest (no `pyproject.toml`, `requirements*.txt`, `package.json` or lockfile at d676dde). Its scripts use the Python standard library plus the packages below, and its workflows use GitHub Actions and tools fetched at run time.

| Dependency | Reference used | Where it is declared | Used by |
| --- | --- | --- | --- |
| Python | 3.11 (`build-and-test`), 3.12 (`governance-tests`, `canon`); runner default `python3` elsewhere | `.github/workflows/ci.yml` | All scripts and tests |
| pytest, jsonschema, PyYAML | Package names without versions | `.github/workflows/ci.yml` (`pip install` steps); `README.md` "Running the checks locally" | `tests/community/` |
| pytest-cov, gcovr; apt `gcc`, `cmake`, `make`, `gcovr` | Package names without versions | `.github/workflows/ci.yml` job `build-and-test` | Installed; no step in this repository invokes them |
| cppcheck (apt) | Distribution package | `.github/workflows/ci.yml` | Advisory static-analysis step |
| Node.js | 20 | `.github/workflows/ci.yml`, `.github/workflows/scheduled.yml` | markdownlint, linkinator |
| markdownlint-cli | Fetched by `npx --yes`, no version | `.github/workflows/ci.yml` job `markdownlint` | Markdown lint |
| linkinator | `@6` | `.github/workflows/scheduled.yml` | Live link crawl |
| `actions/checkout` | `v4` tag or a full commit SHA, per workflow file | `.github/workflows/*.yml` | Checkout |
| `actions/setup-python` | `v5` tag or a full commit SHA, per job | `.github/workflows/ci.yml` | Python setup |
| `actions/setup-node` | Major tag `v4` | `.github/workflows/ci.yml`, `.github/workflows/scheduled.yml` | Node setup |
| `actions/upload-artifact` | Major tag `v4` | `.github/workflows/ci.yml`, `.github/workflows/reusable-sbom.yml` | Artifacts |
| `anchore/sbom-action` | Major tag `v0` | `.github/workflows/reusable-sbom.yml` | SBOM generation |
| `lycheeverse/lychee-action` | Major tag `v2` | `.github/workflows/ci.yml` | Offline link check |
| GitHub REST and GraphQL APIs | REST API version header `2022-11-28` | `scripts/check_pr_approval.py`, `scripts/validate_linked_issue.py`, `scripts/community_governance.py` | Reviews, closing issues, repository settings |
| `gh` CLI | Runner-provided | `.github/workflows/release.yml` | Release-branch update |
| CISA KEV catalog | CSV URL in the workflow | `.github/workflows/reusable-kev-scan.yml` | KEV scan |

## Organisation repositories consumed and consuming

| Direction | Repository | What | Evidence |
| --- | --- | --- | --- |
| Consumed | EoSim | `install-eosim` clones a validated tag (default `3.0.2`) or installs a release wheel | `.github/actions/install-eosim/action.yml` |
| Consumed | embeddedos-org.github.io | Target of the weekly live link crawl | `.github/workflows/scheduled.yml` |
| Consuming | Every organisation repository (claimed) | Calls `reusable-workflow-guard.yml` from its `ci.yml` | Claimed in `README.md`; not verified. A GitHub code search on 2026-12-15 returned callers in eFirmware and eFlow only; the search index may be incomplete |
| Consuming | EoSim, eLLM, eFlow | Call `reusable-server-json.yml` | Stated in `governance/workflows.json` (`exceptions[".github"]`); not verified from this repository |
| Consuming | ebuild | Holds a workflow-file exception for a reusable orchestrator | `governance/workflows.json` (`exceptions.ebuild`) |
| Consuming | Repositories rolled out by the generator | `pr-policy.yml` caller pinned to a policy commit; six Wiki pages | `templates/workflows/pr-policy.yml`, `wiki-templates/` |
| Design co-owners | embeddedos-stack, ebuild, EoSim, eSec, ePhysicalAI-PCB-Hardware-Designs, eFirmware | Share EI01, EB:B13, EI04, EI06, EI10, EI16, EI18 | Backlog `owner_repo` fields |

## Dependency diagram

```mermaid
graph LR
  GH["embeddedos-org/.github"]
  ACT["GitHub Actions: checkout, setup-python, setup-node, upload-artifact"]
  ANC["anchore/sbom-action"]
  LYC["lycheeverse/lychee-action"]
  NPM["npm: markdownlint-cli, linkinator"]
  PY["Python 3 and pytest, jsonschema, PyYAML"]
  API["GitHub REST and GraphQL"]
  CISA["CISA KEV CSV"]
  EOSIM["EoSim tags"]
  CALLERS["Calling repositories (eFirmware, eFlow found; others claimed)"]
  GH --> ACT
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

Dependencies are resolved at run time from the references listed above; there is no lockfile in the repository. No SBOM is generated for this repository itself; `reusable-sbom.yml` is opt-in for callers and this repository's own workflows do not call it.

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
