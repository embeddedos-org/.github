# EoS v10.2.1 crosswalk

This file maps names, IDs, decisions and documents from the v10 baseline and the v10.2 package to EoS v10.2.1 (adoption edition, 2026-12-15). It is a lookup table: it does not add requirements. Everything in v10.2.1 is a proposal until each listed repository ratifies the related ADR.

Author: EmbeddedOS (EoS) Research Foundation. Terms and acronyms are defined in [glossary.md](glossary.md). Undecided questions are numbered in [open-decisions.md](open-decisions.md).

## How to read this file

- "Current" means the state recorded on 2026-12-15 from `gh repo list embeddedos-org`, the GitHub repository API, the Phase 1 audit (2026-12-15, 30 of 33 repositories) and direct source checks of each named repository's default branch on 2026-12-15.
- "Target" means the v10.2.1 proposal.
- Audit IDs are the non-sensitive IDs in the public Phase 1 audit report. Security defects are never described here. They are referred to only as open private security findings, tracked through private advisories under EI15.
- Backlog item IDs refer to [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml). Contract IDs refer to [contracts/contract-index.csv](contracts/contract-index.csv).

## a. Repository names

On 2026-12-15 the organisation has 33 repositories: 32 public and 1 private (`www.embeddedos.org`). The baseline's 26-repository list is a dated snapshot and is superseded by this count.

| Historical name | Current repository | Evidence (2026-12-15) | Notes |
| --- | --- | --- | --- |
| eFab | embeddedos-stack | `gh api repos/embeddedos-org/eFab` resolves to embeddedos-org/embeddedos-stack. The embeddedos-stack README records the rename in commit e6cd0d5. | Public, default branch master. The composer. The `efab.embeddedos.org/v1` format and `EFAB_PIN_*` names are kept because the format is declared stable. It also ships the legacy efab PCB toolkit, which is advisory only and never V0-V4 evidence; relocation is open decision 5. |
| eos-stack | embeddedos-stack | `gh api repos/embeddedos-org/eos-stack` returns 404; no redirect exists. | The name appears only in older design text (baseline ADR-104). Use embeddedos-stack. |
| eCAD-Hardware-Products | ePhysicalAI-PCB-Hardware-Designs | `gh api repos/embeddedos-org/eCAD-Hardware-Products` resolves to ePhysicalAI-PCB-Hardware-Designs. | The baseline annex uses the old name in many places; the updated annex in `baseline/` points to the current name. |
| eHardware-Designs-Products | ePhysicalAI-PCB-Hardware-Designs | `gh api repos/embeddedos-org/eHardware-Designs-Products` resolves to ePhysicalAI-PCB-Hardware-Designs. | Same repository as above. |
| eosllm | eLLM | `gh api repos/embeddedos-org/eosllm` resolves to embeddedos-org/eLLM. | `.github` `governance/repositories.json` still lists eosllm (GH-02). Fixed by EI01. |
| ePU | epu | `gh api repos/embeddedos-org/ePU` resolves to embeddedos-org/epu. GitHub repository names are case-insensitive, so this is not evidence of a rename. | Owns the processor cores. |
| eSilicon | epu | `gh api repos/embeddedos-org/eSilicon` returns 404; no redirect exists. | Name mapping only, from the v10.2 package. |
| eFleet | none; deferred | `gh api repos/embeddedos-org/eFleet` returns 404. | Fleet lifecycle stays in eos services and embeddedos-stack records until a measurable split trigger is met. No new repository is created. |
| eos-specs | none; does not exist | `gh api repos/embeddedos-org/eos-specs` returns 404. | The cross-project contract and schema home is open decision 4. The contract index is published in embeddedos-org/.github docs/ecosystem/contracts/ until open decision OD-4 names a permanent home. |

Repositories that have no ecosystem role yet:

| Repository | Current classification | Notes |
| --- | --- | --- |
| eSkill-Pilot | Org tooling; out of ecosystem scope until scoped | Needs a licence decision. Not covered by the Phase 1 audit. |
| issue-tracker | Org tooling; out of ecosystem scope until scoped | Its workflow file is outside the org workflow allowlist and needs an exemption or a rename. Not covered by the Phase 1 audit. |
| standup | Org tooling; out of ecosystem scope until scoped | Not covered by the Phase 1 audit. |

## b. ID namespaces

