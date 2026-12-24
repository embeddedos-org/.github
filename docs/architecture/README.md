# .github: Architecture document set

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

This directory is the architecture document set for `embeddedos-org/.github`, written to the organisation [architecture template](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture-template.md) as the **standard set** (all eight files, written from this repository's own code and scaled to its size). Every "Current state" statement cites a path that exists at commit d676dde. "Target state (v10.2.1)" statements cite the organisation ADR, contract, backlog item or open decision they come from. Nothing here is ratified.

## Role in the ecosystem

| Field | Value | Source |
| --- | --- | --- |
| Role | Org governance: ADR register, CI policy, canon check, inventory | Adoption map row `.github` |
| Layer or plane | The adoption map assigns no runtime layer (L0 to L10) and no engineering plane (EP0 to EP6); EI30 asks that every repository get one. The design places the repository's reusable workflows as the pull-request CI identity in zone Z5, and gives it roles in the CI-lanes convention, stage 7 (shared workflow guard, approval gate, reusable supply-chain workflows) and stage 12 (ADR register, templates, policy) of the end-to-end flow | [end-to-end flow](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md); EI30 ([#62](https://github.com/embeddedos-org/.github/issues/62)) |
| Catalog cluster | Build/SDK/CI (with ebuild and EoStudio); service family F, developer infrastructure (with ebuild and EoSim) | [component catalog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/component-catalog.md) |
| Audited maturity | Beta (Phase 1 audit, 2026-12-15). [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) and [ERROR-HANDLING.md](ERROR-HANDLING.md) record how this label compares with the ADR-208 proposed evidence floor | Adoption map |
| Public audit ID cited by the adoption map | GH-02 (registry correctness) | Adoption map |
| What the repository is today | Organisation profile, default community-health files, issue and pull request templates, reusable workflows, the workflow allowlist, the repository registry and governance scripts. It holds no product source code (`README.md`, `AGENTS.md`) | `README.md` |

```mermaid
flowchart LR
  GH["embeddedos-org/.github (governance)"]
  REPOS["Organisation repositories (33 on 2026-12-15)"]
  CILANES["CI lanes convention: seven-file allowlist, approval gate"]
  STAGE7["Stage 7: release (guard, gate, SBOM and KEV workflows)"]
  STAGE12["Stage 12: feedback and change (ADR register, templates, policy)"]
  Z5["Zone Z5: pull-request CI identity"]
  GH -->|"reusable workflows, allowlist, templates"| REPOS
  GH --> CILANES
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
| [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) | Sixteen subsystems, each with path, responsibility, interface, internal structure, dependencies and tests; component diagram |
| [DATA-FLOW.md](DATA-FLOW.md) | Data objects and formats, flow-matrix rows, engineering flows without a flow ID, persistence, evidence produced |
| [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) | Actions with exact pins, tools, Python packages, organisation repositories consumed and consuming |
| [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Entry points, job graphs, ADR verification rows assigned here, place in diagrams 05, 07 and 08 and in the end-to-end stages |
| [ERROR-HANDLING.md](ERROR-HANDLING.md) | Exception types and exit codes per script, timeouts, pass, fail and not run (ADR-208) |
| [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) | Assets, zone Z5, forbidden flows to deny, controls present and controls the design requires |

### In-repository design documents

The repository has no `docs/adr/` or `decisions/` directory at d676dde, so it has no repository-local ADRs. These documents describe design or policy and are reconciled with this set:

| Document | What it says | Relation to this set and the v10.2.1 design |
| --- | --- | --- |
| [`README.md`](../../README.md) | Repository purpose, reusable building blocks, checks, allowlist, governance tooling | Agrees, except two current-state claims (36 tests; every repository calls the guard), tracked in [#64](https://github.com/embeddedos-org/.github/issues/64) as GAP-20 and GAP-22. Its "org and public layer" wording has no equivalent in the design (EI30) |
| [`AGENTS.md`](../../AGENTS.md) | Purpose, layout, change rules, validation | Agrees on the change rules (allowlist, approval gate, SHA pins). Its validation command conflicts with the CI test runner (GAP-29) |
| [`STANDARDS.md`](../../STANDARDS.md) | Tag scheme, release model, framework list, assertion rule, inherited files | Partly agrees: the assertion rule matches ADR-208 decision 6 and EI16. Conflicts: 13 canonical repositories against 33 (GAP-06); a listed file that does not exist (GAP-21). The rolling `release` branch model has no place in the stage 7 release lane (GAP-30) |
| [`governance/README.md`](../../governance/README.md) | The registry is "the authoritative inventory"; exact automation allowlist; validation command | Conflicts with the design, which treats the registry as one candidate under OD-1 (GAP-04, tracked by EI01); validation command as GAP-29 |
| [`docs/knowledge-base-standard.md`](../../docs/knowledge-base-standard.md) | The `llms.txt` pair standard and its drift check | Not placed in the design (GAP-23, EI33); format has no contract row (GAP-26) |
| [`docs/install-eosim-standard.md`](../../docs/install-eosim-standard.md) | install-eosim is the organisation EoSim setup action | Not placed in the design (GAP-23, EI33) |
| [`docs/reusable-server-json-standard.md`](../../docs/reusable-server-json-standard.md) | The `server.json` check is the organisation standard | Not placed in the design (GAP-23, EI33); format has no contract row (GAP-26) |
| [`docs/mcp-api-layer-audit.md`](../../docs/mcp-api-layer-audit.md) | Dated audit (2026-10-24) of MCP and API surfaces; names a gateway owner | Superseded as a placement source by architecture.md (L8, zone Z3, `eos-mcpd`); conflicts on the gateway owner (GAP-28) |
| [`.github/actions/install-eosim/README.md`](../../.github/actions/install-eosim/README.md) | Usage and migration notes for the action | Agrees with `action.yml` and this set |
| [`audit-2026-05/README-contract.md`](../../audit-2026-05/README-contract.md) and the rest of `audit-2026-05/` | May 2026 README contract and audit record | Superseded: frozen record (`AGENTS.md`); names workflow files that `ci.yml` and `release.yml` have since absorbed |
| [`SECURITY.md`](../../SECURITY.md) | Private reporting channel, supported-versions table, response timelines, per-repository policies | Agrees on the private reporting channel. Conflicts with ADR-210, which declares support only after qualification and promises no term yet (GAP-17, EB:B18) |
| [`profile/README.md`](../../profile/README.md) | Organisation front page: "13 canonical product repositories"; points to `governance/repositories.json` as the full repository list | Conflicts: 13 canonical repositories against 33 (GAP-06); the inventory authority is still open under OD-1 (GAP-04, EI01) |
| [`CONTRIBUTING.md`](../../CONTRIBUTING.md) | Organisation-wide contribution expectations, including "13 product repos / 14 reference books" locked by the canon check; local lint and link commands | Conflicts on the canonical count (GAP-06); the other expectations agree |
| [`COMMUNITY.md`](../../COMMUNITY.md), [`CODE_OF_CONDUCT.md`](../../CODE_OF_CONDUCT.md) | Which surface to use (issues, discussions, projects, Wiki, pull requests with a same-repository closing reference); conduct | Agrees: the pull-request rule matches the linked-issue policy (COMPONENT-DESIGN subsystem 3) |
| [`wiki-templates/`](../../wiki-templates/) and [`docs/wiki/`](../../docs/wiki/) | Six Wiki pages and their rendered copy | Agrees; the rendered copy matches the templates (COMPONENT-DESIGN subsystem 13) |

### Subsystem coverage

| Subsystem | Path | Where it is described | Status |
| --- | --- | --- | --- |
| Workflow allowlist and guard | `governance/workflows.json`, `scripts/check_workflow_allowlist.py`, `.github/workflows/reusable-workflow-guard.yml` | [COMPONENT-DESIGN §1](COMPONENT-DESIGN.md#1-workflow-allowlist-and-guard), EXECUTION-FLOW, SECURITY-ARCHITECTURE | Described |
| Pull-request approval gate | `scripts/check_pr_approval.py`, `.github/workflows/reusable-approval-gate.yml` | [COMPONENT-DESIGN §2](COMPONENT-DESIGN.md#2-pull-request-approval-gate), ERROR-HANDLING, SECURITY-ARCHITECTURE | Described |
| Linked-issue policy | `scripts/validate_linked_issue.py`, `.github/workflows/linked-issue-policy.yml`, `templates/workflows/pr-policy.yml` | [COMPONENT-DESIGN §3](COMPONENT-DESIGN.md#3-linked-issue-policy), ERROR-HANDLING | Described |
| Repository registry | `governance/repositories.json`, `governance/repositories.schema.json`, `governance/README.md` | [COMPONENT-DESIGN §4](COMPONENT-DESIGN.md#4-repository-registry), DATA-FLOW | Described |
| Governance auditor and generator | `scripts/community_governance.py` | [COMPONENT-DESIGN §5](COMPONENT-DESIGN.md#5-governance-auditor-and-generator), DATA-FLOW, ERROR-HANDLING | Described |
| Product canon check | `scripts/check-product-canon.py` | [COMPONENT-DESIGN §6](COMPONENT-DESIGN.md#6-product-canon-check) | Described |
| Knowledge-base drift check | `scripts/check-llms-drift.py`, `docs/knowledge-base-standard.md` | [COMPONENT-DESIGN §7](COMPONENT-DESIGN.md#7-knowledge-base-drift-check) | Described; no design home (GAP-23) |
| Supply-chain workflows | `.github/workflows/reusable-sbom.yml`, `.github/workflows/reusable-kev-scan.yml` | [COMPONENT-DESIGN §8](COMPONENT-DESIGN.md#8-supply-chain-workflows), DATA-FLOW | Described |
| `server.json` check | `.github/workflows/reusable-server-json.yml`, `docs/reusable-server-json-standard.md` | [COMPONENT-DESIGN §9](COMPONENT-DESIGN.md#9-serverjson-check) | Described; no design home (GAP-23) |
| EoSim installer action | `.github/actions/install-eosim/`, `docs/install-eosim-standard.md` | [COMPONENT-DESIGN §10](COMPONENT-DESIGN.md#10-eosim-installer-action), ERROR-HANDLING | Described; no design home (GAP-23) |
| Repository CI and release lanes | `.github/workflows/ci.yml`, `pr-policy.yml`, `scheduled.yml`, `release.yml` | [COMPONENT-DESIGN §11](COMPONENT-DESIGN.md#11-repository-ci-and-release-lanes), EXECUTION-FLOW | Described |
| Community defaults and intake | `profile/`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `COMMUNITY.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/CODEOWNERS`, `funding.json` | [COMPONENT-DESIGN §12](COMPONENT-DESIGN.md#12-community-defaults-and-intake), SECURITY-ARCHITECTURE | Described |
| Wiki templates and snapshot | `wiki-templates/`, `docs/wiki/` | [COMPONENT-DESIGN §13](COMPONENT-DESIGN.md#13-wiki-templates-and-snapshot) | Described |
| Standards and guidance documents | `STANDARDS.md`, `README.md`, `AGENTS.md`, `docs/mcp-api-layer-audit.md` | [COMPONENT-DESIGN §14](COMPONENT-DESIGN.md#14-standards-and-guidance-documents), [reconciliation table](#in-repository-design-documents) | Described |
| Test suites and runner | `tests/`, `run_all_tests.py`, `.coveragerc`, `codecov.yml`, `docs/screenshots/` | [COMPONENT-DESIGN §15](COMPONENT-DESIGN.md#15-test-suites-and-runner), ERROR-HANDLING | Described |
| Historical audit record | `audit-2026-05/` | [COMPONENT-DESIGN §16](COMPONENT-DESIGN.md#16-historical-audit-record) | Described; frozen; no design home |
| Architecture set | `docs/architecture/` | This file | Described |

## Design-flow traceability

One row per design element that names this repository, or that the repository implements. Status is one of implemented, partial, not implemented or not applicable. Register IDs are written bare (for example C09); baseline flow-matrix flows are written "flow Fnn". Register entries F01, F05 and F07 are capability-register rows, not flows.

```mermaid
flowchart LR
  subgraph Design["v10.2.1 design flow material"]
    CAT["Catalog: Build/SDK/CI"]
    REG["Register: C09, F01, F05, F07, K06, S2-21, S2-23, S2-30, S2-36, S2-37, HW32, V1023, V1032, V1034"]
    FLW["Flows: flow F24, flow F25, flow F31"]
    DIA["Diagrams 00, 01, 02, 04, 05, 07, 08; baseline 07, 08"]
    STG["Stages: CI lanes, 2-4-5 authority row, 7, 12; gate G0"]
  end
  subgraph Repo[".github at d676dde"]
    GUARD["Allowlist guard"]
    GATE["Approval gate"]
    SUP["SBOM and KEV workflows"]
    CANON["Canon check"]
    TPL["Templates and intake"]
  end
  CAT --> GUARD
  CAT --> GATE
  REG --> SUP
  REG --> CANON
  FLW -.->|"deny flow F31: no keys here"| GATE
  STG --> TPL
  DIA -.->|"register and index nodes not on master"| Repo
```

| Design element | Kind | Status | Evidence or reason |
| --- | --- | --- | --- |
| Build/SDK/CI ("pinned source/toolchain -> artifact, report, bindings"; acceptance "native parity, protected signing and reproducibility") | Catalog cluster | Partial | CI policy implemented: `governance/workflows.json`, `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/reusable-approval-gate.yml`. Protected signing and reproducibility are not implemented here (EB:B13, EI06) |
| Service family F, developer infrastructure (ebuild, EoSim, .github) | Catalog mapping | Partial | Same evidence as Build/SDK/CI; `.github/actions/install-eosim/` supports the EoSim side |
| Specifications/composer (contract/schema home OD-4 + embeddedos-stack) | Catalog cluster | Not implemented | The interim contract index is to be hosted here; `docs/ecosystem/contracts/` is absent at d676dde (GAP-03, pull request [#44](https://github.com/embeddedos-org/.github/pull/44)) |
| Support/retirement (release/support authority) | Catalog cluster | Not implemented | EB:B18 (primary owner `.github`) has no policy file here; `funding.json` lists funding channels, not a support term (GAP-17) |
| Other catalog clusters (silicon to fleet, domain packages, simulation/HIL) | Catalog clusters | Not applicable | Runtime, hardware and simulation homes are other repositories; this repository has no runtime or hardware code (`README.md`) |
| C09 eVuln (owner ".github/ebuild; security maintainers", G0) | Register | Partial | Intake: `SECURITY.md`, `.github/ISSUE_TEMPLATE/config.yml`; dependency inventory: opt-in `.github/workflows/reusable-sbom.yml`, `.github/workflows/reusable-kev-scan.yml`. Tracing a vulnerability to the affected release and remediation decision: not implemented; no backlog item names C09 (GAP-31) |
| F01 eCI (".github + ebuild", G0) | Register | Partial | Allowlist and approval gate implemented; actions pinned by full SHA in some jobs only (DEPENDENCY-GRAPH); "fail on missing tests or wrong target architecture" not implemented (EI28, EB:B13) |
| F05 eSBOM ("ebuild + .github", G3) | Register | Partial | `.github/workflows/reusable-sbom.yml` emits CycloneDX and SPDX for a path; target-specific inventory, AI inventory, rights and validation against the artifact are not implemented (EB:B13) |
| F07 eTest ("EoSim + .github + component tests", G0) | Register | Partial | 64 real tests in `tests/community/`; placeholder suites in `tests/functional/`, `tests/performance/`, `tests/simulation/`; no evidence published per commit (EI18, EI28, EI04) |
| K06 eCompliance (".github/stack evidence ledger; eSec", G5) | Register | Not implemented | No evidence ledger here; `STANDARDS.md` holds only the assertion rule (EI18 names the evidence store; GAP-31) |
| S2-21 eCI (refines F01) | Register | Partial | As F01 |
| S2-23 eTest (refines F07, F08) | Register | Partial | As F07; the hardware-in-loop part belongs to EoSim and the hardware lab |
| S2-30 eCompliance (refines F05, C09, K06) | Register | Partial | As F05, C09 and K06 |
| S2-36 eAudit (refines C12, K06) | Register | Not implemented | The audit sink is eSec and eDB; the `.github` part is the K06 ledger, not implemented |
| S2-37 eVuln (refines C09) | Register | Partial | As C09 |
| HW32 Separation of development and production authority (".github/ebuild/eSec", G0, G7) | Register | Partial | `scripts/check_pr_approval.py` separates contribution from CI/CD; no workflow here signs or holds release authority (`.github/workflows/`); release-reviewer rule not implemented (GAP-15, EB:B13) |
| V1023 Secure supply-chain evidence ("ebuild/.github", G0, G4, G7) | Register | Partial | Opt-in SBOM and KEV workflows; partial SHA pinning; no signer or consumer verification (EB:B13) |
| V1032 Public claims and repository maturity truth (".github/public portals", G0, G7) | Register | Partial | `scripts/check-product-canon.py` enforces names and counts in Markdown and HTML; claim-evidence check not implemented (GAP-07, EI16); canon counts disagree with the design (GAP-06) |
| V1034 Engineering agents and release authority ("EoStudio/.github/ebuild", G0, G4) | Register | Partial | Approval gate holds pull-request CI/CD until an approving review; agent work logs, branch ownership and independent CI artifacts not implemented (EB:B13, EI10) |
| Roadmap T05 (G0: CI, artifact and evidence receipts, coding-agent governance) | Roadmap row | Partial | Mapped by the backlog to EB:B13, EI04 and EI18; evidence as F01 and F07 |
| flow F24 (Z5 CI to Z5 independent signer, candidate and evidence) | Flow, produce | Not implemented | `.github/workflows/release.yml` has only `sync-release-branch`; no candidate or evidence intake (EB:B13, EI27) |
| flow F25 (Z5 independent signer to Z6 artifact service) | Flow, carry | Not implemented | No signer here; the signing-policy owner is OD-11 (`.github` release rules or eSec) |
| flow F31 (forbidden: Z5 coding agent or CI identity to production signing key) | Flow, deny | Partial | No signing keys or signing steps in `.github/workflows/`; the ADR-205 guard check that signing appears only in `release.yml` is not implemented (GAP-14, EB:B13) |
| flow F28, F29, F30, F32, F33, F34 (forbidden runtime flows) | Flow, deny | Not applicable | Zones Z0 to Z4 and Z6 only; no runtime component here |
| flow F01 to F23, F26, F27 | Flow | Not applicable | Runtime flows between zones Z0 to Z4 and Z6 |
| Approval-gated pull-request CI and policy fetch at `policy_ref` | Engineering flow without a flow ID | Implemented, unplaced | `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/linked-issue-policy.yml`; no flow-matrix row (GAP-25) |
| `diagrams/00-end-to-end-flow.mmd`: subgraph EPLANE "zone Z5"; nodes G0, S7, REL, S12 | Diagram | Partial | Z5 CI identity implemented; G0 inventory and claim checks not implemented (GAP-05, GAP-07); REL needs release rules (GAP-14); S12 templates exist, ADR register absent (GAP-01) |
| `diagrams/01-ecosystem.mmd`: REL "Release: independent approval and signing in allowlisted release.yml"; TRI | Diagram | Partial | Allowlist implemented; signing not implemented (GAP-14) |
| `diagrams/02-ownership-and-dependencies.mmd`: ADR "Org ADR register"; SPEC "Contract index: interim .github" | Diagram | Not implemented | `decisions/` and `docs/ecosystem/contracts/` absent at d676dde (GAP-01, GAP-03) |
| `diagrams/04-hardware-authorization.mmd`: SIGN "Independent product release policy passes?" | Diagram | Not implemented | Policy owner is OD-11; no release policy here |
| `diagrams/05-build-dag.mmd`: REL "Release candidate + SBOM + provenance"; APPROVE | Diagram | Partial | SBOM workflow exists; provenance and independent signature do not (EXECUTION-FLOW) |
| `diagrams/07-update-feedback.mmd`: ISSUE, TEST "Build, affected tests and evidence in allowlisted workflows", APPROVE | Diagram | Partial | Issue forms, linked-issue policy and allowlist exist; evidence and release signature do not (EXECUTION-FLOW) |
| `diagrams/08-qualification-lanes.mmd`: E0 "G0: inventory, contracts, ownership, security track EI15, claims EI16"; REL "EI06" | Diagram | Not implemented | Inventory drift, claim-evidence and EI15 records are absent (GAP-05, GAP-07, GAP-19); EI06 co-owned |
| `baseline/diagrams/07-engineering.mmd`: A "Architecture and ADR", V "Review and CI tests", K "Independent signer" | Diagram | Partial | V implemented by the gate and guard; A and K not implemented here |
| `baseline/diagrams/08-gates.mmd`: G0 "Truth G0" | Diagram | Partial | As diagram 08 E0 |
| `diagrams/03`, `06`, `09`; `baseline/diagrams/01` to `06` | Diagrams | Not applicable | Adoption journeys, runtime, storage and hardware views name no `.github` node |
| CI lanes convention | Stage | Implemented | `governance/workflows.json`, `scripts/check_workflow_allowlist.py`, `scripts/check_pr_approval.py` |
| Stages 2, 4, 5: "Pull-request CI identity" authority row | Stage | Implemented | `.github/workflows/reusable-approval-gate.yml`; this repository's `ci.yml` uses it |
| Stage 7: release | Stage | Partial | Guard, gate, SBOM and KEV workflows exist; release rules and signing separation are target state (GAP-14) |
| Stage 12: feedback and change | Stage | Partial | `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `templates/`; ADR register, inventory drift and claim check absent (GAP-01, GAP-05, GAP-07) |
| Gate G0 truth gate | Gate | Partial | Canon check exists; inventory, owners and claim checks absent |
| EC05 build plan (consumer "CI lanes") | Contract | Not applicable today | No workflow here consumes an ebuild build plan |
| EC06 test receipt | Contract | Not implemented | Shared lanes emit no receipts (GAP-13, EI18, EI28) |
| EC07 component release | Contract | Not implemented | EI27 makes `.github` maintainers owners of the shared release workflow; `release.yml` produces no component manifest |
| EC10, EC17, EC18 (interim index home) | Contract | Not implemented | The index file is not on master (GAP-03) |
| EC12 maintenance and support record | Contract | Not implemented | EB:B18 policy absent (GAP-17) |
| Interfaces this repository defines for other repositories | Contract | Not placed | No contract-index row (GAP-26) |

## Organisation ADRs

The org ADR register is proposed to live in this repository under `decisions/`. At d676dde that directory does not exist on master; it arrives with pull request [#44](https://github.com/embeddedos-org/.github/pull/44) (issue [#43](https://github.com/embeddedos-org/.github/issues/43)).

| ADR | Relation (adoption map) | Repository consequence (ADR ratification table) | Ratification status at d676dde |
| --- | --- | --- | --- |
| [ADR-205](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-205-separate-draft-evidence-generation-signing-and-field-authority.md) | Ratify (R), CI and signing separation clause | Release and signing separation in reusable `release.yml` rules | Not ratified; no `decisions/RATIFY-ADR-205.md` |
| [ADR-208](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-208-typed-evidence-per-target-operation-and-artifact.md) | Reference (ref) | Claim-evidence check in the shared `docs.yml` lane | Not recorded; no `decisions/RATIFY-ADR-208.md` |
| [ADR-210](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-210-maintenance-records-now-support-declaration-later.md) | Reference (ref) | Owner field in the organisation inventory; release reviewer rule in the approval gate | Not recorded; no `decisions/RATIFY-ADR-210.md` |

ADR-201 to ADR-210 name this repository as their home. The verification sections of ADR-201, ADR-203, ADR-204, ADR-205, ADR-206, ADR-208, ADR-209 and ADR-210 also assign checks to `.github` workflow files; [EXECUTION-FLOW.md](EXECUTION-FLOW.md#adr-verification-rows-assigned-to-this-repository) lists every row with its status.

## Contracts produced and consumed

The [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv) names `.github` as neither producer nor consumer of any contract. It names this repository as the interim home of the index itself until open decision OD-4 names a permanent home (EC10 authority column; EC17, EC18 and EC19 name "contract index" as their authority).

Contracts touched through backlog items this repository co-owns:

| Contract | Through | What this repository supplies |
| --- | --- | --- |
| EC05 Build plan / task/result | EI06 | Allowlisted workflow files that the build-tool release lane must use |
| EC06 Test receipt | EI04, EI16, EI18, EI28 | Shared CI lanes, the evidence-store and CI-hygiene rules, typed not-run reporting |
| EC07 Component release | EB:B13, EI27 | Reusable SBOM and KEV workflows; the shared release workflow and its rules |
| EC08 Stack lock / coherent release | EB:B13 | Release rules applied by producing repositories |
| EC09 Programming and installation | EI10 | Separation of pull-request CI identity from signing and programming authority |
| EC12 Maintenance and support record | EB:B18 | Compatibility and LTS governance policy |
| EC01, EC03, EC14 | EI29 | Co-owner of contract-index coverage for unlisted interfaces |

The cross-repository interfaces this repository defines (reusable workflow inputs and outputs, the allowlist policy, the `server.json` and `llms.txt` formats) have no contract row (GAP-26).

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
| EI27 | Component release-lane conformance | Listed first; ".github maintainers for the shared release workflow" | [embeddedos-org/.github#60](https://github.com/embeddedos-org/.github/issues/60) |
| EI28 | Typed results and not-run reporting in component repositories | Listed first; ".github maintainers for shared CI templates" | [embeddedos-org/.github#61](https://github.com/embeddedos-org/.github/issues/61) |
| EI29 | Contract index coverage for unlisted interfaces | Co-owner with embeddedos-stack | [embeddedos-org/embeddedos-stack#71](https://github.com/embeddedos-org/embeddedos-stack/issues/71) |
| EI30 | Trust-zone and plane placement for unplaced components | Listed first | [embeddedos-org/.github#62](https://github.com/embeddedos-org/.github/issues/62) |
| EI31 | Domain-package (L10) integration path | Co-owner ("`.github` design maintainers") | [embeddedos-org/eos-health#114](https://github.com/embeddedos-org/eos-health/issues/114) |
| EI33 | Owners for unassigned components and tracks | Listed first | [embeddedos-org/.github#63](https://github.com/embeddedos-org/.github/issues/63) |

## Repository-local ADRs

None. At d676dde the repository has no `docs/adr/` and no `decisions/` directory. `audit-2026-05/` is a frozen historical audit record, not a decision log (`README.md`, `AGENTS.md`).

## Organisation design

- Package: <https://github.com/embeddedos-org/.github/tree/master/docs/ecosystem>
- End-to-end flow: <https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md>
- Adoption map: <https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/adoption-map.md>
- Adoption issue: [embeddedos-org/.github#59](https://github.com/embeddedos-org/.github/issues/59)
- Backlog issues: [ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563), [.github#55](https://github.com/embeddedos-org/.github/issues/55), [embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66), [EoSim#191](https://github.com/embeddedos-org/EoSim/issues/191), [ebuild#569](https://github.com/embeddedos-org/ebuild/issues/569), [eSec#22](https://github.com/embeddedos-org/eSec/issues/22), [.github#56](https://github.com/embeddedos-org/.github/issues/56), [.github#57](https://github.com/embeddedos-org/.github/issues/57), [.github#58](https://github.com/embeddedos-org/.github/issues/58), [.github#60](https://github.com/embeddedos-org/.github/issues/60), [.github#61](https://github.com/embeddedos-org/.github/issues/61), [embeddedos-stack#71](https://github.com/embeddedos-org/embeddedos-stack/issues/71), [.github#62](https://github.com/embeddedos-org/.github/issues/62), [eos-health#114](https://github.com/embeddedos-org/eos-health/issues/114), [.github#63](https://github.com/embeddedos-org/.github/issues/63)

The package links resolve once pull request [#44](https://github.com/embeddedos-org/.github/pull/44) merges. Until then the package is on branch `docs/ecosystem-v10-2-1`.

## How to keep the set current

1. When a change touches `.github/workflows/`, `.github/actions/`, `governance/`, `scripts/`, `templates/` or `wiki-templates/`, update the matching subsection of [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md#subsystems) and the coverage table above in the same pull request.
2. When the design package changes a flow, register entry, diagram node or contract that names this repository, update the traceability table.
3. Re-verify every cited path and update the "Last verified against" line to the new master commit.
4. Run the repository's markdownlint configuration (`.markdownlint.json`) and `python3 scripts/check-product-canon.py`; both scan these files in `ci.yml`.
5. When a gap closes, remove its row and cite the evidence (workflow job, test or file) in the "Current state" section instead.
6. Keep security findings out of these files (see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md)).

## Current state

The repository has no architecture set before this one. Documentation of the current design is spread across `README.md`, `AGENTS.md`, `STANDARDS.md`, `governance/README.md`, the standards in `docs/` and the header comments of each file in `.github/workflows/`.

## Target state (v10.2.1)

The repository hosts the org ADR register in `decisions/`, the organisation design package and interim contract index in `docs/ecosystem/` (until OD-4), ratification records for ADR-205, ADR-208 and ADR-210, the verification jobs the ADRs assign to it, and this architecture set kept current with the code (adoption map; issue [#59](https://github.com/embeddedos-org/.github/issues/59)).

## Gap tracking

The gaps in this set that no existing backlog item covered are tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) (one checklist; P1 gaps have their own linked issues). Organisation-level gaps found in the first pass became backlog items EI27 to EI35 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml). Gaps found in the second pass (2026-12-16, design-flow traceability) are in the "Second pass" section of [.github#64](https://github.com/embeddedos-org/.github/issues/64); those whose fix belongs in the organisation design are tracked there by EI36 to EI40 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml) or by open decisions OD-13 to OD-16 ([open decisions](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/open-decisions.md)).

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-01 | The org ADR register (`decisions/`), the design package and the architecture template (`docs/ecosystem/`) are not on master | `decisions/` and `docs/ecosystem/` do not exist at d676dde; the adoption map says this repository hosts the register and the template | [#43](https://github.com/embeddedos-org/.github/issues/43) (pull request #44) |
| GAP-02 | No ratification or reference records for ADR-205 (R), ADR-208 (ref) and ADR-210 (ref) | No `decisions/RATIFY-ADR-20*.md` at d676dde | [#59](https://github.com/embeddedos-org/.github/issues/59) |
| GAP-25 | The flow matrix has no row for the engineering flows this repository implements: approval-gated pull-request CI on untrusted contributions, and caller CI reading guard, gate and policy from `.github` at `policy_ref`. The cross-stage authority row cites only flow F31 | `flow-matrix.csv` (Z5 rows are flow F24, F25, F31 only); end-to-end flow "CI lanes" and "Pull-request CI identity"; `.github/workflows/reusable-approval-gate.yml` | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-30 | The organisation release model in `STANDARDS.md` (rolling `release` branch moved by a `sync-release-branch` job that product repositories carry verbatim) has no place in the stage 7 release lane, EI27 or EC07 | `STANDARDS.md` "Release model"; `.github/workflows/release.yml` header comment; end-to-end flow stage 7 | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-31 | None of the fourteen capability-register entries whose owner names `.github` is allocated to a backlog item; only roadmap T05 maps to EB:B13, EI04 and EI18. C09 (trace a vulnerability to the affected release and remediation decision) and K06 (evidence export) have no covering item | `capability-register.md` rows C09, F01, F05, F07, K06, S2-21, S2-23, S2-30, S2-36, S2-37, HW32, V1023, V1032, V1034; no backlog `source_refs` names them | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
