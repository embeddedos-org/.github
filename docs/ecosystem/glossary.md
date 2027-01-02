# EoS v10.2.1 glossary

- Author: EmbeddedOS (EoS) Research Foundation
- Date: 2026-12-15
- Status: **Proposed**, like the rest of the package.

This glossary defines every ID family and acronym used in the package. Each entry points to the document that owns the definition. When a definition here and the owning document disagree, the owning document wins and this file is corrected.

## ID families

| ID family | Meaning | Defined in |
| --- | --- | --- |
| L1-L10 | The ten stable runtime layers, from L1 silicon and physical to L10 domain applications. The IDs are unchanged from v10. | [architecture.md §1.2](architecture.md#12-stable-runtime-layers) |
| EP0-EP6 | The seven ebuild engineering planes: EP0 experience, EP1 intent and discovery, EP2 planning, EP3 execution, EP4 engineering backends, EP5 verification, EP6 delivery. Formerly EB0-EB6; renamed so they never collide with backlog IDs. | [architecture.md §3](architecture.md#3-engineering-plane-ebuild-and-eostudio), [ADR-201](../../decisions/ADR-201-engineering-planes-separate-from-runtime-layers.md) |
| EB:Bnn | An item from the original eBuild backlog (EB:B01 to EB:B18), always written with the `EB:` prefix. EB:B02 is split into EB:B02a and EB:B02b. A bare `Bnn` is a v10 register ID (for example register B01), never a backlog item. | [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml), [backlog/ebuild-original-backlog.yaml](backlog/ebuild-original-backlog.yaml) |
| EI01-EI40 | Integration work items that cross repositories. EI11 is split into EI11a and EI11b. They are work items, not a new count of requirements. | [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) |
| ES01-ES07 | EnviroSense increments, from host C to release and recovery. Formerly F01-F07; renamed because F01-F34 are baseline flow IDs. | [architecture.md §9](architecture.md#9-reference-product-envirosense), [end-to-end-flow.md](end-to-end-flow.md#envirosense-walk-through-es01-to-es07) |
| EC01-EC19 | Cross-project contracts. EC15 to EC19 are new in this edition. | [contracts/contract-index.csv](contracts/contract-index.csv), [architecture.md §6.2](architecture.md#62-contracts-19-cross-project-interfaces) |
| G0-G9 | Product gates from v10: G0 truth and architecture, G1 physical platform, G2 device baseline, G3 secure local link, G4 lifecycle, G5 intelligence (optional per product), G6 qualified pilot, G7 maintainability, G8 first long-term support decision, G9 expansion. | [baseline specification §17](baseline/EoS_v10_Engineering_Specification.md#17-delivery-roadmap-and-product-strategy), [architecture.md §12.1](architecture.md#121-gate-roadmap-capacity-dependent-no-calendar-promises) |
| X1-X4 | Parallel research milestones: baseline benchmark, verified FPGA and HSI, ASIC feasibility and signoff, physical silicon bring-up with full requalification. No product gate depends on them. | [baseline specification §17](baseline/EoS_v10_Engineering_Specification.md#17-delivery-roadmap-and-product-strategy) |
| early-lane | The independent engineering release lane for standalone tool adoption. It needs no custom hardware, enclosure or agent work. | [ADR-204](../../decisions/ADR-204-two-entry-journeys-and-three-release-scopes.md), [architecture.md §6.1](architecture.md#61-three-release-scopes) |
| V0-V4 | The five gates of the public hardware validation contract v1: V0 schema, V1 sanity, V2 cross-artifact invariants, V3 golden cases, V4 corner and failure cases. Protected generation needs exactly one PASS for each. | [architecture.md §4.1](architecture.md#41-separate-design-validation-generation-and-production) |
| H0-H4 | Hardware engineering stages from v9: H0 exact workload and selection, H1 board and boot bring-up, H2 storage and memory, H3 end-to-end device plus gateway, H4 supported hardware baseline. | [baseline/hardware-engineering-reference.md](baseline/hardware-engineering-reference.md) |
| HC0-HC4 | Health intended-use gates: HC0 bench or simulation, HC1 nonclinical support, HC2 supervised research, HC3 authorised clinical observation or support, HC4 intervention after independent evidence and approvals. The HC prefix keeps them apart from H0-H4. | [baseline specification](baseline/EoS_v10_Engineering_Specification.md) |
| AO01-AO08 | Agent and orchestration requirements: AO01 agent registry and package lifecycle, AO02 durable execution and uncertain outcomes, AO03 scoped memory and data rights, AO04 inherited task budgets, AO05 agent and worker isolation, AO06 operator task and approval console, AO07 versioned MCP and external agent adapters, AO08 continuous controlled threat validation. All are G9 except AO08 (G7 and G9). | [baseline/capability-register.md](baseline/capability-register.md) |
| Z0-Z6 | The seven trust zones: Z0 device controller and protection, Z1 identity, policy, keys and audit, Z2 local services, Z3 model workers, apps, agents and parsers, Z4 maintenance updater and factory provisioning, Z5 engineering, CI, simulation and offline signing, Z6 site, fleet and cloud. | [architecture.md §5.3](architecture.md#53-seven-trust-zones-and-physical-safety), [ADR-207](../../decisions/ADR-207-runtime-domains-trust-zones-and-local-control-authority.md) |
| C/I/O/A | Operational domains: C control, I intelligence, O coordination and data, A assurance and lifecycle. | [architecture.md §1.3](architecture.md#13-operational-domains-and-profile-placement), [ADR-207](../../decisions/ADR-207-runtime-domains-trust-zones-and-local-control-authority.md) |
| D/G/R/S/DC/E/X | Profile roles: D device or micro, G gateway or edge, R robot, S site, fleet or server, DC data centre or distributed (now folded into S as an expansion), E engineering, X research. | [architecture.md §1.3](architecture.md#13-operational-domains-and-profile-placement), [baseline specification](baseline/EoS_v10_Engineering_Specification.md) |
| F01-F34 | Baseline runtime flow IDs. Register IDs F01-F12 are a separate register family. | [baseline/flow-matrix.csv](baseline/flow-matrix.csv) |
| M01-M17 | Items of the v10.1 review. M06 and M17 are reported security defects tracked privately under EI15. | [baseline/EoS_v10_1_Review.md](baseline/EoS_v10_1_Review.md), [crosswalk.md](crosswalk.md) |
| T01-T25 | Baseline roadmap items. The baseline 30/60/90-day plan is superseded by [architecture.md §12.2](architecture.md#122-first-90-days-planning-windows-from-authorization). | [baseline/roadmap.md](baseline/roadmap.md), [crosswalk.md](crosswalk.md) |
| Register IDs | Capability register entries (292), for example `L1.H00`, `HW01`, `V1028` or `B01`. | [baseline/capability-register.md](baseline/capability-register.md) |
| OD-1 to OD-16 | Open decisions this edition does not make; "open decision N" in the text means OD-N. | [open-decisions.md](open-decisions.md) |
| SEQ-01 to SEQ-09 | Sequencing amendments to the backlog order. | [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) |
| ADR-NNN | Organisation-unique decision numbers. ADR-201 to ADR-210 are this edition (all Proposed); eos uses ADR-012 to ADR-019, eBoot ADR-020 to ADR-022, the v10 baseline ADR-101 to ADR-114; ADR-001 to ADR-011 are reserved. | [decisions/README.md](../../decisions/README.md) |
| EFPGA-001 to EFPGA-009 | The eFPGA local decision series, prefixed so it does not collide with organisation numbers. | [decisions/README.md](../../decisions/README.md) |
| R / co-R / ref | In ADR and adoption tables: R ratifies (required for acceptance), co-R ratifies jointly with another repository, ref references the ADR and owns local consequences. | [decisions/README.md](../../decisions/README.md#ratification-procedure), [adoption-map.md](adoption-map.md) |
| P0 / P1 / P2 | Backlog priority, P0 highest. | [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) |
| Public audit IDs | Defect IDs such as EBUILD-001 or EOSIM-04 from the public Phase 1 audit report. Only non-sensitive IDs are cited in this package. | [audit-2026-12/README.md](../../audit-2026-12/README.md) |

## Organisation maturity scale

The organisation scale has six levels, in order: Experimental, Alpha, Beta, Release Candidate, Stable, Production Validated. Audited maturity in this package comes from the Phase 1 audit. The proposed evidence floor for each level, and the minimum level per gate, are in [architecture.md §11](architecture.md#11-evidence-and-lts-across-the-ecosystem) and [ADR-208](../../decisions/ADR-208-typed-evidence-per-target-operation-and-artifact.md). Nothing is complete or releasable without documented architecture, design, dependency and implementation flow, and automated verification evidence.

## Backlog items

| ID | Title | Priority | Gates |
| --- | --- | --- | --- |
| EB:B01 | Baseline and version reconciliation | P0 | G0, early-lane |
| EB:B02a | HardwareGenerationGate core coverage | P0 | G0, early-lane |
| EB:B02b | Hardware-scope admission and rights | P0 | G0, G1 |
| EB:B03 | Versioned manifest and artifact contracts | P0 | G0 |
| EB:B04 | Read-only import and doctor | P0 | early-lane |
| EB:B05 | Native adapter SDK and real MCU fixture | P0 | early-lane, G1 |
| EB:B06 | OS and tool discovery registry | P0 | early-lane |
| EB:B07 | Dependency DAG, cache and reproducibility | P0 | early-lane |
| EB:B08 | AutoSchematic and project documents | P0 | G2 |
| EB:B09 | Parametric enclosure and 3D print export | P1 | G2, G6 |
| EB:B10 | EoStudio PhysicalAI-CAD web launch | P1 | G2, G6 |
| EB:B11 | EoSim simulation and HIL evidence | P1 | G1 |
| EB:B12 | Native EoS and vendor-board reference | P1 | G1 |
| EB:B13 | Secure release and PR evidence | P1 | G4, G6 |
| EB:B14 | External developer pilot | P1 | G6 |
| EB:B15 | Linux and vendor SDK expansion | P1 | G9 |
| EB:B16 | Enterprise runner and robotics | P2 | G9 |
| EB:B17 | Silicon and model compilation adapters | P2 | X1, X2 |
| EB:B18 | Compatibility and LTS governance | P2 | G7, G8 |
| EI01 | Authoritative repo/stack identity and aliases | P0 | G0 |
| EI02 | Cross-repository contract index and namespaced IDs | P0 | G0 |
| EI03 | Hardware rights and generation-scope admission | P0 | G0, G1 |
| EI04 | Test evidence semantics before promotion | P0 | G0, G1, early-lane |
| EI05 | Boot image/handoff and target program contract | P0 | G1, G4 |
| EI06 | Independent build-tool release lane | P0 | G0, G1, early-lane |
| EI07 | PhysicalAI-CAD draft/validation/generation boundary | P0 | G1, G2 |
| EI08 | Reference EnviroSense profile and coherent deployment | P0 | G1, G2, G3, G4 |
| EI09 | Authenticated runtime events, model admission, context | P0 | G3, G5 |
| EI10 | Separated build/maintenance/factory/runtime authorities | P0 | G1, G4 |
| EI11a | Standalone developer pilot | P1 | early-lane |
| EI11b | Reference-product pilot publishing | P1 | G6 |
| EI12 | Funded maintenance and migration ledger | P0 | G0, G7, G8 |
| EI13 | Silicon and accelerator research interface | P2 | X1, X2, X3, X4 |
| EI14 | Optional agent/site/enterprise profile containment | P2 | G9 |
| EI15 | G0 security track via private advisories | P0 | G0 |
| EI16 | Claims and evidence cleanup | P0 | G0 |
| EI17 | Architecture doc set wave 1 | P0 | G0 |
| EI18 | Evidence store and CI hygiene | P1 | G0 |
| EI19 | Gateway base units | P0 | G0, G3 |
| EI20 | eAI model admission and decomposition | P0 | G3, G5 |
| EI21 | Component boundary migrations | P1 | G1, G3, G9 |
| EI22 | Virtual MCU chain | P0 | early-lane, G1 |
| EI23 | HAL v2 contract migration | P1 | G1, G2 |
| EI24 | eBrowser isolation implementation | P2 | G9 |
| EI25 | EoStudio desktop PhysicalAI-CAD workspace | P1 | G2 |
| EI26 | Media-buffer contract | P2 | G9 |
| EI27 | Component release-lane conformance | P1 | G4 |
| EI28 | Typed results and not-run reporting in component repositories | P1 | G0, G1 |
| EI29 | Contract index coverage for unlisted interfaces | P1 | G0 |
| EI30 | Trust-zone and plane placement for unplaced components | P1 | G3 |
| EI31 | Domain-package (L10) integration path | P2 | G9 |
| EI32 | Application package lifecycle | P2 | G9 |
| EI33 | Owners for unassigned components and tracks | P1 | G0 |
| EI34 | Board-ID derivation for board descriptors | P1 | G1 |
| EI35 | Licence and version metadata consistency | P1 | G0 |
| EI36 | Capability register allocation and owner reconciliation | P1 | G0 |
| EI37 | Flow-matrix extension for engineering-plane, application and companion-device flows | P1 | G3 |
| EI38 | Component catalog completion and diagram placement | P1 | G0 |
| EI39 | Forbidden-flow negative-test lane and AI worker acceptance | P1 | G3 |
| EI40 | Silicon and fabric lanes in the build and evidence flow | P2 | X1, X2 |

## EnviroSense increments

| ID | Former ID | Title | Integration |
| --- | --- | --- | --- |
| ES01 | F01 | host C | ebuild -> native build |
| ES02 | F02 | virtual external MCU | ebuild -> West -> EoSim |
| ES03 | F03 | draft/validated circuit | EoStudio -> hardware -> eBuild gate |
| ES04 | F04 | physical geometry | hardware/MCAD -> EoStudio/eBuild |
| ES05 | F05 | physical device | eos portable/target adapter + boot/firmware + EoSim bench |
| ES06 | F06 | gateway + optional smart monitor | eNet/MQTT, eDB, eSec, eAI optional |
| ES07 | F07 | release/recovery | ebuild + embeddedos-stack + independent signer |

## Contracts

| ID | Contract | Producer | Consumer |
| --- | --- | --- | --- |
| EC01 | Product intent envelope | product team (project author) | ebuild |
| EC02 | Target capability record | target owners (eos, eBoot, ePhysicalAI-PCB-Hardware-Designs, EoSim) | ebuild; portals |
| EC03 | Hardware validation and authorization | ePhysicalAI-PCB-Hardware-Designs | ebuild (HardwareGenerationGate) |
| EC04 | Hardware/software interface | ePhysicalAI-PCB-Hardware-Designs, epu, eFPGA | eos (HAL/drivers); EoSim |
| EC05 | Build plan / task/result | ebuild | ebuild executors; EoStudio; CI lanes |
| EC06 | Test receipt | EoSim + domain owners | release reviewers; embeddedos-stack; portals |
| EC07 | Component release | each producer repository | embeddedos-stack; ebuild |
| EC08 | Stack lock / coherent release | embeddedos-stack | ebuild; portals; release reviewers |
| EC09 | Programming and installation | eFirmware; eBoot | authorized device owner; factory/bench operator |
| EC10 | Observation / request / result | eos (device); gateway units | eIPC; eDB; eNet; eos-eventd; eos-deviced |
| EC11 | Model bundle and task | eAI; eLLM | eAI runtime; gateway units; eos |
| EC12 | Maintenance and support record | embeddedos-stack + maintainers | release reviewers; Foundation governance |
| EC13 | Web/local/worker bridge | EoStudio | ebuild; `www.embeddedos.org` Web Lab (proposed) |
| EC14 | Agent and context | eFlow; eVera; eDB | eSec; gateway units |
| EC15 | Boot-handoff ABI | eBoot | eos |
| EC16 | Firmware image format | eBoot tools; eFirmware tools | eBoot; eFirmware update agent |
| EC17 | Status/error | all runtime components | eos; eIPC; gateway units; ebuild |
| EC18 | Time/counter | eos (device); gateway units | eIPC; eDB; eos-eventd |
| EC19 | Media buffer | eos media capture; drivers | eAI perception; eos-mediad; operator UI |

## Acronyms

| Term | Meaning |
| --- | --- |
| ABI | Application binary interface |
| ADR | Architecture decision record: one decision, its context, consequences, ratification and verification |
| API | Application programming interface |
| ASIC | Application-specific integrated circuit |
| BCI | Brain-computer interface (owned by eNI) |
| BOM | Bill of materials |
| BSP | Board support package |
| CAD | Computer-aided design; ECAD is electronic CAD (schematic and PCB), MCAD is mechanical CAD |
| CI | Continuous integration; in this organisation only the allowlisted workflow files may run it |
| CLI | Command-line interface |
| CPU, GPU, NPU, TPU | Central, graphics, neural and tensor processing units |
| CSP | Content security policy (web) |
| DAG | Directed acyclic graph |
| DFT, ATPG, MBIST | Design for test, automatic test pattern generation, memory built-in self-test (silicon signoff steps) |
| DMA | Direct memory access |
| DPU | Data processing unit |
| DRC, ERC, LVS | Design rule check, electrical rule check, layout versus schematic |
| DSP | Digital signal processor |
| ECC | Error-correcting code |
| EDA | Electronic design automation |
| FPGA | Field-programmable gate array (fabric work is homed in eFPGA) |
| GA | General availability of a qualified release |
| HAL | Hardware abstraction layer (extends `eos/hal`; no separate HAL repository) |
| HIL | Hardware-in-the-loop testing (EoSim integration, bench fixtures) |
| HSI | Hardware/software interface: register maps, memory map, interrupts, pins and clocks generated from one source |
| IDE | Integrated development environment |
| IPC | Inter-process communication (eIPC) |
| IRQ | Interrupt request |
| ISA | Instruction set architecture |
| KEV | Known exploited vulnerabilities catalogue |
| LLM | Large language model (eLLM) |
| LTS | Long-term support; declared only at G8 under ADR-210 |
| MCP | Model Context Protocol, used by agent tool adapters; agent code runs in Z3 and can only propose |
| MCU | Microcontroller unit |
| MMU, MPU | Memory management unit, memory protection unit |
| MQTT | Message Queuing Telemetry Transport, the selected local event protocol |
| NAND, NOR | Flash memory types |
| OCI | Open Container Initiative image format |
| OTA | Over-the-air update |
| OTP | One-time programmable memory |
| PCB | Printed circuit board |
| PDK | Process design kit for a semiconductor process; proprietary PDKs stay in restricted stores |
| PR | Pull request |
| QEMU, Renode | Open-source machine emulators used by EoSim |
| QPU | Quantum processing unit (research only, never in a required control path) |
| RTL | Register-transfer level hardware description (processor cores in epu) |
| RTOS | Real-time operating system |
| SBC | Single-board computer |
| SBOM | Software bill of materials |
| SDK | Software development kit |
| SIL | Software-in-the-loop testing (simulation without physical hardware) |
| SoC | System on chip |
| STEP, STL, 3MF, GLB | Mechanical exchange, 3D print and preview file formats |
| UI, UX | User interface, user experience |
| WAN | Wide-area network; optional, never required for local control |
| WASM | WebAssembly |

## Product and repository terms

| Term | Meaning |
| --- | --- |
| Composer | `embeddedos-stack`, the one place that pins component revisions and declares profiles (formerly eFab; the old URL redirects). |
| EnviroSense | The first reference product: one low-voltage nonclinical environmental monitoring device plus one gateway ([ADR-209](../../decisions/ADR-209-envirosense-first-reference-product.md)). |
| HardwareGenerationGate | The ebuild gate that admits protected hardware output generation only for a verified V0-V4 bundle with valid rights and scope (EB:B02a, EB:B02b). |
| PhysicalAI-CAD | Proposed EoStudio product workflow for drafting hardware; not implemented in any repository today. |
| Web Lab | Proposed browser edition of EoStudio; its path is open decision 3. |
| Journey A / Journey B | The two entry journeys: Journey A for existing native projects, Journey B for a new physical product ([ADR-204](../../decisions/ADR-204-two-entry-journeys-and-three-release-scopes.md)). |
| Release scopes | Independent tool or component; physical design or reference kit; integrated runtime stack ([ADR-204](../../decisions/ADR-204-two-entry-journeys-and-three-release-scopes.md)). |
| Org tooling | eSkill-Pilot, issue-tracker and standup: out of ecosystem scope until scoped. |
| Open private security findings | Security defects reported by the Phase 1 audit and tracked through private advisories under EI15. They are never described in this package. |