| v10 or v10.2 ID | v10.2.1 ID | Reason |
| --- | --- | --- |
| EB0 to EB6 (engineering planes) | EP0 to EP6 | Plane IDs collided with backlog IDs such as "EB B01". |
| EB0 Experience, EB1 Intent/discovery, EB2 Planning, EB3 Execution, EB4 Engineering backends, EB5 Verification, EB6 Delivery | EP0 Experience, EP1 Intent/discovery, EP2 Planning, EP3 Execution, EP4 Engineering backends, EP5 Verification, EP6 Delivery | Same responsibilities; new prefix only. |
| Bare B01 to B18, "EB B01", "B04-B07" | EB:B01 to EB:B18, always with the `EB:` prefix | Bare Bnn collides with baseline register family IDs. |
| EB:B02 | EB:B02a (HardwareGenerationGate core coverage) and EB:B02b (hardware-scope admission and rights) | The tool release lane no longer waits on hardware rights. EB:B02a carries issue embeddedos-org/ebuild#156. |
| EI11 | EI11a (standalone developer pilot) and EI11b (reference-product pilot publishing) | The standalone pilot runs in the early lane; publishing stays at G6. |
| F01 to F07 (EnviroSense increments) | ES01 to ES07 | F-prefixed IDs collided with baseline flow IDs F01-F34 and register IDs F01-F12. |
| F01 host C | ES01 | Mapped to EB:B01, EB:B04, EB:B05. |
| F02 virtual external MCU | ES02 | Mapped to EB:B05 and EI22. |
| F03 draft/validated circuit | ES03 | Mapped to EB:B02a, EB:B02b, EB:B08, EI03, EI07. |
| F04 physical geometry | ES04 | Mapped to EB:B09. |
| F05 physical device | ES05 | Mapped to EI08. |
| F06 gateway + optional smart monitor | ES06 | Mapped to EI08, EI09, EI19 and EI20 (EI20 only for the AI profile). |
| F07 release/recovery | ES07 | Mapped to EB:B13 and EI10. |
| "baseline B01/B03" in v10.2 §12.1 | EB:B01 and EB:B03 (baseline and version reconciliation; versioned manifest and artifact contracts) | In the baseline capability register, B01 is eRegistry and B03 is eDM. v10.2 meant the eBuild items, not the register entries. |
| Baseline flow IDs F01-F34, register IDs F01-F12, register family Bnn | unchanged | They keep their baseline meaning. |
| EI01 to EI14 | unchanged, except EI11 (split) | New items EI15 to EI40 are added. |
| EC01 to EC14 | unchanged | New contracts EC15 boot-handoff ABI, EC16 firmware image format, EC17 status/error, EC18 time/counter, EC19 media buffer. |
| eFPGA local decisions 001 to 009 | EFPGA-001 to EFPGA-009 | Avoids collision with the reserved org range ADR-001 to ADR-011. |

## c. Baseline ADR-101 to ADR-114 and v10.2.1 ADR-201 to ADR-210

The org ADR register lives in `embeddedos-org/.github` under `decisions/` (see [decisions/README.md](../../decisions/README.md)). No existing number is renumbered. Baseline ADR-101 to ADR-114 were proposed in the v10 specification, which asks maintainers to authorize them before implementation. ADR-201 to ADR-210 have status Proposed until each listed repository records a ratification.

