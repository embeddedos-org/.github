# .github: Architecture document set

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

This directory is the architecture document set for `embeddedos-org/.github`, written to the organisation [architecture template](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture-template.md) as the **standard set** (all eight files, written from this repository's own code and scaled to its size). Every "Current state" statement cites a path that exists at commit d676dde. "Target state (v10.2.1)" statements cite the organisation ADR, contract, backlog item or open decision they come from. Nothing here is ratified.

## Role in the ecosystem

| Field | Value | Source |
| --- | --- | --- |
| Role | Org governance: ADR register, CI policy, canon check, inventory | Adoption map row `.github` |
| Layer or plane | The adoption map assigns no runtime layer (L1 to L10) and no engineering plane (EP0 to EP6). The repository supplies cross-cutting CI and governance policy: the zone Z5 pull-request CI identity, stage 7 (shared workflow guard, approval gate, reusable supply-chain workflows) and stage 12 (ADR register, templates, policy) of the end-to-end flow | [end-to-end flow](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md) |
| Audited maturity | Beta (Phase 1 audit, 2026-12-15). [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) and [ERROR-HANDLING.md](ERROR-HANDLING.md) record how this label compares with the ADR-208 proposed evidence floor | Adoption map |
| Public audit ID cited by the adoption map | GH-02 (registry correctness) | Adoption map |
| What the repository is today | Organisation profile, default community-health files, issue and pull request templates, reusable workflows, the workflow allowlist, the repository registry and governance scripts. It holds no product source code (`README.md`, `AGENTS.md`) | `README.md` |

```mermaid
flowchart LR
  GH["embeddedos-org/.github (governance)"]
  REPOS["Organisation repositories (33 on 2026-12-15)"]
  STAGE7["Stage 7: release (guard, gate, SBOM and KEV workflows)"]
  STAGE12["Stage 12: feedback and change (ADR register, templates, policy)"]
  Z5["Zone Z5: pull-request CI identity"]
  GH -->|"reusable workflows, allowlist, templates"| REPOS
  GH --> STAGE7
  GH --> STAGE12
  GH --> Z5
```

## Audited maturity

**Beta** (Phase 1 audit, 2026-12-15, as printed in the adoption map). The repository has tags `v0.1.0` and `v1.0.0` but no GitHub release, signing step or receipts, so the evidence named by the ADR-208 proposed Beta floor is not present; see GAP-18 in [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md#gaps).

## Document index

| File | Content |
| --- | --- |
| [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) | Purpose, scope, context diagram, delivery targets |
| [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) | Components, public interfaces (reusable workflows, scripts, policy files), extension points |
| [DATA-FLOW.md](DATA-FLOW.md) | Policy files, registry, templates, events and reports; persistence; evidence produced |
| [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) | Actions, tools, Python packages, organisation repositories consumed and consuming |
| [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Entry points, workflow sequences, place in the end-to-end flow |
| [ERROR-HANDLING.md](ERROR-HANDLING.md) | Exit codes, fail-closed behaviour, pass, fail and not run (ADR-208) |
| [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) | Assets, trust boundaries, controls present and controls the design requires |

## Organisation ADRs

The org ADR register is proposed to live in this repository under `decisions/`. At d676dde that directory does not exist on master; it arrives with pull request [#44](https://github.com/embeddedos-org/.github/pull/44) (issue [#43](https://github.com/embeddedos-org/.github/issues/43)).

| ADR | Relation (adoption map) | Repository consequence (ADR ratification table) | Ratification status at d676dde |
| --- | --- | --- | --- |
| [ADR-205](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-205-separate-draft-evidence-generation-signing-and-field-authority.md) | Ratify (R), CI and signing separation clause | Release and signing separation in reusable `release.yml` rules | Not ratified; no `decisions/RATIFY-ADR-205.md` |
| [ADR-208](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-208-typed-evidence-per-target-operation-and-artifact.md) | Reference (ref) | Claim-evidence check in the shared `docs.yml` lane | Not recorded; no `decisions/RATIFY-ADR-208.md` |
| [ADR-210](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-210-maintenance-records-now-support-declaration-later.md) | Reference (ref) | Owner field in the organisation inventory; release reviewer rule in the approval gate | Not recorded; no `decisions/RATIFY-ADR-210.md` |

The ADR register also names this repository as the home of ADR-201 to ADR-210 and in the verification rows of ADR-203 (inventory drift check, contract index lint, workflow guard). Those rows are listed as target state in [EXECUTION-FLOW.md](EXECUTION-FLOW.md).

## Contracts produced and consumed

The [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv) names `.github` as neither producer nor consumer of any contract. It names this repository as the interim home of the contract index itself until open decision OD-4 names a permanent home (EC10 authority column; EC17 and EC18 name "contract index" as their home).

Contracts touched through backlog items this repository co-owns:

| Contract | Through | What this repository supplies |
| --- | --- | --- |
| EC05 Build plan / task/result | EI06 | Allowlisted workflow files that the build-tool release lane must use |
| EC06 Test receipt | EI04, EI16, EI18 | Shared CI lanes, the evidence-store and CI-hygiene rules |
| EC07 Component release | EB:B13 | Reusable SBOM and KEV workflows; release rules |
| EC08 Stack lock / coherent release | EB:B13 | Release rules applied by producing repositories |
| EC09 Programming and installation | EI10 | Separation of pull-request CI identity from signing and programming authority |
| EC12 Maintenance and support record | EB:B18 | Compatibility and LTS governance policy |

## Backlog items owned

| Item | Title | Ownership | GitHub issue |
| --- | --- | --- | --- |
| EB:B13 | Secure release and PR evidence | Co-owner with ebuild | [embeddedos-org/ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563) |
| EB:B18 | Compatibility and LTS governance | Primary | [embeddedos-org/.github#55](https://github.com/embeddedos-org/.github/issues/55) |
| EI01 | Authoritative repo/stack identity and aliases | Co-owner with embeddedos-stack and embeddedos-org | [embeddedos-org/embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66) |
| EI04 | Test evidence semantics before promotion | Co-owner with EoSim and ebuild | [embeddedos-org/EoSim#191](https://github.com/embeddedos-org/EoSim/issues/191) |
| EI06 | Independent build-tool release lane | Co-owner with ebuild | [embeddedos-org/ebuild#569](https://github.com/embeddedos-org/ebuild/issues/569) |
| EI10 | Separated build/maintenance/factory/runtime authorities | Co-owner with eSec, ePhysicalAI-PCB-Hardware-Designs and eFirmware | [embeddedos-org/eSec#22](https://github.com/embeddedos-org/eSec/issues/22) |
| EI15 | G0 security track via private advisories | Primary | [embeddedos-org/.github#56](https://github.com/embeddedos-org/.github/issues/56) |
| EI16 | Claims and evidence cleanup | Primary (with seven other repositories) | [embeddedos-org/.github#57](https://github.com/embeddedos-org/.github/issues/57) |
| EI18 | Evidence store and CI hygiene | Primary (with four other repositories) | [embeddedos-org/.github#58](https://github.com/embeddedos-org/.github/issues/58) |

## Repository-local ADRs

None. At d676dde the repository has no `docs/adr/` and no `decisions/` directory. `audit-2026-05/` is a frozen historical audit record, not a decision log (`README.md`, `AGENTS.md`).

## Organisation design

- Package: <https://github.com/embeddedos-org/.github/tree/master/docs/ecosystem>
- End-to-end flow: <https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md>
- Adoption map: <https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/adoption-map.md>
- Adoption issue: [embeddedos-org/.github#59](https://github.com/embeddedos-org/.github/issues/59)
- Backlog issues: [ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563), [.github#55](https://github.com/embeddedos-org/.github/issues/55), [embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66), [EoSim#191](https://github.com/embeddedos-org/EoSim/issues/191), [ebuild#569](https://github.com/embeddedos-org/ebuild/issues/569), [eSec#22](https://github.com/embeddedos-org/eSec/issues/22), [.github#56](https://github.com/embeddedos-org/.github/issues/56), [.github#57](https://github.com/embeddedos-org/.github/issues/57), [.github#58](https://github.com/embeddedos-org/.github/issues/58)

The package links resolve once pull request [#44](https://github.com/embeddedos-org/.github/pull/44) merges. Until then the package is on branch `docs/ecosystem-v10-2-1`.

## How to keep the set current

1. When a change touches `.github/workflows/`, `governance/`, `scripts/` or `templates/`, update the matching file here in the same pull request.
2. Re-verify every cited path and update the "Last verified against" line to the new master commit.
3. Run the repository's markdownlint configuration (`.markdownlint.json`) and `python3 scripts/check-product-canon.py`; both scan these files in `ci.yml`.
4. When a gap closes, remove its row and cite the evidence (workflow job, test or file) in the "Current state" section instead.
5. Keep security findings out of these files (see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md)).

## Current state

The repository has no architecture set before this one. Documentation of the current design is spread across `README.md`, `AGENTS.md`, `STANDARDS.md`, `governance/README.md` and the header comments of each file in `.github/workflows/`.

## Target state (v10.2.1)

The repository hosts the org ADR register in `decisions/`, the organisation design package and interim contract index in `docs/ecosystem/` (until OD-4), ratification records for ADR-205, ADR-208 and ADR-210, and this architecture set kept current with the code (adoption map; issue [#59](https://github.com/embeddedos-org/.github/issues/59)).

## Gap tracking

The gaps in this set that no existing backlog item covered are tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) (one checklist; P1 gaps have their own linked issues). Organisation-level gaps found in the same pass became backlog items EI27 to EI35 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml).

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-01 | The org ADR register (`decisions/`), the design package and the architecture template (`docs/ecosystem/`) are not on master | `decisions/` and `docs/ecosystem/` do not exist at d676dde; adoption map says this repository hosts the register and the template | [#43](https://github.com/embeddedos-org/.github/issues/43) (pull request #44) |
| GAP-02 | No ratification or reference records for ADR-205 (R), ADR-208 (ref) and ADR-210 (ref) | No `decisions/RATIFY-ADR-20*.md` at d676dde | [#59](https://github.com/embeddedos-org/.github/issues/59) |
