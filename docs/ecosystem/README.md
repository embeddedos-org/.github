# EoS v10.2.1 — Unified Ecosystem Architecture (adoption edition)

- Author: EmbeddedOS (EoS) Research Foundation
- Date: 2026-12-15
- Status: **Proposed.** Every decision, contract binding, backlog item and repository action in this package is a proposal. Each organisation Architecture Decision Record (ADR) stays *Proposed* until every repository listed for it has merged a local ratification record. Nothing here claims that a capability is implemented unless the text cites evidence that it exists today.

## What this package is

This package is the organisation-wide architecture for EmbeddedOS (EoS). It is organised around one end-to-end flow:

The flow is: **idea -> engineering -> hardware -> build -> verify -> release -> deploy -> operate -> feedback**.

For every stage it names the owning repositories, the contracts that cross repository boundaries, the evidence a stage must produce, the gate that admits the result, and the backlog items that close today's gaps. It corrects and completes the earlier EoS v10.2 draft package using direct source checks of the named repositories and the Phase 1 organisation audit of 2026-12-15.

Evidence convention: each current-state claim in this package names its repository and was checked against that repository's default branch on 2026-12-15, or comes from the public Phase 1 audit and cites the audit ID. The working notes used for those source checks are not published; every claim can be re-checked from the named repository or the public audit report.

The package covers all 33 repositories in the `embeddedos-org` organisation on 2026-12-15 (32 public, 1 private: `www.embeddedos.org`). Three of them (eSkill-Pilot, issue-tracker and standup) are org tooling and are out of ecosystem scope until they are scoped.

The v10 baseline (292-entry capability register, 34-flow matrix, six contract drafts) is not a parallel authority. It is kept as an annex in [baseline/](baseline/), with repository names, counts and superseded plans updated to this design.

## Status and precedence

When two documents disagree, apply these rules in order:

1. This edition ([architecture.md](architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is Accepted; once Accepted, the ADR governs. Today no ADR-201 to ADR-210 record is Accepted (see [decisions/](../../decisions/README.md)); annex edits are recorded in [baseline/ANNEX-CHANGES.md](baseline/ANNEX-CHANGES.md).
2. Published domain-owned contracts (for example the hardware validation contract v1) stay authoritative for their own payloads.
3. [architecture.md](architecture.md) and [end-to-end-flow.md](end-to-end-flow.md) supersede the whole v10.2 draft package. The v10.2 files (listed in [crosswalk.md](crosswalk.md#f-superseded-documents)) and the source records in [sources/](sources/) are history, not release authorities.
4. Decisions that this package deliberately does not make are listed in [open-decisions.md](open-decisions.md). No document in this package may treat an open decision as settled.

"Current state" always means evidence on 2026-12-15. "Target" always means this proposal.

## Tracking on GitHub

Every backlog item has an issue in its primary owning repository (its `github_issue` field in the backlog), grouped under ten epics in this repository, and every ecosystem repository has an adoption issue under epic E0. Issues carry the `ecosystem-v10.2.1` label.

| Epic | Scope |
| --- | --- |
| [E0](https://github.com/embeddedos-org/.github/issues/45) | Adoption in every ecosystem repository |
| [E1](https://github.com/embeddedos-org/.github/issues/46) | G0: truth, contracts, scopes and security admission |
| [E2](https://github.com/embeddedos-org/.github/issues/47) | Early engineering release lane |
| [E3](https://github.com/embeddedos-org/.github/issues/48) | Hardware design, PhysicalAI-CAD and protected generation |
| [E4](https://github.com/embeddedos-org/.github/issues/49) | G1-G2: board bring-up, boot, control and storage |
| [E5](https://github.com/embeddedos-org/.github/issues/50) | G3-G4: connectivity, trust and lifecycle |
| [E6](https://github.com/embeddedos-org/.github/issues/51) | G5: intelligence (AI profile only) |
| [E7](https://github.com/embeddedos-org/.github/issues/52) | G6: EnviroSense reference-product pilot |
| [E8](https://github.com/embeddedos-org/.github/issues/53) | G7-G8: maintainability and funded long-term support |
| [E9](https://github.com/embeddedos-org/.github/issues/54) | G9 expansion and X1-X4 research |

## Reading order

| Order | Document | Read it to learn |
| --- | --- | --- |
| 1 | This README | What the package is, precedence and how a repository adopts it |
| 2 | [end-to-end-flow.md](end-to-end-flow.md) | The twelve stages from idea to field feedback, with owners, contracts, gates, evidence and where the flow breaks today |
| 3 | [architecture.md](architecture.md) | The full architecture: planes and layers, ownership, engineering and hardware planes, runtime, release scopes, evidence, execution plan |
| 4 | [adoption-map.md](adoption-map.md) | What each of the 33 repositories ratifies, documents and owns |
| 5 | [../../decisions/README.md](../../decisions/README.md) | The organisation ADR register and ADR-201 to ADR-210 |
| 6 | [open-decisions.md](open-decisions.md) | The sixteen decisions maintainers still have to make |
| 7 | [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) | Every work item with owner, gate, dependencies and acceptance criteria |
| 8 | [contracts/contract-index.csv](contracts/contract-index.csv) | The 19 cross-project contracts EC01 to EC19 and their current bindings |
| 9 | [glossary.md](glossary.md) and [crosswalk.md](crosswalk.md) | Acronyms, ID families and the map from older names and IDs |

## File map

| Path | Content |
| --- | --- |
| [README.md](README.md) | This file |
| [architecture.md](architecture.md) | Main architecture document (sections 0 to 16) |
| [end-to-end-flow.md](end-to-end-flow.md) | The organising flow chapter, stage by stage |
| [adoption-map.md](adoption-map.md) | Per-repository adoption table for all 33 repositories |
| [architecture-template.md](architecture-template.md) | Template for each repository's `docs/architecture/` set (adoption step 2) |
| [design-traceability.md](design-traceability.md) | Index of each repository's design-flow traceability table (catalog, register, flow matrix, diagrams) and what tracing all repositories showed about the design |
| [glossary.md](glossary.md) | Acronyms and ID families |
| [crosswalk.md](crosswalk.md) | Historical names and IDs mapped to this edition |
| [open-decisions.md](open-decisions.md) | Open decisions OD-1 to OD-16 |
| [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) | Unified backlog: EB:B01 to EB:B18 (EB:B02 split into EB:B02a and EB:B02b) and EI01 to EI40 (EI11 split into EI11a and EI11b) |
| [backlog/ebuild-original-backlog.yaml](backlog/ebuild-original-backlog.yaml) | The original eBuild backlog, unchanged |
| [contracts/contract-index.csv](contracts/contract-index.csv) | Contract index EC01 to EC19 |
| [contracts/envirosense-product.example.yaml](contracts/envirosense-product.example.yaml) | Unresolved draft product envelope for the EnviroSense reference product; not deployable configuration |
| [diagrams/](diagrams/) | Mermaid sources (`00` to `09`); the copies inlined in the Markdown files must stay identical to these files |
| [registry/os-registry.seed.json](registry/os-registry.seed.json) | Operating system catalog seed, copied unchanged; catalog only, nothing in it is supported |
| [registry/tool-adoption.seed.json](registry/tool-adoption.seed.json) | Tool catalog seed, copied unchanged; every row is `evaluate`, none is adopted |
| [baseline/](baseline/) | The v10 baseline annex, updated to this design; changes are listed in [baseline/ANNEX-CHANGES.md](baseline/ANNEX-CHANGES.md) |
| [sources/eBuild_v2_source.md](sources/eBuild_v2_source.md) | The eBuild Master Engineering Design v2 source record |
| [sources/source-inventory.json](sources/source-inventory.json) | Source and published-file inventory with hashes |
| [../../decisions/](../../decisions/README.md) | Organisation ADR register and ADR-201 to ADR-210 |
| `scripts/check_ecosystem_package.py` | Consistency checker for this package (backlog graph, IDs, contract index, diagrams, ADR headings, baseline counts, links) |
| `tests/community/test_ecosystem_package.py` | Unit tests for the checker |

## How a repository adopts this design

Each repository adopts the design through reviewable pull requests (PRs) under the organisation CI policy. No step needs a new workflow file, and no step creates a new repository.

1. **Ratify the ADRs locally.** For each ADR the [adoption map](adoption-map.md) lists for the repository, add a short record "Ratifies org ADR-2xx" with the repository-specific consequences. eos and eBoot add it to `docs/adr/`; every other repository adds it to `decisions/`. The register in [decisions/README.md](../../decisions/README.md) describes the record format. A repository that only references an ADR links to it from its architecture documents instead.
2. **Add the architecture document set.** Create `docs/architecture/` with `README.md`, `SYSTEM-OVERVIEW.md`, `COMPONENT-DESIGN.md`, `DATA-FLOW.md`, `DEPENDENCY-GRAPH.md`, `EXECUTION-FLOW.md`, `ERROR-HANDLING.md` and `SECURITY-ARCHITECTURE.md`, each with Mermaid diagrams, as the organisation engineering standard requires and [architecture-template.md](architecture-template.md) lays out. The adoption map says which sections of [architecture.md](architecture.md) seed each repository's set. The first wave is backlog item EI17.
3. **Take the backlog items as issues.** For every item in [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) whose `owner_repo` names the repository, open an issue that quotes the item ID (for example EB:B02a) and its acceptance criteria. Record the issue in the item's `github_issue` field through a PR to this package.
4. **Cite the contracts.** Where the repository produces or consumes a cross-project interface, cite its EC ID from [contracts/contract-index.csv](contracts/contract-index.csv) in code comments, schemas and architecture documents. Where the index says `ref_kind` is `none` or `draft`, the repository drafts the schema in its own tree and links it from the index.
5. **Link back.** The repository's `docs/architecture/README.md` links to this package, the ratification records and the backlog issues. Verification evidence is produced only by the allowlisted workflow files (`ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml`, `docs.yml`).

A repository's maturity follows the organisation scale (Experimental, Alpha, Beta, Release Candidate, Stable, Production Validated). Nothing is complete or releasable without documented architecture, design, dependency and implementation flow, and automated verification evidence.

## Relation to other organisation documents

| Document | Relation |
| --- | --- |
| Phase 1 audit, [audit-2026-12/README.md](../../audit-2026-12/README.md) | The evidence base for every "current state" and "audited maturity" statement. This package cites only the non-sensitive defect IDs that appear in that public report. Security defects are tracked through private advisories (backlog item EI15) and are never described here. |
| [STANDARDS.md](../../STANDARDS.md) | The organisation standards-compliance file (tag scheme, release model, compliance frameworks). This package does not change it. Compliance claims in repositories must be backed by evidence; backlog item EI16 removes claims that are not. |
| Organisation engineering standard | Defines the architecture document set, the `decisions/` ADR directory and the maturity scale used above. |
| CI policy (`governance/workflows.json`, reusable workflow guard, reusable approval gate) | Every evidence lane in this package runs inside the allowlisted workflow files. PR CI runs only after an approving review. |

## Checking the package

Run the checker from the repository root:

```sh
python3 scripts/check_ecosystem_package.py
python3 -m pytest tests/community/test_ecosystem_package.py
```

The checker exits 0 when the package is consistent, 1 when it finds violations and 2 on a usage error. It uses only the Python standard library; if PyYAML is installed it uses it to parse the backlog.