| Baseline ADR | Subject (short) | v10.2.1 relationship | Status on 2026-12-15 |
| --- | --- | --- | --- |
| ADR-101 | One maintained portable device + gateway reference product; native research in parallel | Refined by ADR-209 (EnviroSense first) and ADR-204 (independent tool releases) | Baseline proposal; ADR-204 and ADR-209 Proposed |
| ADR-102 | Keep ten stable layer IDs L1-L10 | Kept. ADR-201 adds engineering planes EP0-EP6 that are separate from L1-L10 | Baseline proposal; ADR-201 Proposed |
| ADR-103 | Single specs authority, preferring eos-specs | To be superseded by ADR-203 on acceptance. eos-specs does not exist; the contract home is open decision 4 | Baseline proposal; ADR-203 Proposed |
| ADR-104 | Single composer, published name eFab | To be superseded by ADR-203 on acceptance (names embeddedos-stack, formerly eFab) | Baseline proposal; ADR-203 Proposed |
| ADR-105 | Device controller owns output; policy and protection separate | Kept by ADR-207 | Baseline proposal; ADR-207 Proposed |
| ADR-106 | Keep eos HAL/drivers, eNet/eSec ownership, eAI delegates, eFlow workflows | Kept and extended by ADR-206 (no separate HAL or driver repositories) and ADR-207. Current-location notes are added for code that still lives in eos | Baseline proposal; ADR-206 and ADR-207 Proposed |
| ADR-107 | MCU Zephyr candidate, Linux Yocto candidate, compare boot and update options | Kept. The first physical boards are open decision 6; boot choice is a per-target ADR | Baseline proposal |
| ADR-108 | Separate data, command, result, maintenance, engineering and trust traffic | Kept by ADR-207 | Baseline proposal; ADR-207 Proposed |
| ADR-109 | Local-first; MQTT event path, optional MCP, ROS 2 and media paths | Kept by ADR-207 | Baseline proposal; ADR-207 Proposed |
| ADR-110 | Base LTS target 5 years after qualified GA; sponsored extension | Constrained by ADR-210: maintenance records start now, a support declaration comes later, and no multi-year promise is made yet | Baseline proposal constrained; ADR-210 Proposed |
| ADR-111 | Media and world-model contracts first-class | Retained. The baseline media-buffer draft becomes EC19 (EI26) | Baseline proposal |
| ADR-112 | No silent stubs, no broad production claims, independent evidence and signatures | Implemented through EI16 (claims and evidence cleanup) and ADR-208 | Baseline proposal; ADR-208 Proposed |
| ADR-113 | EPU, FPGA/ASIC and other research are independent promotions | Kept. ADR-206 names epu and eFPGA as research homes; EI13 tracks the interface | Baseline proposal; ADR-206 Proposed |
| ADR-114 | Nonclinical equipment monitoring first; domain packages isolated | Kept by ADR-209 | Baseline proposal; ADR-209 Proposed |

v10.2.1 ADRs and their ratifying repositories, copied from the register table in [decisions/README.md](../../decisions/README.md):

| ADR | Subject (short) | Ratified in (R) / referenced by (ref) |
| --- | --- | --- |
| ADR-201 | Engineering planes EP0-EP6 separate from runtime L1-L10 | R: ebuild; ref: EoStudio, EoSim |
| ADR-202 | Product envelope references native project files | R: ebuild; ref: EoStudio |
| ADR-203 | One composition authority, one contract index, domain-owned schemas | R: embeddedos-stack, ebuild; ref: eos, eIPC, eApps, embeddedos-org, embeddedos-org.github.io, `www.embeddedos.org` |
| ADR-204 | Two entry journeys and three release scopes | R: ebuild; ref: EoSim, EoStudio, embeddedos-stack, embeddedos-org.github.io, `www.embeddedos.org`, eBooks |
| ADR-205 | Drafting, evidence, protected generation, signing, manufacturing and field execution are separate | R: ePhysicalAI-PCB-Hardware-Designs, ebuild, .github (CI and signing separation), eBoot and eFirmware (image-format clause); ref: EoStudio, EoSim, eos |
| ADR-206 | Hardware repository under its current name; epu and eFPGA research homes; HAL and drivers stay in eos | R: ePhysicalAI-PCB-Hardware-Designs, epu, eFPGA; ref: eos, eBoot, EoSim, embeddedos-stack, eos-health, eos-aero |
| ADR-207 | Keep v10 C/I/O/A, seven trust zones and local control authority | R: eos, eSec, eBoot (boot-handoff clause); ref: eFirmware, eIPC, eNet, eAI, eLLM, eDB, eFlow, eVera, eNI, eSyncBridge-Agents, eBrowser, eOffice |
| ADR-208 | Typed evidence per exact target, operation and artifact | R: EoSim, ebuild; ref: embeddedos-stack, .github, ePhysicalAI-PCB-Hardware-Designs, eAI, eos-health, eos-aero |
| ADR-209 | First reference product EnviroSense | R: embeddedos-stack; ref: ePhysicalAI-PCB-Hardware-Designs, eos, eBoot, eFirmware, EoSim, ebuild, epu |
| ADR-210 | Maintenance records now, support declaration later | R: embeddedos-stack; ref: .github |

Existing ADR numbers that stay as they are: eos `docs/adr` ADR-012 to ADR-019 (ADR-019 is Proposed and decides on ebuild), eBoot `docs/adr` ADR-020 to ADR-022, baseline ADR-101 to ADR-114, and ADR-001 to ADR-011 (reserved, unpublished).

## d. v10.1 review items M01 to M17

Status combines the Phase 1 audit (2026-12-15) and direct source checks of the named repositories' default branches on 2026-12-15. "Design correction" means the item corrected the older unified design document and needs no source reproduction.

| Item | v10.1 subject (short) | Status after the Phase 1 audit and source checks | Owning backlog item |
| --- | --- | --- | --- |
| M01 | Composer identity and pin disagreement | Identity resolved: the composer is embeddedos-stack (public, formerly eFab). Pin disagreement confirmed: the stack manifest pins eai-edge v0.1.0 while the superproject build defaults to v3.0.0; the pin authority is open decision 2. | EI01 |
| M02 | Boot handoff mismatch | Confirmed by source check: eBoot and eos use different handoff record layouts and integrity checks while both declare version 1; eos declares the reader but does not implement it. | EI05 (EC15) |
| M03 | Image header version and signing path | Header part confirmed: eBoot writes header v2 and eFirmware parses only v1. The "missing signing path" part was not reproduced. | EI05 (EC16) |
| M04 | EoSim timeout counted as success | Confirmed in the EoSim engine backend for both QEMU and Renode, and locked in by a unit test. The `eosim run` command paths are already fixed. Other success-assignment sites are not yet checked. | EI04 |
| M05 | eAI stub success and authenticity gap | Stub-success part confirmed: unbuilt backends report success. The authenticity gap was not reproduced. | EI20, EI09 |
| M06 | Reported security defect; tracked privately (EI15). | Reported security defect; tracked privately (EI15). | EI15 |
| M07 | Standards-compliance claims conflict | Confirmed by the Phase 1 audit: EAI-01, EIPC-02, EBUILD-001, EBOOT-001, EBOOT-002, EOSIM-04. | EI16 |
| M08 | Copied C sources in ebuild | Partly addressed already: provenance pins and a ratchet drift guard exist in ebuild; eos ADR-019 (Proposed) plans replacement using the ADR-017 mechanism. Open: the pins lag upstream, `layers/*` have no pin or guard, and builds are not pinned by default. | EB:B01 |
| M09 | Intelligence and coordination collapsed; Z6 omitted | Design correction carried in the v10 baseline (C/I/O/A and Z0-Z6) and kept by ADR-207. Z1 has no implementation today. | EI09, EI19 |
| M10 | Inconsistent service counts; AI and workflow listed as required | Design correction carried in the v10 baseline. The gateway unit inventory is now an explicit `gateway.units[]` list in the EC01 draft. | EI19 |
| M11 | Performance and formal-verification claims | Design correction: research hypotheses only. Claim removal is tracked with the other claims. | EI13, EI16 |
| M12 | Universal isolation claims for drivers and MCUs | Design correction carried in the v10 baseline. No dedicated item; isolation evidence is recorded per target. | EB:B12 |
| M13 | Error enum and boot memory-map pointer need ABI definition | Design correction; now covered by contracts EC17 (status/error) and EC15 (boot-handoff ABI). | EI02, EI05 |
| M14 | Old gate mapping and count contradictions | Design correction carried in the v10 baseline. Count drift is checked by the inventory and claim-evidence work. | EI02, EI01, EI16 |
| M15 | eDB frozen while required; native eos on the critical path | Design correction: native kernel research does not block the portable baseline (ADR-209); eDB integration fixes continue. | EI09 |
| M16 | AI in H3 while G5 optional; boot comparison too late | Design correction: G5 is optional and only the AI profile needs it; the boot mismatch (M02) is reproduced before G1. | EI05, EI09 |
| M17 | Reported security defect; tracked privately (EI15). | Reported security defect; tracked privately (EI15). | EI15 |

## e. Baseline roadmap T01 to T25

T-items keep their baseline text. "Retained, not re-planned" means the requirement stays in the baseline roadmap and register, with no v10.2.1 backlog item yet.

| T-item | Gate | Subject (short) | v10.2.1 items |
| --- | --- | --- | --- |
| T01 | G0 | Pinned repo, component and licence inventory; evidence-derived status | EI01, EI16 |
| T02 | G0 | Specs and composer aliases, ADRs, source of truth, owners | EI01, EI02 |
| T03 | G0 | Exact device, gateway, flash, HSI, BOM and budgets | EI08 (board choice is open decision 6) |
| T04 | G0 | Flow matrix, controller state machine, typed event/request/result, model and support schemas | EI02, EI09 |
| T05 | G0 | CI, evidence receipts, coding-agent governance | EI04, EI06, EI18, EB:B13 |
| T06 | G1 | Native west and BitBake builds, ebuild dispatch parity | EB:B05, EI22, EB:B15 |
| T07 | G1 | Board bring-up, eBoot vs MCUboot selection | EB:B12, EI05 |
| T08 | G1 | HSI, BSP, HAL explicit status, driver lifecycle | EB:B12 (HAL v2 requirement recorded; migration not yet planned) |
| T09 | G2 | Deterministic local control, protection, calibration | EI08 |
| T10 | G2 | Storage media contract, durability and wear | EI08 (storage backend choice retained, not re-planned) |
| T11 | G2 | Bounded health, logs, metrics and HIL fixture | EB:B11 |
| T12 | G3 | Identity, PKI, TLS, credential scopes, crypto provider | EI09, EI19 |
| T13 | G3 | Device link, broker, eIPC, controller ingress, replay | EI09 |
| T14 | G3 | Event validation, durable state, outbox, operator API, audit | EI19, EI09 |
| T15 | G4 | Coherent signed release, updater, rollback | EI05, EI10, EB:B13 |
| T16 | G4 | Backup, export, schema migration, key rotation, artifact registry | Retained, not re-planned |
| T17 | G5 | One real tiny model, tensor ABI, eAI admission | EI20, EI09 |
| T18 | G5 if needed | Media, fusion or world-model test slice | Retained, not re-planned |
| T19 | G6 | Partner nonclinical pilot | EB:B14, EI11b |
| T20 | G7 | Independent build, patch, restore, incident and trust drills | EI12 |
| T21 | G8 | Approve funded first LTS tuple | EI12, EB:B18 |
| T22 | G9 | Durable eFlow, context, optional agent and MCP registry | EI14 |
| T23 | G9 | Fleet and site rollout, tenant isolation | Retained, not re-planned (eFleet deferred) |
| T24 | G9 | Domain adapters and additional boards | Retained, not re-planned |
| T25 | G9 | Enterprise connectors, media UX, apps, optional server and cloud | EI21 (eOffice and eApps boundaries only); the rest retained, not re-planned |

## f. Superseded documents

| Document | Superseded by | Notes |
| --- | --- | --- |
| v10.2 package: `EoS_v10_2_Unified_Ecosystem_Architecture.md` and its root copies (" (1)" and " copy" variants) | [README.md](README.md), [architecture.md](architecture.md), [end-to-end-flow.md](end-to-end-flow.md), [adoption-map.md](adoption-map.md) | The root copies were byte-identical duplicates and are not carried forward. |
| v10.2 `EoS_v10_2_Integration_Backlog.yaml` and `planning/ecosystem-backlog.yaml` | [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) | The `amendments` list in the new file records every change. `planning/ebuild-original-backlog.yaml` is carried forward unchanged as [backlog/ebuild-original-backlog.yaml](backlog/ebuild-original-backlog.yaml). |
| v10.2 `contracts/contract-index.csv` and `contracts/envirosense-product.example.yaml` | [contracts/contract-index.csv](contracts/contract-index.csv) and [contracts/envirosense-product.example.yaml](contracts/envirosense-product.example.yaml) | New columns, EC15 to EC18, and an EC01-aligned draft that is still not deployable. |
| v10.2 `diagrams/01-ecosystem.mmd` to `09-storage-and-silicon.mmd` | The same file names under [diagrams/](diagrams/) | Updated for the EB:B02 split, the optional G5 path, runtime edges from the baseline system diagram, and the gate node before CAD exports. |
| `ebuild.product/v1` example in the eBuild v2 source | The EC01 draft in [contracts/envirosense-product.example.yaml](contracts/envirosense-product.example.yaml) | One schema ID, one field set and one lock file name. |
| Baseline `roadmap.md` 30/60/90-day plan | The v10.2.1 gate sequence and adoption sequence in [architecture.md](architecture.md) and [adoption-map.md](adoption-map.md) | T01 to T25 remain valid requirement IDs; section e maps them. |
| Baseline annex repository names and trees (hardware engineering reference, section 11) | The updated annex in [baseline/](baseline/) | Boards go to ePhysicalAI-PCB-Hardware-Designs, RTL to epu, fabric to eFPGA; HAL work extends `hal/include/eos` in eos. |
| v10.1-reviewed `EoS_Unified_Design_Document.md` and the 2026-11-15 chat record | The v10 baseline and this edition | Historical only. |

Precedence: this edition (architecture.md) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is Accepted; once Accepted, the ADR governs. Changes to the baseline are staged as proposed pull requests, not applied silently.
