# EoS v10.2.1 — Unified Ecosystem Architecture (adoption edition)

The Open Operating System for Physical AI.

- Author: EmbeddedOS (EoS) Research Foundation
- Date: 15 December 2026
- Status: **proposal.** This is an architecture amendment and adoption plan. It is not an implementation, a hardware qualification, a certification or a long-term support (LTS) commitment. Every Architecture Decision Record (ADR) named here has status *Proposed* until each listed repository ratifies it.
- Audience: product maintainers, platform engineers, hardware and register-transfer-level (RTL) teams, developer-experience teams, security and release owners, research collaborators and partners.
- Companion documents: [end-to-end-flow.md](end-to-end-flow.md), [adoption-map.md](adoption-map.md), [glossary.md](glossary.md), [crosswalk.md](crosswalk.md), [open-decisions.md](open-decisions.md), [backlog/](backlog/), [contracts/](contracts/) and the ADR register [decisions/README.md](../../decisions/README.md).

## 0. Executive decision and document control

Build a modular **engineering-to-runtime platform**, not a large mandatory operating-system distribution. The whole design is organised around one flow:

The flow is: **idea -> engineering -> hardware -> build -> verify -> release -> deploy -> operate -> feedback**.

Each stage has one owner, one contract and one kind of evidence:

- ebuild is the engineering control plane.
- EoStudio is the editing and workspace experience.
- ePhysicalAI-PCB-Hardware-Designs owns hardware facts, computer-aided design (CAD) engines and the V0–V4 validation receipts.
- EoSim owns simulation and hardware-in-the-loop (HIL) integration.
- The selected EoS runtime profile owns physical control, services and intelligence.
- One composer, `embeddedos-stack`, binds independently versioned components.
- Independent release authority, factory authorization and device-side validation close the lifecycle.

A user can enter through an existing native project or through a local PhysicalAI-CAD draft. PhysicalAI-CAD and the EoStudio Web Lab are **proposed** capabilities; neither exists in any repository today (tracked by EB:B08–EB:B10). The user leaves with usable native artifacts and needs no EoS account, cloud service, model or custom kernel.

This edition changes the organisation-wide flow. It does not change the ten stable runtime layer IDs (L1–L10). What it preserves and what it updates:

| Item | Disposition in v10.2.1 |
| --- | --- |
| v10 register (292 entries), 34-flow baseline, six contract examples | Preserved in [baseline/](baseline/); names, counts and superseded plans updated to this design (see [crosswalk.md](crosswalk.md)) |
| v10.1 review | Preserved in baseline; rows M06 and M17 now read "Reported security defect; tracked privately (EI15)." |
| eBuild Master Engineering Design v2 (14 December) | A design revision. It does not change ebuild package version numbers. Kept with wording unchanged; heading and link formatting normalised; two internal links withheld, in [sources/eBuild_v2_source.md](sources/eBuild_v2_source.md) (see [sources/source-inventory.json](sources/source-inventory.json)). |
| OS registry seed | One copy kept: 185 records, catalog only, none supported |
| Tool registry seed | 126 rows, all with decision `evaluate`; none is adopted |
| Original eBuild backlog (18 items) | Preserved unchanged in [backlog/ebuild-original-backlog.yaml](backlog/ebuild-original-backlog.yaml) |
| Ecosystem backlog | [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml): EB:B01–EB:B18 (with EB:B02 split into EB:B02a/EB:B02b) and integration items EI01–EI22 (with EI11 split into EI11a/EI11b). It is a work-item map, not a count of new requirements. |

Registry counts are separate populations with semantic overlap (a simulator can appear in both seeds). Do not add them to requirement counts and do not advertise them as supported targets.

**Phase 1 audit status.** The composer is `embeddedos-stack` (public). The Phase 1 audit (2026-12-15, 30 of the 33 repositories, run twice with some run-to-run variance in security findings) is published as [audit-2026-12/README.md](../../audit-2026-12/README.md). Against the v10.1 review items:

| v10.1 item | Status on 2026-12-15 |
| --- | --- |
| M01 composer and pin disagreement | Confirmed: `manifests/eai-edge.yml` pins v0.1.0 while the superproject CMake defaults to v3.0.0 |
| M02 boot handoff | Reproduced by direct source check (see §4.3) |
| M03 image header version | Header part confirmed (eBoot writes v2, eFirmware parses only v1); "missing signing path" not reproduced |
| M04 EoSim timeout counted as success | Reproduced in the EoSim engine backend (see §11) |
| M05 eAI | Stub-success part confirmed (eAI assessed Experimental); the remaining part is not reproduced |
| M06 | Reported security defect; tracked privately (EI15) |
| M07 standards-compliance claims | Confirmed by public defects EAI-01, EIPC-02, EBUILD-001, EBOOT-001, EBOOT-002, EOSIM-04 |
| M17 | Reported security defect; tracked privately (EI15) |

This document never cites sensitive audit finding IDs. Where the design depends on them it says "open private security findings (tracked via private advisories, EI15)".

### 0.1 Architecture amendments

All ten records are *Proposed*. The register, deciders and ratification records live in [decisions/README.md](../../decisions/README.md). Composition records (ADR-203, ADR-209, ADR-210) are ratified in embeddedos-stack. The last column is copied from the register table; a clause in brackets limits that ratification to the named clause.

| Decision | Proposed direction | Why / acceptance | Ratified in (R) / referenced by (ref) |
| --- | --- | --- | --- |
| ADR-201 | Engineering planes EP0–EP6 are separate from runtime layers L1–L10 | Native build orchestration is useful without EoS; no toolchain or IDE is required on the target | R: ebuild; ref: EoStudio, EoSim |
| ADR-202 | The product envelope references native project files; it is not a replacement language for all tools | Detect read-only, preserve native settings, opt-in overlay with source diff | R: ebuild; ref: EoStudio |
| ADR-203 | One composition authority (embeddedos-stack), one contract index, domain-owned schemas; maps the composer's org-wide build onto the allowlisted workflow files | Composer pins; ebuild executes; hardware keeps exact V0–V4 semantics. Contract home is open decision 4 | R: embeddedos-stack, ebuild; ref: eos, eIPC, eApps, embeddedos-org, embeddedos-org.github.io, `www.embeddedos.org` |
| ADR-204 | Two entry journeys and three release scopes | Standalone tool adoption is independent of custom hardware, enclosure or agents | R: ebuild; ref: EoSim, EoStudio, embeddedos-stack, embeddedos-org.github.io, `www.embeddedos.org`, eBooks |
| ADR-205 | Drafting and evidence generation need no authorization. Only protected output generation (ebuild `HardwareGenerationGate`) needs a verified V0–V4 bundle. Previews and cache hits never bypass it. Signing, manufacturing and field execution are separate authorities | No circular requirement to authorize draft evidence | R: ePhysicalAI-PCB-Hardware-Designs, ebuild, .github (CI and signing separation), eBoot and eFirmware (image-format clause); ref: EoStudio, EoSim, eos |
| ADR-206 | Hardware lives in ePhysicalAI-PCB-Hardware-Designs; epu owns processor cores; eFPGA owns the fabric. Do not create separate HAL or driver repositories (for example eHAL or eDrivers); extend `eos/hal` and `eos/drivers` | One home per artifact class; no duplicate RTL, HAL or CAD engine | R: ePhysicalAI-PCB-Hardware-Designs, epu, eFPGA; ref: eos, eBoot, EoSim, embeddedos-stack, eos-health, eos-aero |
| ADR-207 | Keep v10 operational domains C/I/O/A, seven trust zones Z0–Z6 and local control authority | Inference, workflow, policy and controller keep separate responsibilities | R: eos, eSec, eBoot (boot-handoff clause); ref: eFirmware, eIPC, eNet, eAI, eLLM, eDB, eFlow, eVera, eNI, eSyncBridge-Agents, eBrowser, eOffice |
| ADR-208 | Typed evidence per exact target, operation and artifact, mapped to the org maturity scale (§11) | Tool success, simulation, hardware, product qualification and support are separate dimensions | R: EoSim, ebuild; ref: embeddedos-stack, .github, ePhysicalAI-PCB-Hardware-Designs, eAI, eos-health, eos-aero |
| ADR-209 | First reference product EnviroSense: one physical device plus one gateway | Low-voltage nonclinical sensing first; native EoS kernel and epu are parallel research, not blockers | R: embeddedos-stack; ref: ePhysicalAI-PCB-Hardware-Designs, eos, eBoot, eFirmware, EoSim, ebuild, epu |
| ADR-210 | Start maintenance records now; declare support later | Funded exact configuration, replacement and recovery plan; no 5- or 10-year promise yet | R: embeddedos-stack; ref: .github |

Existing ADR numbers are not renumbered: eos `docs/adr` ADR-012..019 (ADR-019 is Proposed and decides on ebuild), eBoot `docs/adr` ADR-020..022, baseline v10 ADR-101..114, and ADR-001..011 (reserved, unpublished). The eFPGA local records 001–009 are written with a prefix (for example EFPGA-001) so they do not collide. One authority for the firmware image header (EC16) and one for the boot-handoff record (EC15) are named by the EI05 ADR, decided jointly by eBoot, eos and eFirmware; until then both formats are frozen and covered by shared good/bad vectors. The EI05 ADR number is allocated in the register when it is drafted.

### 0.2 How to read and ratify

Precedence has one rule: This edition (architecture.md) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is Accepted; once Accepted, the ADR governs.

Supporting rules:

1. This edition (v10.2.1) supersedes the whole v10.2 package. The v10.2 files, the v10.1-reviewed `EoS_Unified_Design_Document.md` and the 2026-11-15 chat record are history and source records, not release authorities.
2. Published domain-owned contracts (for example the hardware validation contract v1) stay authoritative for their own payloads.
3. [decisions/README.md](../../decisions/README.md) is the register of record for ADR numbers, status, deciders, home repository and supersession.
4. Draft examples in this package are not supported CLI syntax. Changes to repositories are staged as reviewable pull requests (PRs), one per repository, following the org CI policy.

How a repository ratifies: it adds a short local record "Ratifies org ADR-2xx" with its repo-specific consequences. eos and eBoot keep `docs/adr`; every other repository uses `decisions/`, per the org engineering standard.

How to read this file: sections follow the flow (table in §1). "Current state" always means evidence on 2026-12-15 (Phase 1 audit or a direct source check). "Target" means this proposal. Decisions this edition deliberately does not make are listed in [open-decisions.md](open-decisions.md) and referred to as "open decision N". Acronyms are defined on first use or in [glossary.md](glossary.md).

## 1. Unified product architecture: planes, not monolith

<!-- diagram: diagrams/00-end-to-end-flow.mmd -->

```mermaid
flowchart TD
  subgraph EPLANE["Engineering plane EP0-EP6, zone Z5"]
    S1["1 Intent and discovery: Journey A import or Journey B new product"]
    S2["2 Engineering plan EP0-EP3: envelope, resolve, immutable plan and lock"]
    G0{"G0 truth gate: inventory, contracts, owners, rights, EI15 security track"}
    S3["3 Hardware design and validation: hardware-owned V0-V4 workspace"]
    V04{"Exactly one PASS for each of V0-V4 and execution complete?"}
    HGG{"HardwareGenerationGate: request matches pinned bundle, rights and scope valid?"}
    DENY["Deny: no protected callback, no output, no cache restore"]
    S4["4 Native build EP4: native tools through ebuild adapters"]
    S5["5 Verification EP5: native tests, EoSim, HIL, typed receipts"]
    EV{"Required receipts present, fresh, bound to bytes and PASS?"}
    S6["6 Composition: embeddedos-stack locks and profiles"]
    S7["7 Release EP6: candidate, SBOM, provenance, release record"]
    REL{"Independent reviewer approves and signer policy passes?"}
    CAND["Candidate only: no release or production authorization"]
  end
  subgraph RPLANE["Runtime plane L1-L10, zones Z0-Z4 and Z6"]
    S8["8 Factory and provisioning: work order, programming, identity enrolment"]
    FAC{"Target identity, fixture, operator and artifact digest verified?"}
    STOP["Stop: no programming, no enrolment"]
    S9["9 Deploy: device D and gateway G profiles"]
    S10["10 Operate: local control authority, trust zones, observability"]
    S11["11 Update and recovery: staged install and trial boot"]
    UPD{"Compatible, authorized, rollback floor kept, trial health PASS?"}
    RECOV["Recover to the authorized compatible set"]
  end
  subgraph CHANGE["Change control, cross-cutting"]
    S12["12 Feedback and change: issue, triage, ADR, revised plan"]
  end
  S1 --> S2
  S2 --> G0
  G0 -->|"independent tool scope"| S4
  G0 -->|"physical design or integrated scope"| S3
  S3 --> V04
  V04 -->|"no: stays a draft"| S3
  V04 -->|"yes: immutable bundle"| HGG
  HGG -->|"no"| DENY
  DENY --> S3
  HGG -->|"yes: protected generation"| S4
  S4 --> S5
  S5 --> EV
  EV -->|"no: blocked, never promoted"| S4
  EV -->|"yes: integrated stack scope"| S6
  EV -->|"yes: tool or design kit scope"| S7
  S6 --> S7
  S7 --> REL
  REL -->|"no"| CAND
  CAND --> S12
  REL -->|"yes: signed first install"| S8
  REL -->|"yes: signed update"| S11
  S8 --> FAC
  FAC -->|"no"| STOP
  FAC -->|"yes"| S9
  S9 --> S10
  S10 -->|"maintenance window"| S11
  S11 --> UPD
  UPD -->|"yes: confirm set"| S10
  UPD -->|"no"| RECOV
  RECOV --> S10
  S10 -->|"incident or new requirement"| S12
  STOP --> S12
  S12 -->|"revised spec, ADR and new plan"| S2
```

<!-- /diagram -->

The entire flow is the organising thread. The detailed walk-through, with hand-offs and failure exits, is [end-to-end-flow.md](end-to-end-flow.md).

| Stage | What happens | Primary owners | Evidence produced | Section |
| --- | --- | --- | --- | --- |
| Idea | Requirement, issue or ADR; scope and intended use | maintainers, .github register | issue, ADR, change-impact note | §0, §10 |
| Engineering | Import or draft; plan; native configuration | ebuild, EoStudio | immutable plan, diagnostics | §3 |
| Hardware | Draft, validate, generate protected outputs | ePhysicalAI-PCB-Hardware-Designs, epu, eFPGA | V0–V4 receipt bundle | §4 |
| Build | Native builds of firmware, image, model, RTL | ebuild with native tools | artifact digests, task records | §3.3 |
| Verify | Host tests, simulation, HIL, hardware checks | EoSim, domain owners | typed test receipts | §11 |
| Release | Candidate, review, signature, coherent record | embeddedos-stack, release reviewer, eSec policy | signed `release.json`, stack lock | §6 |
| Deploy | Factory programming, provisioning, install | eBoot, eFirmware, hardware fixtures | install transaction, identity record | §10 |
| Operate | Local control, services, optional intelligence | eos and the runtime profile | health, audit, observations | §5 |
| Feedback | Incident, triage, revised spec, new plan | maintainers, eSyncBridge-Agents (optional) | defect ledger, support record | §10 |

The flow has two principal paths joined only by versioned artifacts, qualification and feedback. The engineering path may consume source, toolchains, CAD, models, RTL and tests. The runtime path consumes signed, admitted artifacts and profile-local policy. Neither a developer job nor a website has runtime output authority. All control paths are local; wide-area network (WAN) and hosted services are optional. The ten product layers remain the communication vocabulary. Engineering, manufacturing and lifecycle are cross-cutting planes, not layers 11–30 of a call stack.

<!-- diagram: diagrams/01-ecosystem.mmd -->

```mermaid
flowchart TB
  USER["Idea: developer, researcher or product team"] --> ST["Engineering entry: EoStudio, CLI, Web Lab proposed"]
  ST --> EB["ebuild planes EP0-EP6: discover, resolve, plan, execute"]
  SPEC["Versioned contracts EC01-EC19 and profiles; home is open decision 4"] --> EB
  COMP["embeddedos-stack composer: exact component locks"] --> EB
  EB --> HW["Hardware: ePhysicalAI-PCB-Hardware-Designs, ECAD, MCAD, V0-V4"]
  EB --> SW["Build: native SDKs, eos, firmware, AI, RTL"]
  HW --> EVID["Verify: hardware receipts, native tests, EoSim and HIL"]
  SW --> EVID
  EVID --> REL["Release: independent approval and signing in allowlisted release.yml"]
  REL --> DEV["Deploy: provisioned device, gateway, optional fleet"]
  DEV --> OPS["Operate: observed health, updates, repair"]
  OPS --> TRI["Feedback: issue, ADR and authorized change"]
  TRI --> USER
  REL --> CAT["Developer portals: scoped compatibility and releases"]
  SPEC --> DEV
```

<!-- /diagram -->

### 1.1 Product families and responsibility

All 33 repositories in the org on 2026-12-15 are placed below. "Audited maturity" is the Phase 1 assessed maturity on the org scale (Experimental, Alpha, Beta, Release Candidate, Stable, Production Validated). No repository is assessed Release Candidate or higher.

| Family | Main user value | Repositories | Current state (2026-12-15) | Audited maturity (Phase 1) |
| --- | --- | --- | --- | --- |
| EoS Developer | Import, plan, build, debug, reproduce, publish | ebuild, EoStudio, EoSim, .github | ebuild CLI works but has no green signed release; EoStudio is a Tkinter desktop app plus a canvas-streaming web backend; EoSim simulators run dry-run only in CI | ebuild Beta; EoStudio Experimental; EoSim Alpha; .github Beta |
| EoS PhysicalAI Design | Component facts, circuit, PCB, 3D, enclosure, validation, assembly | ePhysicalAI-PCB-Hardware-Designs; PhysicalAI-CAD workspace (proposed, in EoStudio) | V0–V4 pipeline exists; 0 of 125 products pass; PhysicalAI-CAD exists in no repository | Alpha; PhysicalAI-CAD not applicable |
| EoS Silicon Research | Processor and fabric architecture, IP, RTL, verification, prototypes | epu, eFPGA | Research; eFPGA RTL never simulated (EFPGA-1) | epu Experimental; eFPGA Experimental |
| EoS Core | Boot, kernel or RTOS adaptation, HAL, drivers, storage, control | eBoot, eFirmware, eos | Host builds and tests pass; no verified hardware run; boot handoff and image header disagree | eBoot Alpha; eFirmware Alpha; eos Alpha |
| EoS Connect and Trust | Local messaging, device APIs, identity and policy | eIPC, eNet, eSec | eNet and eSec are design records; their code lives in `eos/net` and `eos/services/{crypto,security}` | eIPC Alpha; eNet Experimental; eSec Experimental |
| EoS Intelligence | Task inference, model lifecycle, governed context, agents | eAI, eLLM, eDB, eFlow, eVera; eNI for its domain | eAI has no model admission; eLLM binding to eAI is planned; eFlow is a host-only v0.1.0 authoring tool; eVera is active as the optional local-first agent UI | eAI Experimental; eLLM Alpha; eDB Alpha; eFlow Alpha; eVera Alpha; eNI Experimental |
| EoS Applications | Scoped operator and application experiences, research domains | eApps, eBrowser, eOffice, eos-health, eos-aero | eApps vendors copies of other repos; eBrowser isolation not implemented; domain repos carry claims under cleanup (EI16) | eApps Experimental; eBrowser Alpha; eOffice Experimental; eos-health Experimental; eos-aero Experimental |
| EoS Enterprise | Self-hosted workplace integrations, site and fleet lifecycle | eSyncBridge-Agents; eFleet deferred | No tags yet; eFleet is not a repository and is deferred | Alpha |
| EoS Ecosystem | Recipes, reference products, docs, compatibility, discovery | embeddedos-stack (composer; eFab is a redirecting alias), embeddedos-org, embeddedos-org.github.io, `www.embeddedos.org` (private), eBooks | Composer CI fails at the artifact quota; stack pages are hand-written; eBooks is an empty scaffold | embeddedos-stack Alpha; embeddedos-org Alpha; embeddedos-org.github.io Beta; `www.embeddedos.org` Beta; eBooks Experimental |
| Org tooling (out of ecosystem scope until scoped) | Internal operations dashboards and skills | eSkill-Pilot, issue-tracker, standup | Not part of any profile; eSkill-Pilot needs a licence decision; issue-tracker's `update.yml` is outside the workflow allowlist | Not audited |

Product family names are presentation groupings. They do not create executable components or repositories. An existing independent tool may ship for a non-EoS use case after its own release checks. The two dashboards in org tooling have no status authority.

### 1.2 Stable runtime layers

| ID | Layer | Target ownership and output | Current state (2026-12-15) |
| --- | --- | --- | --- |
| L10 | Domain applications | eApps, eos-health, eos-aero, customer domain packages; scoped intended use | Research and demo code; readiness claims under EI16 |
| L9 | Operator experience | Dashboard, voice, commissioning, alarms, approval and recovery UX; optional eBrowser, eOffice | No gateway operator UI owner (`eos-apid` owner TBD) |
| L8 | Agentic workflows | eFlow durable tasks (planned), Model Context Protocol (MCP) adapters, eVera (optional local-first agent UI), bounded tools, optional eSyncBridge-Agents | eFlow ships host-only dataflow authoring with one read-only MCP tool; durable tasks are planned; workflow owner is open decision 9 |
| L7 | Intelligence | eAI tensor and model admission, eLLM text generation, delegates, local inference, perception; eNI research | eAI admission absent; eLLM binding planned (EI20, EC11) |
| L6 | Context and data | eDB host storage, event outbox, typed observations, governed retrieval, twin and fusion metadata | eDB provides multi-model storage and a security audit log; outbox and provenance are planned |
| L5 | Platform services | Device, event, API, update, health, media; eIPC, MQTT and eNet; artifact transfer, bounded queues | Socket API and MQTT codec live in `eos/net`; eNet holds design only; eIPC has Go and C implementations |
| L4 | Trust | eSec policy, identity, keys, authorization, audit and receiver enforcement | Implementation lives in `eos/services/{crypto,security}` (Experimental, partly stubs); the move to eSec is open in eSec#5 |
| L3 | Runtime | eos native research or selected RTOS or Linux; scheduler, interrupts, memory, synchronization, host service supervision | eos builds and tests on host; QEMU jobs exist in eos CI |
| L2 | Firmware and platform adaptation | Boot ROM interface, eBoot, eFirmware, board support package (BSP), storage, flash, HAL, drivers, recovery | Handoff and image header mismatches open (EI05); filesystem is RAM-only |
| L1 | Silicon and physical | CMOS/PDK, IP, CPU/MCU/NPU/GPU/TPU/DSP/DPU/FPGA, epu and eFPGA research, interconnect, memory, board, sensors, power, independent protection | No repository has verified hardware evidence |

Cross-cutting concerns: security and privacy, deterministic authority, time, resource admission, evidence, manufacturing, observability, change control, release, recovery, migration, repair, accessibility and support. Media is a cluster across hardware, drivers, L5 streams, L7 perception and L9 experience. World models span observed L6 and predicted L7 state. Neither a world model nor sensor fusion inherits actuation authority because a model is local.

### 1.3 Operational domains and profile placement

| Domain | Function | Required property |
| --- | --- | --- |
| C Control | Valid acquisition, feedback, defined mode, actuator owner and protection | No synchronous dependency on an optional network, model or gateway; fault behaviour defined per workload |
| I Intelligence | Tensor execution, media and perception, model routing, admitted resources | Explicit unavailable, late or invalid results; no fake success; no implicit physical authority |
| O Coordination and data | Events and state, UI, device adapter, workflow, context, agents and MCP | Bounded queues, scoped authorization, reconciliation of ambiguous outcomes |
| A Assurance and lifecycle | Trust, policy, keys, audit, update, health, provisioning and evidence | Receiver-local verification, separate maintenance authority, approved offline policy |

The common substrate is boot, BSP, HAL, drivers, kernel, runtime, storage and networking. Deployment is a selection, not a mandatory layer list. Deployment roles:

- D device
- G gateway
- R robot
- S site, fleet or server (including the distributed or data-centre expansion previously labelled DC)
- E engineering
- X research

Execution substrate (native, RTOS, Linux), hardware class, role and intended use or assurance level are separate dimensions. A quantum processing unit (QPU) is a research external job or service only. The first D target need not include AI. The first G target may run base services without model, agents or MCP. An AI-enabled profile must prove real inference.

**eai-edge is not qualification evidence.** eai-edge v0.1.0 has a structural smoke test wired only as a CTest target in `superproject/eai-edge`. No CI builds it. Since bf799e0 the `ci.yml` pytest run imports and drives it through `tests/test_smoke.py`, although `TASKS.md` still lists composer task T-007 as open. The pins disagree: the manifest says v0.1.0 and the CMake defaults say v3.0.0 (open decision 2). No smoke result is recorded anywhere.

## 2. Repository and artifact ownership

On 2026-12-15 the org has **33 repositories: 32 public and 1 private** (`www.embeddedos.org`). `github.com/embeddedos-org/eFab` redirects to the public `embeddedos-stack` (renamed in commit e6cd0d5). Historical names and their current repositories are recorded in [crosswalk.md](crosswalk.md): eosllm is eLLM, eos-stack and eFab are embeddedos-stack, ePU and eSilicon are epu, eFleet is deferred, and no `eos-specs` repository exists. The repository count is a dated snapshot, not a product count or a supported-stack count.

The table states the **target** responsibility and boundary, and separately the **current state**. Where a "not owned" boundary is broken today, the current-state cell says so and names the migration item.

<!-- diagram: diagrams/02-ownership-and-dependencies.mmd -->

```mermaid
flowchart LR
  SPEC["Contract index: interim .github docs/ecosystem/contracts until open decision 4; eos-specs not created"] --> HW["ePhysicalAI-PCB-Hardware-Designs + epu + eFPGA"]
  SPEC --> RT["eos, eBoot, eFirmware, eNet, eIPC, eSec"]
  SPEC --> AI["eAI, eLLM, eDB, eFlow, eVera"]
  SPEC --> BUILD["ebuild: plans, adapters, native build"]
  HW --> BUILD
  RT --> BUILD
  AI --> BUILD
  IDE["EoStudio"] --> BUILD
  LOCK["embeddedos-stack composer: pins exact versions"] --> BUILD
  BUILD --> SIM["EoSim and owner test tools"]
  SIM --> REV["Independent approval and release"]
  REV --> DEP["Selected stack artifact"]
  DEP --> PORTAL["eApps, docs and portals: verified catalog"]
  ADR["Org ADR register: embeddedos-org/.github decisions"] -.->|"ratified per repo"| BUILD
  ADR -.->|"composition ADRs ratified"| LOCK
```

<!-- /diagram -->

| Repository | Authoritative responsibility (target) | Explicitly not owned (target) | Current state (2026-12-15) | Audited maturity (Phase 1) |
| --- | --- | --- | --- | --- |
| ebuild | CLI, project and build plan, adapter SDK, runner, graph, local resolver, cache, artifact collection, orchestration | Core OS, canonical CAD facts, runtime workflow scheduling, release-key custody | 35 CLI commands (its `docs/architecture.md` says 18). `HardwareGenerationGate` exists with zero consumers. Overlapping functions to reassign: `integration`/`repos` (composer), `model`/`quantize` (eAI), `flash`/`monitor`, `system`. Release workflow failed in 26 of the last 30 runs; not on PyPI; no signed release (EBUILD-002, EBUILD-003) | Beta |
| EoStudio | IDE and workspace, visual editing, draft CAD and 3D preview, debugging UX, user-reviewed changes | Another native build engine, final hardware authority | The build-engine boundary is a target not yet met. `BuildSystemManager` is a parallel dispatcher over about 17 build systems with a silent `make` fallback; embedded targets must move to ebuild adapters (EI21), generic web or mobile builds are a documented exception. About 33 of 43 CLI commands crash (EOSTUDIO-05) | Experimental |
| ePhysicalAI-PCB-Hardware-Designs | Hardware registry, ECAD and MCAD generation and validation, V0–V4 evidence, boards, BOM, hardware/software interface (HSI), factory fixtures, geometry and rights | Kernel scheduler, second gate semantics, proof of fabrication from validation | 0 of 125 products pass and CI runs evidence mode only (EPHYS-003). Producer `eligible_for_ebuild` ignores `execution_complete`. Generated product PCBs are unrouted placeholders. Datasheet claims under EI16 (EPHYS-001) | Alpha |
| EoSim | Simulator and lab adapters, SIL, emulation, co-simulation, HIL, test receipts, faults | Signing; promoting a mock or timeout to a hardware pass | Ships a stdio MCP server (8 tools), REST/WebSocket API and `hil flash`. Test receipts not implemented. Fault injection only in the BCI simulator. QEMU and Renode are dry-run only in CI (EOSIM-03). Engine-backend timeout counts as success (M04) | Alpha |
| epu | Processor architecture, ISA, IP, memory and interconnect, candidate RTL, processor verification | Mandatory silicon dependency, unqualified production control | Has `docs/architecture/`; no ADR log | Experimental |
| eFPGA | Parameterized configurable fabric, fabric configuration and IP, verification | Duplicate epu architecture, claim of fabricated silicon | Must consume the epu roadmap by pinned reference, not a copied table. Only RTL never simulated (EFPGA-1). Local ADRs to be prefixed EFPGA-001.. | Experimental |
| eos | Native kernel research; portable contracts and adapters, BSP, HAL, drivers, local control, platform, device and storage services | LLM reasoning, build scheduler, cloud control authority | Code also lives here for other owners: `net/`, `services/{crypto,security,ota,pkg}`, `pkg/`, `systems/`, `layers/ai`. HAL v2 requirements not met (§4.3). Filesystem RAM-only. Boot-params reader declared, not implemented | Alpha |
| eBoot | Target-specific boot authentication, selection, recovery and authorized handoff | General application policy, arbitrary flash programmer | Ships `tools/eflash.py` (flash and erase). Candidate only for stm32f4-class targets (13 ports with jump, 3 with `flash_write`, no hardware runs). Writes image header v2. Handoff vectors and a CI drift test exist | Alpha |
| eFirmware | Image tools and packaging, update and install integration, compatible protected programming | Second boot authority, unilateral signing, arbitrary writes | Parses image header v1 only. Update agent and transports "Not started". README claims it owns the format; one image-header authority is named by the EI05 ADR. No tagged release yet | Alpha |
| eIPC | Peer-authenticated host messaging and suitable bindings | Physical control permission from transport alone; MCU Go daemon | Also contains broker, registry, health, policy and audit services; whether they stay transport-local or move to eSec or eDB is decided under EI21. `eipc-server` is an unqualified demo binary. False compliance docs (EIPC-02) | Alpha |
| eNet | Networking design record and contracts | Duplicate protocol stack for brand reasons | Design only. Implementation stays in `eos/net` (lwIP per eos ADR-014) until the eNet README move criteria are met | Experimental |
| eSec | Trust, crypto and provider integration, identity, policy, audit, security lifecycle | Engineering agents or browsers holding release keys | Code lives in `eos/services/crypto` and `eos/services/security`; move criteria do not exist yet (eSec#5 open). No CODEOWNERS. Z1 units have no implementation (EI19) | Experimental |
| eAI | Model bundle semantics and admission, tensor runtime and delegates, optional model build and evaluation adapters | General toolchain graph, direct actuator access | Boundary broken today: eAI contains field-protocol, agent, secure-boot, update, BCI and LLM-catalogue code that EI20 moves to their owners. Unbuilt backends return stub success. Decomposition is EI20. False compliance docs (EAI-01) | Experimental |
| eLLM | Optional local text engine under the eAI contract | Control scheduler, general model registry authority | Binding status "planned"; the `eai_*` mapping is an open gap; adapter work is EC11 under EI20. eAI's runtime API already names eLLM as the first implementation; whether `EAI_LLAMA_CPP` (off by default) stays as a fallback is recorded in EI20. No CODEOWNERS | Alpha |
| eDB | Host state, events, tasks, provenance and context storage | Mandatory MCU database, duplicate artifact registry, its own identity or authorization authority (delegated to eSec) | Owned today: multi-model storage and a security audit log. Planned: events, outbox, tasks, provenance. Encryption at rest is not verified. Library mode only in profiles until provenance, outbox and power-loss tests exist | Alpha |
| eFlow | Durable task and flow execution, tool orchestration, MCP binding (target) | Physical actuator owner, ebuild compile scheduler | Today: v0.1.0 host-only dataflow authoring (schema, validator, host simulator) with one read-only MCP tool. Durable tasks, target code generation and its own MCP adapter are planned. Generated device code is a Z0 artifact. Gateway durable-workflow owner is open decision 9 | Alpha |
| eVera | Optional local-first agent UI (L8), Z3 | Release or device signing authority, direct device access | Active (user decision 2026-12-15); the `.github` canon check will stop forbidding the name. Wheel builds but cannot be imported. Excluded from deployable profiles until the EI14 Z3 criteria pass | Alpha |
| eNI | Neural-interface and biosignal research, separately authorized data and intended use | General networking, baseline control | Stimulation is human-directed actuation: simulated only unless separately approved, with an independent protection owner. One BCI owner (eNI) instead of eAI `bci/`. ARM CI job builds nothing | Experimental |
| eSyncBridge-Agents | Self-hosted enterprise connector workers, agent and tool integration | Shared all-tenant credentials, mandatory central hosted server | No tags yet; connector credential scoping not verified | Alpha |
| eos-health | Scoped health-domain research with independently approved evidence | Clinical suitability inherited from the OS | Only `docs/architecture/.gitkeep`; no device firmware image; false compliance and readiness claims (EH-01, EH-03). Hardware to be registered in ePhysicalAI-PCB-Hardware-Designs; OTA via eFirmware, eBoot and eSec | Experimental |
| eos-aero | Aerospace research and domain-specific evidence | Inherited flight qualification | Same actions as eos-health | Experimental |
| eApps | Optional application catalog, compatible signed packages, distribution | Boot or init, unrestricted installation | Vendors plain copies of eDB, eBrowser and eOffice (182 files). Catalog and schema have no digest, signature or compatibility fields. Migration to pinned refs is EI21 | Experimental |
| eBrowser | Isolated browser experience | Trusted device or maintenance path | Isolation is a requirement and is not implemented. The JS engine is a stub. web-app, mobile and extension are separate JavaScript products | Alpha |
| eOffice | Productivity apps | Duplicate core data or identity services | Runs its own identity and user store, generic storage and AI providers today. Migration identity -> eSec, storage -> eDB, AI -> eAI is EI21 | Experimental |
| eBooks | Long-form education tied to scoped status (target) | Runtime dependencies | Empty GitBook scaffold. The books live on `www.embeddedos.org` (14 titles) and embeddedos-org.github.io (13 cards). Either move them in or drop eBooks as an EI11b co-owner | Experimental |
| .github | Shared PR, issue, CI and review conventions; reusable workflows; canonical standards; **org ADR register** | Component implementation, signing keys in untrusted CI | Hosts `reusable-workflow-guard` and `reusable-approval-gate`. `governance/repositories.json` has 26 entries, stale eosllm, no owner field (GH-02). Canon check currently forbids eVera; to be changed | Beta |
| embeddedos-stack | Composer: stack locks, recipes, integrated release and support records, conformance execution | Product implementation (target) | Also ships the legacy `efab` PCB BOM/DRC/Gerber toolkit: advisory only, never V0–V4 evidence; relocation is open decision 5; docstring overstates DRC coverage (ES-04). `unified-build` 0 of 283 runs succeeded (ES-02); CI fails at artifact upload (ES-03); four versions disagree (ES-05). `ecosystem.json` lists 29 projects. No ADR log, no CODEOWNERS | Alpha |
| embeddedos-org | Website content pending merge or retirement (not the inventory) | Inventory authority, hand-written compatibility assertions | Tests failing; CI green only because masked. Not the org inventory today; the single inventory authority is open decision 1 | Alpha |
| embeddedos-org.github.io | Developer catalog, stack recipes, quickstarts, evidence-derived status (target) | Duplicate source of qualification | `stacks/eai-edge.html` is a hand-written snapshot with an `eFab/blob/main` link and copied upstream claims; to be generated from embeddedos-stack manifests with links to `embeddedos-stack/blob/master` | Beta |
| `www.embeddedos.org` (private) | Public launcher and brand experience; proposed Web Lab route | Hosted native runner by default | `/cad/` is already used by static KiCad files; the Web Lab path is open decision 3 (proposal `/eostudio/lab/`). CI failing on every master push since 2026-10-31 (WWW-1). `stack-data.ts` wrongly calls eVera and embeddedos-stack private | Beta |
| Org tooling: eSkill-Pilot, issue-tracker, standup | Out of ecosystem scope until scoped | Any status or release authority | Not in any profile. eSkill-Pilot has no LICENSE and lists non-commercial and copyleft upstreams; licence decision required. issue-tracker `update.yml` needs an allowlist rename or exemption | Not audited |

**Owners.** Named owners, backups and the release reviewer per repository are open decision 7. 11 of the 30 audited repositories (14 of 33 including org tooling) have no CODEOWNERS file on their default branch, checked 2026-12-15. They include the composer and eSec. G0 exit requires at least two CODEOWNERS per repository in the first profile and a release reviewer who is not the change author.

**Conditional homes.** No new repository is created until the new-repo criteria are met: stable interface, identified users, owner and backup, independent cadence, rights and funded maintenance.

- Cross-project contracts and schemas: partial equivalents exist (eos `docs/adr`, schemas in ePhysicalAI-PCB-Hardware-Designs, `eos/schemas` duplicated in ebuild, eBoot configs, `embeddedos-stack/schemas/component-v1.md`). The permanent home is open decision 4: `embeddedos-stack/schemas` or a future specs repository. The contract index is published in embeddedos-org/.github docs/ecosystem/contracts/ until open decision OD-4 names a permanent home. Domain schemas stay with their producers.
- Fleet lifecycle: the current home is eos services plus embeddedos-stack records. The split trigger for a separate eFleet is a stable separate service with its own maintainer and an independent release cadence, decided by the embeddedos-stack maintainers.
- Conformance: stays in embeddedos-stack until independent consumers need a separate release cadence.
- eMedia, eOTA, eWeights, eObserve, eTwin, eRegistry and eGateway remain capabilities, not repositories.

**Vendored sources.** Provenance pins (`core/UPSTREAM.yaml`) and a ratchet drift guard (`vendor-drift.yml`, baselines 41 and 46) already exist in ebuild. eos ADR-019 (Proposed) plans to replace the copies through the ADR-017 mechanism. The pins are 228 and 244 commits behind upstream. `layers/eai`, `layers/eni`, `layers/eipc` and `layers/eosuite` have no pin or guard, and eosuite is still edited in place. Remaining work: accept ADR-019 and ADR-017, drive drift to 0, bring `layers/*` under the same policy, build from pinned sources by default and take URLs from one pin source. `vendor-drift.yml` must fold into an allowlisted workflow file.

A source repository owns its code and local manifests. A dependency is a pinned component and declared interface, not a copied subtree. Component releases must not depend on the composer or a complete EoS install to build. A cross-project breaking change uses linked reviews and a compatibility window; a new composer lock records the tested combination without forcing every repository onto one version. Do not reset package versions to architecture document numbers.

## 3. Engineering plane: ebuild and EoStudio

Flow stages: **engineering** and **build**.

The eBuild v2 design proposes seven engineering planes. They are named **EP0–EP6** so they never collide with runtime layers L1–L10 or with backlog IDs (always written EB:Bnn). Keep existing CLI and manifest semantics and add logical modules incrementally around the actual implementation. ebuild stays a modular Python host application; do not require microservices or introduce a second native compiler or build engine.

| Plane | Responsibility | Outputs and owner |
| --- | --- | --- |
| EP0 Experience | CLI, Python SDK (proposed), EoStudio desktop and web, VS Code and CI | One plan, result and diagnostic contract; ebuild plus UI adapters. EoStudio `ebuild_backend.py` is today's CLI consumer and gets a conformance fixture |
| EP1 Intent and discovery | Project workspace, read-only detection, optional overlay, `build.yaml`, `eos.yaml` and optional `project.yaml` | Native files remain authoritative; normalized refs; explicit ambiguity |
| EP2 Planning | Schema resolution, target, board, SDK and tool profile, cross-component compatibility, policy | Immutable plan and lock with defined resources |
| EP3 Execution | Graph scheduler, isolated native process runner, cache, log, cancel | Task records, artifact digests and staging; not another compiler graph |
| EP4 Engineering backends | Native CMake, Make, Meson, Cargo, Kbuild, West; Linux and vendor SDKs; CAD; model; RTL | Selected operations, versioned adapter interfaces, owner outputs |
| EP5 Verification | Native tests, hardware validation, EoSim, bench HIL, CAD, RTL and model checks | Independent test receipts per fixture and exact inputs |
| EP6 Delivery | Manifest, SBOM, provenance, rights, review, authorized publishing | ebuild prepares the candidate; the release signer and composer authorize and record |

The `sources/` module tree in the eBuild v2 design is a **target logical map**. Each module maps to a current file where one exists, for example `core/graph.py`, `core/scheduler.py` and `packages/cache.py` (a marker today, not a content-addressed cache).

### 3.1 Two adoption journeys

**Journey A (existing projects).** discover -> doctor -> detect native configuration -> user selects if ambiguous -> preview overlay and plan -> build and test with native tools -> view exact native commands and logs -> optional profile switching, simulation, packaging and EoS module integration.

- No source edits by default. Native users can reproduce the work outside ebuild.
- No product design or V0–V4 dependency for ordinary C compilation.
- Any hardware-derived generator stays protected whichever entry path triggers it. The protected commands are inventoried in EB:B02a.

**Journey B (new physical product).** select a reviewed redistributable design or import your own -> local draft edit -> validate circuit graph and component facts -> hardware-owned validation workspace -> exact immutable V0–V4 evidence -> protected output generation -> native firmware, image and model builds -> simulation and optional physical assembly and HIL -> coherent product release.

- A preview may remain a local, exportable draft even when blocked; it is clearly labelled unapproved.
- Never invoke a protected generator, produce a protected artifact or restore protected cache output by relabelling the task as preview.
- No original EoS board is a user-remixable template today (§4.1). A reference design is not automatically safe to fabricate.

A developer may stop at a native build, a local CAD preview, isolated firmware, a qualified component or a complete stack. Do not require unrelated components, sign-up, upload of proprietary source, the EoS kernel or a subscription.

<!-- diagram: diagrams/03-adoption-journeys.mmd -->

```mermaid
flowchart TD
  ENTRY["No account required"] --> EXIST["Import existing native project"]
  ENTRY --> REMIX["Open or remix PhysicalAI-CAD example, proposed"]
  EXIST --> PROBE["Read-only detect + doctor + overlay preview"]
  PROBE --> NATIVE["Native build and test: no EoS dependency"]
  REMIX --> RIGHTS{"Design marked redistributable by EI03?"}
  RIGHTS -->|"No"| VIEW["View-only board"]
  RIGHTS -->|"Yes"| DRAFT["Local draft schematic, BOM and 3D view"]
  DRAFT --> VAL["Hardware-owned validation pipeline"]
  VAL -->|"Exact V0-V4 PASS and rights"| GEN["Protected generation via HardwareGenerationGate"]
  VAL -->|"Non-pass"| DRAFT
  GEN --> NATIVE
  NATIVE --> EVAL["Optional EoS modules, virtual target, physical target"]
  EVAL --> REL["Qualified profile + signed release when eligible"]
```

<!-- /diagram -->

### 3.2 Adapter boundary and compatibility

`BackendAdapter` is a **new interface**: read-only `probe`, `capabilities`, `inspect`, `plan`, `collect`, `diagnose`. The existing `ebuild.plugins` entry-point group is declared but empty, and its hooks are called only from tests; ebuild `llms-full.txt` is wrong to say plugins load at startup.

Adapter rules:

- Inspection must not execute project scripts; even native configure may execute code.
- A planned task declares argv, cwd, inputs, outputs, exact tools and environment, execution policy, resource limits, timeout, authorization class and expected result. Never concatenate shell strings from YAML.
- Imports, plugins, build scripts, Git hooks, archives and downloads are treated as untrusted.
- Native tools keep their own dependency solver and compile graph. ebuild plans only cross-component constraints and operations.
- Unknown required capabilities fail; optional ones report "unsupported" explicitly.
- `--backend auto` reports ambiguity instead of silently taking the first match (decided in EB:B05).
- `build.yaml` gets a `schema:` discriminator and unknown-key warnings (EB:B03).

| Workflow | Native tool or fixture | Evidence required before claiming compatibility |
| --- | --- | --- |
| Host baseline | CMake + Ninja, then Make, Meson, Cargo, Kbuild | Native parity; clean, header-change, no-op and failure paths; output location; supported hosts |
| MCU | Zephyr West and Sysbuild on one virtual target and one board; authoritative adapter is ebuild `firmware.py` (the eos C `zephyr_backend` is a separate path) | Pinned workspace and SDK, real compile and boot or test (EI22); target role, not OS-wide support |
| Other RTOS and vendor | FreeRTOS, NuttX, RT-Thread; PlatformIO; ModusToolbox | One explicit native port or SDK and one real target fixture per expansion |
| Linux | Buildroot small image fixture, then Yocto layers and BitBake | Pinned host, toolchain and image; QEMU boot where supported; board separately |
| CAD | Approved KiCad and hardware-owned generator; MCAD CadQuery or OpenSCAD candidates | Connectivity parity, ERC, DRC, geometry, physical fit, rights |
| AI | eAI and eLLM plus LiteRT, ONNX Runtime or a vendor backend candidate | Real reference vectors; peak memory, latency, accuracy, security, licence |
| Silicon | Verilator, GHDL, ModelSim or Questa where licensed; Yosys or vendor synthesis | Pinned RTL test, timing and functional evidence; FPGA board separately |
| Robotics | ROS 2 colcon, selected simulation and driver; later PX4, SDV, AAOS | Domain fixture and authority boundary; no flight or safety claim |

**Commands.** Existing: `build`, `test`, `sim`, `doctor` (with `--json`). New option: `doctor --target`. New commands: `detect`, `import --dry-run` / `--apply`, `plan --json`, `artifacts list`, `release --dry-run`. New commands ship only after compatibility tests (EB:B04). `ebuild sim` runs a QEMU stand-in and its results are not EoSim evidence. The composer manifest header mentions `ebuild --profile eai-edge`, but that option does not exist; consuming composer locks with commit SHAs and digests is part of EB:B03 and EI01.

**Host support** is a matrix (OS and version, architecture, shell, Python, native tool or SDK, adapter, operation), not one "cross-platform" badge. Python metadata is inconsistent today: pyproject `>=3.8`, README 3.8+, compatibility.md 3.9, CI 3.11–3.13, CITATION 3.0.0 vs 3.0.1; Windows is tested only on a Server image. EB:B01 reconciles these. Offline mode means no undeclared network retrieval. Default install is a small core; optional extras are isolated; tool downloads and licensed SDKs need explicit consent. Missing prerequisites are diagnosed, never reported as success.

### 3.3 Immutable project and task graph

Configuration files, with one lock and one schema ID:

- `build.yaml` and `eos.yaml` keep their existing semantics.
- `project.yaml` is an optional product envelope (contract EC01). It references native files, circuit and mechanical sources, model manifests and profile IDs. It does not redefine compiler flags, pin mapping or hardware checks. Its single draft schema ID is registered under EC01 in [contracts/contract-index.csv](contracts/contract-index.csv); the eBuild v2 source example `ebuild.product/v1` is superseded.
- There is one project lock. ebuild already writes `ebuild.lock`; EB:B03 decides whether "project lock" is that file or a rename of it, and must not add a third configuration file or a second lock.
- The composer `stack.lock` (EC08) records selected EoS components, ABI and schema compatibility, deployment and release.
- The project lock references the `stack.lock` digest. `stack.lock` never references the project lock. `release.json` references both. Neither depends on the final release digest.

Include full commit and artifact identities; a mutable tag is a discovery alias only. Builds use only the pinned revision unless the user sets an explicit, recorded override. `ebuild integration`, `setup` and `repos set-branch` either become stack-lock consumers or are deprecated (EB:B03).

The no-compile-graph rule applies to the new cross-component DAG only. The DAG models component-level tasks:

- Validate cycles, unique output owner, declared prerequisites, bounded ready queue, CPU, RAM, disk, tool licence and device leases.
- A task whose prerequisite fails is blocked, never promoted. Optional skips only where policy declares the step not required.
- Cancellation terminates descendants safely, revokes the lab lease and collects diagnostics. Side-effect tasks need reconciliation, not pretend rollback.
- Use plan-specific staging and atomic promotion for files. Physical programming is a separate explicit transaction and cannot be made atomic by a file rename.
- Re-check artifact bytes and policy before promotion; revalidate authorization for protected output before cache materialization or callback.
- A cached artifact is not a newly executed test; it carries lineage, scope and validity.
- Default non-cacheable: signing, flash and debug, externally visible writes, time-dependent, secret, network or non-hermetic tasks.
- The action key binds schema version, adapter, executable bytes, source, locks, environment allowlist, declared inputs and upstream digests. Never include secret values, never restore one tenant's private artifacts to another.
- No bit-identical reproducibility claim until two clean comparable builds have been compared; record functional equivalence separately.

In the build DAG, hardware-derived CAD exports and generated firmware headers come only after a node "verified V0–V4 bundle + `HardwareGenerationGate`" (§4.1).

<!-- diagram: diagrams/05-build-dag.mmd -->

```mermaid
flowchart LR
  RES["Resolve project + target + exact lock"] --> HSI["Pinned HSI and board bindings"]
  RES --> ENV["Pinned host, tools and SDK"]
  HSI --> FW["Firmware native build"]
  ENV --> FW
  ENV --> OS["Linux image, optional profile"]
  ENV --> ML["Model build, optional"]
  HSI --> HGG["Verified V0-V4 bundle + HardwareGenerationGate"]
  HGG --> CAD["Approved hardware + enclosure exports"]
  FW --> VERIFY["Declared test suites + artifact manifests"]
  OS --> VERIFY
  ML --> VERIFY
  CAD --> VERIFY
  VERIFY --> REL["Release candidate + SBOM + provenance"]
  REL --> APPROVE["Independent review and signature"]
  APPROVE --> LOCK["Published release + exact compatibility record"]
```

<!-- /diagram -->

## 4. Hardware, PhysicalAI-CAD, silicon and protected generation

Flow stage: **hardware**.

### 4.1 Separate design, validation, generation and production

The public hardware validation contract v1 owns validation semantics. Its five gates are V0 schema, V1 sanity, V2 cross-artifact invariants, V3 golden cases and V4 corner and failure cases.

- **Eligibility** is the per-product receipt verdict that `HardwareReceiptVerifier` recomputes from pinned bytes: complete execution, exactly one result for each of V0–V4, all PASS, overall PASS, with required warnings blocking.
- Gate-mode exit status is a CI convenience, not an authorization. `--mode evidence` may write correct non-pass receipts and succeed as a reporting run.
- `all_products_executed` inventory coverage is not execution completeness or eligibility.
- Missing tool, unavailable, skipped, stale or different bytes, incomplete or inconclusive never count as pass.
- The producer's `eligible_for_ebuild` currently ignores `execution_complete`. Consumers recompute eligibility (as ebuild does) and the hardware repository fixes the producer.
- Validation receipts are evidence, not fabrication, safety or regulatory approval. Do not change the contract because a new ebuild status name is convenient.

**No product is eligible today.** 0 of 125 products pass (EPHYS-003) and CI runs evidence mode only. At G0 the hardware owner picks one product, drives it to a gate-mode PASS, and then CI runs `--mode gate --product <id>` as a required check. ERC, DRC and parity are re-run from source in CI with a pinned `kicad-cli`. Datasheets are linted for unsupported regulatory and maturity claims before a product enters G0 (EPHYS-001, EI16).

**Authority boundary and noncircular flow.**

- A hardware-owned, isolated validation workspace may build and test draft and candidate engineering artifacts under the contract's process. That process is not an ebuild bypass and not a release generator.
- Keep four stores separate: untrusted preview workspace, validation-owned inputs and outputs, protected generation staging, production artifact store.
- The hardware owner freezes the design inputs, runs the contract pipeline and publishes an immutable source, receipt and evidence bundle.
- ebuild verifies that the requested product ID matches the pinned bundle and that the bundle is eligible before calling any protected downstream generation callback, including restoring existing output from cache.
- A new draft needed for validation stays in the validation lane. Do not weaken the gate to resolve a cycle.

**`HardwareGenerationGate` coverage (EB:B02a).** The gate exists in ebuild and has zero consumers. EB:B02a (depends only on EB:B01; issue embeddedos-org/ebuild#156) wires and tests it for the ungated writers: `pipeline --hardware`, `analyze`, `generate-project`, `generate-boot`, `generate-board`, `build --board`, `sdk` and `package-deliverable`, plus cache-restore denial. Every entry point is classified by input lineage, operation and output effect, not by plugin-supplied labels. Denial tests assert that no callback ran and no protected directory or output changed. Rights and scope checks are new work in EB:B02b (depends on EB:B02a and EI03).

**Binding.** Bind canonical repository identity, full Git commit, contract version, full schema-set and receipt-schema digests, product bundle and receipt digests, product ID, verified evidence and scope. A hash proves identity and integrity, not producer authority; release also checks authenticated source, approved review and rights. Re-verify on materialization and before promotion; never reuse a receipt for a changed PCB, model, requirement or engine, or for another product. A generator authorization is not a release signature, factory permission or device activation. Factory and flash steps check target identity, physical fixture, maintenance mode, operator and exact artifact. No autonomous agent invokes irreversible operations.

**Rights.** All 21 `boards/eos` designs are all-rights-reserved. The EoS Research Foundation holds a revocable licence (30 days' notice) that does not allow passing the designs on, so they cannot be user-remixable templates. Mirrored boards keep their vendor licences. Generic libraries and the generator are MIT. Scope preview, export, redistribution, derivative design, fabrication and firmware packaging separately; EI03 marks each design, and EB:B10 offers remix or export only for designs EI03 marks redistributable and labels the rest view-only. Proprietary PDK (process design kit), IP and board files stay in restricted stores. A licence review is a hard gate.

<!-- diagram: diagrams/04-hardware-authorization.mmd -->

```mermaid
flowchart TD
  DRAFT["Untrusted draft or existing source"] --> CHECK["Hardware owner: validation workspace"]
  CHECK --> RECEIPT["Immutable bundle, exact V0-V4 results and evidence"]
  RECEIPT --> GATE{"EB:B02a HardwareGenerationGate: requested ID matches pinned bundle, digests match, all required PASS?"}
  GATE -->|"No"| DENY["Deny: no protected callback, output or cache restore"]
  GATE -->|"Yes"| RIGHT{"EB:B02b: rights, scope and execution permission valid per EI03?"}
  RIGHT -->|"No"| DENY
  RIGHT -->|"Yes"| STAGE["Authorized isolated candidate generation"]
  STAGE --> OUT["Validate outputs, recheck binding, atomic promote"]
  OUT --> SIGN{"Independent product release policy passes?"}
  SIGN -->|"No"| LAB["Candidate only; no release or production authorization"]
  SIGN -->|"Yes"| PKG["Signed release manifest; separate factory or flash approval"]
  DRAFT --> PREVIEW["Separate local preview: not a hardware authorization"]
```

<!-- /diagram -->

### 4.2 PhysicalAI-CAD product workflow (proposed)

PhysicalAI-CAD is proposed; it exists in no repository (0 hits across 30 default branches). EB:B08 covers AutoSchematic, EB:B09 the enclosure and EB:B10 the web launch only; the desktop workspace is tracked as EI25 and must exist before G2.

| Phase | Inputs | Output and validation |
| --- | --- | --- |
| Draft circuit | Typed circuit YAML or visual editor, explicit units, known component facts | Canonical pin and net graph; unknown facts flagged; no inferred electrical compatibility |
| AutoSchematic | Verified symbol and pin registry, layout constraints | Deterministic grouped placement and wiring; anchors preserved; connectivity parity on re-import; required ERC |
| AutoPCB | Footprint rights, stackup, outline, net classes, placement and clearance rules | Draft PCB candidate, routing completion, parity and DRC; no fabrication authorization |
| AutoDatasheet | BOM, part sources and revisions, declared calculations and measurements | Provenance, pinouts, power and assembly record; estimates clearly separate |
| AutoMechanical | Validated STEP geometry, connector positions, mounting, loads, tolerance, materials | Parametric enclosure STEP, STL, 3MF and GLB preview; interference, wall and mesh checks |
| Firmware mapping | Exact HSI and board profile, peripheral instance, logical pin, clocks, reset, DMA | Generated headers or scaffolding only from authorized inputs; real target tests |
| Assembly | Physical board and measured geometry, authorized work order and fixture | Test print and fit, calibration, controlled assembly and programming; manufacturing release separate |

Rules:

- No schematic-to-enclosure geometry guess. Electrical intent, PCB layout and mechanical offsets stay independently editable; generated artifacts derive from authoritative sources.
- Change invalidates evidence: PCB geometry invalidates enclosure evidence; register, board or pin map changes invalidate BSP, driver, generated firmware and their tests; model or preprocessing changes invalidate evaluation; tool or schema changes invalidate affected receipts. Impact analysis selects reruns; it never waives required gates.
- ebuild coordinates, EoStudio edits, the hardware repository owns ECAD and MCAD engines and validation. KiCad, SPICE and MCAD libraries are adopted through adapters, not competing engines.
- The legacy `efab` toolkit in embeddedos-stack is advisory and never V0–V4 evidence.
- A browser draft can offer SVG, 3D and ZIP with rights and honest labels. No claim that KiCad, SPICE, native compilers or arbitrary SDKs run in every browser.
- Printer G-code only with an explicit printer, material and slicer profile and review. Geometric checks are not fit, strength, thermal or safety qualification.

### 4.3 Semiconductor and low-level engineering

Board facts live in ePhysicalAI-PCB-Hardware-Designs; descriptors in eos, EoSim and eBoot are derived from them and carry the board ID. Hardware-repository RTL is validation fixtures only; eFPGA owns the fabric and epu owns the cores. EPU core-mix experiments and eFPGA fabric profiles remain research, not supported core counts or speed and power guarantees. Choose one measured workload, compare commodity CPU, MCU and NPU, and validate the candidate before FPGA or ASIC investment. Never claim zero latency or that resident weights remove the memory wall. Keep digital and analog design, firmware, FPGA bitstreams, netlists and ASIC layout and masks distinct; each is a separate artifact class with its own verification.

| Artifact class | Verification required | Owning repository | Gate |
| --- | --- | --- | --- |
| Processor ISA, ABI, cores, RTL | Pinned simulation on a real test fixture; UVM/SVA (OVM only for legacy), formal and equivalence checks, CDC/RDC where justified; functional and code coverage; review | epu | X1–X2 |
| Configurable fabric and bitstreams | RTL simulation in CI (EFPGA-1), timing, board test separately | eFPGA | X2 |
| Board, BOM, assembly, fixtures | V0–V4, ERC, DRC, parity, fit | ePhysicalAI-PCB-Hardware-Designs | now (G0–G2) |
| HSI (register maps) | Generated headers, simulation register tests, BSP, device tree and driver agree | hardware owner + eos | G1 |
| Physical design and signoff (DFT, scan, ATPG, MBIST, timing, DRC/LVS, PVT, IR/EM/SI/PI) | Signoff tools under licence, PDK rights | epu / eFPGA with partners | X3 |
| Packaging, fab, wafer and final test, characterization | Funded signoff and silicon evidence | epu / eFPGA with partners | X4 (candidate) |

Language and tool choices: C, C++, Verilog, SystemVerilog, VHDL and Rust where justified; Perl, Python and Tcl for tooling. Commercial tools (Cadence Virtuoso and Spectre, ModelSim and Questa, Vivado) only for a justified target; open Yosys, OpenROAD, Verilator, GHDL and STA candidates where appropriate. Git or Perforce owns each artifact class once; inputs stay reproducible, tool access stays licensed and evidence is kept. **EDA tools never run on deployed device controllers.**

Low-level contracts:

- **Processor and interconnect.** ISA and ABI, privilege and memory ordering; SMP application cluster vs AMP controller; IRQ and DMA ownership, cache coherency, reset, clock and power, and common-cause risk. AXI, AXI-Lite, AXI-Stream, AHB, APB, NoC and selected buses with bridge, error, timeout and access rules. DDR, LPDDR and HBM controllers and their PHYs, SRAM, TCM, cache and ECC are distinct from persistent media. CPU affinity, Linux remoteproc or a separate process are not automatic isolation.
- **Storage (current state).** No raw NAND or managed-media backend exists; the eos filesystem is RAM-only and offsets are `uint32`. Target: pick an upstream (for example littlefs on NOR), use 64-bit offsets and add power-cut tests. Raw NAND needs exact page, block and OOB geometry, ROM boot copies, ECC, bad-block rules, wear, retention and power-failure behaviour, with UBI/UBIFS or qualified target-specific flash management where selected. SLC, MLC, TLC and QLC mean 1, 2, 3 and 4 bits per cell; they are not flashing modes or a universal endurance figure. NOR needs tested erase, program and XIP stall behaviour. Managed eMMC, UFS, SD and SSD have internal FTL and ECC; the host uses block and flush interfaces with real durability tests and does not implement a second FTL. Record the exact media, vendor firmware, geometry, capacity, write amplification and end-of-life or migration plan. A model fitting in flash does not imply it fits in RAM.
- **HSI.** Each hardware block has one authoritative register description (SystemRDL, CMSIS-SVD or IP-XACT are candidate formats). Generated headers, simulation register tests, the BSP, the device tree and the driver must agree with it.
- **HAL (current state).** `hal.h` covers core GPIO, UART, SPI, I2C, timer, IRQ and tick. `hal_extended.h` covers ADC through GPU, including watchdog and RTC. Power and crypto are separate eos subsystems. No raw NAND API exists. HAL work extends the current `hal/include/eos` layout.
- **HAL v2 requirement (not met today).** Explicit status, output capacity, bounded timeout, context, ownership and reset on every call. Today there are `void` writes, a `bool` `gpio_read` and no SPI or I2C timeout. The migration is tracked as EI23 (status codes per EC17). No arbitrary MMIO from userspace agents; kernel or RTOS drivers by default, Linux through its subsystems.
- **Boot handoff (M02, current state).** eBoot writes an EBPA structure (CRC32, 31 words) and eos expects EOSB (XOR, 17 words); both say version 1. No linker script places `.shared_params`, and eos declares the reader but does not implement it. Handoff and image vectors already exist in eBoot (`stage1-payload-handoff.md`, a CI drift test from header to schema, `tests/vectors/*`). Missing: an eos payload-side conformance test against the eBoot commit that eos CI already pins (EI05, EC15). One boot-handoff authority is named by the EI05 ADR, decided jointly by eBoot, eos and eFirmware; until then the record is frozen and covered by shared good and bad vectors.
- **Image header (M03, current state).** eBoot writes header v2 and eFirmware rejects it. The signing-path half of M03 is not reproduced; any related security defect is tracked privately (EI15). One image-header authority is named by the EI05 ADR, decided jointly by eBoot, eos and eFirmware; until then the header formats are frozen and covered by shared v1 and v2 good and bad vectors (EC16).
- **Boot choice.** eBoot is a candidate only for stm32f4-class targets; choosing MCUboot or U-Boot is a per-target ADR. SWD, JTAG, ROM UART, USB DFU, external programmers, ISP and IAP, factory provisioning, FPGA configuration and OTA need part-specific authorization and tests. No automatic OTP, eFuse or irreversible debug actions. A/B trial with valid function health and compatible data migration, respecting the rollback floor. Never overwrite the only recoverable image.
- **Programming owner.** Three programming paths exist (eBoot `tools/eflash.py`, `ebuild flash`, `eosim hil flash`). EI21 names one owner; the others become thin wrappers. `ebuild flash` is an ungated irreversible entry point until EI10 and EC09 add target-ID readback, a pinned artifact digest and operator confirmation.
- **Physical protection.** Independent protection and defined initial, fault and degraded behaviour; the controller owns its output even with the gateway lost. Timing proof includes execution, blocking and interference, not averages or p99 alone. A production profile chooses one exact target, budget and evidence set.

The full 32 hardware entries and lower-level detail live in the [baseline hardware reference](baseline/hardware-engineering-reference.md). Its repository names and trees have been updated to this design (boards in ePhysicalAI-PCB-Hardware-Designs, RTL in epu, fabric in eFPGA, HAL in `eos/hal`); [crosswalk.md](crosswalk.md) lists the changes.

<!-- diagram: diagrams/09-storage-and-silicon.mmd -->

```mermaid
flowchart TB
  IP["ISA, RTL, memory, interconnect: epu cores, eFPGA fabric"] --> HSI["Reviewed hardware/software interface EC04"]
  HSI --> BSP["BSP + HAL + drivers in eos/hal and eos/drivers"]
  HSI --> FPGA["FPGA or ASIC research: V and V + signoff"]
  FPGA -.->|"exact qualified target only"| BSP
  RAW["Raw NAND: controller, ECC/OOB, bad blocks; no API today"] --> MTD["Raw flash API + appropriate volume or FS"]
  NOR["NOR or on-chip flash: erase/program, XIP limits"] --> MTD
  MAN["Managed eMMC, UFS, SSD: internal FTL"] --> BLK["Block API + flush and filesystem"]
  MTD --> STORE["Profile-specific durable storage and image slots"]
  BLK --> STORE
  BSP --> STORE
  STORE --> BOOT["eBoot or qualified upstream boot per target ADR + eFirmware, EC15 and EC16"]
```

<!-- /diagram -->

## 5. Runtime and field connections

Flow stage: **operate**.

The engineering product ends at a signed release or an approved install operation. Deployed firmware and host services cannot run an arbitrary engineering job, change their component locks, or let user plugins reach factory or release credentials. Standalone ebuild output is not necessarily an EoS release; only a profile with the required EoS acceptance and signed compatible artifacts is promoted. Native kernel and upstream RTOS or Linux portability remain separate lanes.

### 5.1 Minimal deployment

**Device D.** One documented MCU with a selected portable RTOS, or a separately evaluated native implementation. Boot, firmware, BSP, HAL, drivers, local controller, watchdog and protection, calibrated acquisition, bounded communications and persistence. Static, bounded RTOS tasks: protection, controller, capture, authorized request receiver, telemetry, maintenance, optional inference or diagnostic. Priorities come from measured requirements; there are no universal priority numbers. An MCU can have process-like protection on a suitable platform; do not assume or require Linux daemons. No mandatory broker, Python, Go, vector database, container or LLM. Native and portable qualification results do not transfer. Current state: no repository has verified hardware evidence; the only reported hardware run (the eos ESP32 scheduler) is unverified. The physical target is open decision 6.

**Gateway G.** The initial design is a supervisor, a broker and six EoS units. These are logical units, not an OS process count, and all are proposed until implemented and evidenced. Owners and zones come from baseline §6; units without an org repository are marked.

| Unit | Owner | Zone | Status | Backlog |
| --- | --- | --- | --- | --- |
| systemd (selected Linux) or RTOS supervisor | platform (upstream) | G/D | Upstream | EI19 (readiness inventory) |
| mosquitto (selected local MQTT profile) | upstream | Z2 | Upstream | EI19 |
| `eos-trustd` (identity and policy) | eSec (code today in eos services) | Z1 | No implementation | EI19 |
| `eos-auditd` | eSec | Z1 | No implementation | EI19 |
| `eos-deviced` | eos services | Z2 | No implementation | EI19 |
| `eos-eventd` | eDB adapter | Z2 | No implementation | EI19 |
| `eos-apid` | owner TBD (no org repo) | Z2 | No implementation | EI19 |
| `eos-updated` (on demand) | eFirmware and eBoot integration | Z4 | No implementation | EI19, EI10 |
| `eipc-server` (optional) | eIPC | Z2 | Unqualified demo binary | EI09 (G3) |
| `eos-aid` and isolated inference workers (optional) | eAI | Z2/Z3 | Not started | EI20 |
| `eos-contextd` (optional, library first) | eDB / eAI | Z2 | Not started | EI09 |
| `eos-workflowd` (optional) | open decision 9 (eFlow or a new owner) | Z2 | Not started | EI14 |
| `eos-mcpd` (optional) | eFlow / eSec | Z3 boundary | Not started | EI14 |
| `eos-agentd` / eVera (optional) | eVera or agent worker | Z3 | eVera exists; not admitted | EI14 |
| `eos-mediad` (optional) | owner TBD (no org repo) | Z3 parsers | Not started | none |
| `eos-fleetd` (optional, later) | owner TBD; eFleet deferred | Z6 | Not started | none |

eDB can be a host library or a service; no logical function needs its own process. Restricted enterprise connector workers are optional units too. The profile keeps the actual unit inventory as `gateway.units[]` (name, owner, zone, depends_on, readiness, restart) in the draft product schema; see [contracts/envirosense-product.example.yaml](contracts/envirosense-product.example.yaml). Bootstrap local trust independently of the broker. Distinguish process alive, service ready, stream fresh and workflow healthy. A restart never authorizes command replay. Updates may be on demand, but a maintenance and recovery path is required for any supported product; it is not optional merely to reduce the unit count. The unit inventory records actual units, not a marketing count.

**Robot R.** Selected ROS 2 middleware, media, transforms, sensor fusion and perception with an independent or qualified control resource and safe ingress. **Site, fleet or server S** (including data-centre expansion): tenant and site boundaries, inventory, desired and reported state, rollout, optional distributed inference and orchestration. No WAN path in required local feedback. eSyncBridge-Agents connectors are self-hosted or customer-run, or use a local customer-account integration where the provider supports it; provider webhooks or OAuth may require a customer-operated reachable service, so there is no universal zero-server promise. GitHub issue and PR sync uses scoped permissions and explicit review and cannot modify production hardware, signing or unapproved code.

The runtime view shows these paths. On the gateway: events and state flow through `eos-eventd`; operator actions go `eos-apid` -> workflow (eFlow, Z2) -> eSec policy -> `eos-deviced` -> device receiver. Inference, agent and MCP code run in Z3, separate from eFlow, and can only propose. The Z4 updater is a separate path. Z6 desired state enters through `eos-eventd`, never directly to policy or device. These edges follow the baseline system diagram.

<!-- diagram: diagrams/06-runtime.mmd -->

```mermaid
flowchart TB
  subgraph G["Gateway: Z1, Z2, Z3 and Z4 have distinct identities"]
    BRK["MQTT broker Z2"] --> EVT["eos-eventd: events and local state Z2"]
    INF["eAI or eLLM optional bounded inference Z3"] -->|"typed observation"| EVT
    EVT --> API["eos-apid: operator API Z2"]
    EVT --> CTX["eDB governed context Z2"]
    CTX --> AGT["eVera or MCP optional scoped agent Z3"]
    AGT -->|"proposal only"| WF["Durable workflow Z2: eFlow or new owner, open decision 9"]
    API --> WF
    WF --> POL["eos-trustd: eSec trust policy Z1"]
    POL -->|"scoped decision"| WF
    WF --> DEVD["eos-deviced: restricted typed request Z2"]
    DEVD --> EVT
    UPD["eos-updated: maintenance Z4"]
  end
  subgraph D["Device: independent local control Z0"]
    S["Sensor + HAL and driver"] --> C["Deterministic controller Z0"]
    C --> LIM["Function-specific protection"]
    LIM --> ACT["Actuator"]
    RX["Receiver-side auth, epoch, expiry, bounds"] --> C
    S --> OBS["Typed observation"]
  end
  OBS -->|"typed events"| BRK
  OBS --> INF
  DEVD -->|"validated request"| RX
  C -->|"correlated result"| DEVD
  FLEET["Z6 optional site fleet"] -->|"desired configuration"| EVT
  EVT -->|"approved summaries"| FLEET
  FLEET -->|"signed artifacts"| UPD
  UPD -->|"authorized update"| C
```

<!-- /diagram -->

### 5.2 Communication matrix and safe authority

| Path | Mechanism | Rule |
| --- | --- | --- |
| Driver -> controller | Bounded local API, ISR, queues, DMA | Calibrated valid observation, ownership, exact deadline |
| MCU tasks | Direct library or RTOS queue | Bounded capacity, overflow policy, no blocking LLM, disk or network on the required loop |
| MCU <-> host | Selected authenticated link, MQTT or CAN adapter | Receiver validates identity, command, mode, fresh epoch or lease, policy; result bound to request |
| Same host processes | Unix socket or eIPC, shared handles as appropriate | Peer and session authentication, scoped operation, bounded framing, replay and resource protection |
| Gateway events | MQTT 5 with Mosquitto in the chosen profile | Replaceable telemetry vs durable event, ACL, QoS, dedup, no retained one-time command |
| Media and robot | V4L2, GStreamer, PipeWire; ROS 2 with selected DDS or Zenoh | Timestamps, coordinate frames and uncertainty, bounded buffers; high-rate streams never over MCP |
| Agent tools | MCP or typed local API | Allowlisted schemas, provenance-filtered context, eFlow and eSec approval tied to actual arguments |
| Artifacts and admin | HTTPS or approved offline transfer; scoped admin API | Authenticated metadata, digest, download limits, separate from telemetry |
| Fleet | Authenticated desired and reported state, versioned policy | No direct register or actuation; local authority and reconciliation |
| Engineering | Native tool adapters, test interfaces, signed bundles, authorized lab | No general production tool execution; CI and signer separation |

**MQTT.** Keep `eos/v1/{site}/{device}/{class}` as the proposed topic shape (state, telemetry, events, requests, results, health, desired). IDs and bounds are checked; no secrets in topics or logs. Devices speak MQTT 3.1.1 today, so expiry and correlation are carried in the EC10 envelope, not in MQTT 5 properties. `eos/net` is the single device client; eos#268 and eos ADR-014 (lwIP) are prerequisites; broker requirements come from eNet `mqtt-broker-hardening.md`.

**Results and time.** Broker acknowledgement is not command completion. Application statuses: received, authorized, accepted, executing, completed, rejected, expired, outcome_unknown; transport or tool exit is distinct from result (EC17). On reboot re-establish the epoch, read actual state, expire previous handles and leases, and reconcile ambiguous external actions; never blindly retry. Use a monotonic clock for local deadlines and explicit uncertainty for wall-clock audit and certificate expiry, with wraparound and disconnected key-rotation tests (EC18). Offline storage and outbox are bounded, deduplicated and prioritised; no control-critical dependency on audit disk. Do not claim LLM token or cost savings unless measured against the same workload with and without the change.

### 5.3 Seven trust zones and physical safety

| Zone | Actors and authority | Current state |
| --- | --- | --- |
| Z0 | Device-local controller, ingress and independent protection; owns assigned outputs and validates received bounded operations. eFlow-generated device code is a Z0 artifact | No verified hardware run |
| Z1 | eSec trust, policy, key use and separately protected audit; no model or agent code; no unrestricted key export | **No implementation.** EI19 builds `eos-trustd` and `eos-auditd` on the eos ADR-012 provider; every "eSec approval" path is gated on it |
| Z2 | Restricted local services: adapter, event and state, operator API, deterministic workflow and model admission; no arbitrary MMIO or signing | Not implemented as units |
| Z3 | Inference workers, media parsers, agents (including eVera), MCP, third-party apps, enterprise connectors, each with isolated identity, budget and allowed data and tools | Admission criteria defined in EI14 |
| Z4 | Maintenance and updater, factory provisioning and repair roles in separate subzones; target-specific authorized install only | eFirmware update agent not started |
| Z5 | Engineering, editor, CI and lab, with release review and signing outside agent and untrusted CI identity | Signing lanes not yet in allowlisted workflows |
| Z6 | Tenant-scoped site, fleet and cloud administration and artifacts; no inherited local control access | Deferred |

**Z3 admission (EI14).** A Z3 component enters a profile only with: separate identity, a tool allowlist, no ambient credentials, token, spend, time and device budgets, and boundary tests. Agent and tool code moves out of eAI and defaults off (EI20).

**Security admission.** Components with open private security findings (tracked via private advisories, EI15) cannot enter a profile until those findings are fixed or owner-accepted; the Phase 1 audit report lists counts per repository.

Enforcement uses real MPU, MMU and IOMMU, process and device ACLs, credentials, role and policy, resource and egress controls, and independent hardware protection when required. Names and containers alone are not isolation evidence. ebuild task execution stays separate from eFlow application task execution; engineering AI may propose changes and PRs, never self-approve releases or program physical units.

Physical control path: sensor -> qualified acquisition -> deterministic controller -> validated output limits and protection -> actuator. Optional AI proposes observations or mode changes; eFlow and eSec decide whether a request is allowed; the controller independently checks mode, sensor state, local bounds, epoch and deadline. On failure, function-specific local behaviour (not universally power-off). No direct LLM, MCP or cloud path to HAL or actuator, and no bypass through workflow, MQTT, model updates or engineering debugging. Field-protocol writes that live in eAI today move behind the actuator owner (EI20). Document shared power, clock, reset, cache, bus and memory risks.

### 5.4 Model, context, media and agent lifecycle

eAI owns model and compute semantics. An accelerator delegate calls an approved OS driver and never maps arbitrary registers. Embedded weights are authenticated versioned data, not privileged code.

**Model admission (EI20, current state absent).** Unbuilt or unsupported backends currently return stub success. Target: an error for every unbuilt backend; digest plus signature verification on load; rights, resource budget, real reference vectors, isolated load and test, authorized activation and fallback. Peak loading, update and simultaneous-control interference are tested. eAI decomposition: field writes behind the actuator owner, agent -> eFlow, secure boot -> eBoot, update -> eFirmware, BCI -> eNI, LLM catalog and llama runtime -> eLLM. eAI keeps model admission and the tensor runtime.

**Memory budget.** Weight storage ≈ parameters × bits / 8. Metadata, activations, scratch, KV cache, I/O buffers and runtime memory are budgeted separately. A constrained MCU uses small static task-specific inference, not a 0.5–3B LLM by default. Optional eLLM text generation is separate from the typed tensor API. CPU, GPU, NPU, TPU, DSP and FPGA adapters are not interchangeable. Data processing unit (DPU) infrastructure and remote quantum processing unit (QPU) research are separate jobs. An external model repository may be evaluated as an artifact-registry integration, not a second required weight store and not a new repository.

**Context fabric** is a logical capability (eDB, the contract index, eSec, eFlow and eAI): calibrated timestamp, quality, units, provenance, freshness, coordinate frames, uncertainty, ownership and access policy; observed, predicted, simulated and human annotations kept separate. Retrieval inherits permissions and rejects or labels stale or conflicting inputs. No repository-local identity authority (eDB, eOffice) in EoS profiles; identity comes from eSec. Media capture releases buffer handles with format, size, DMA ownership, timestamps, backpressure and privacy. Media buffers have no EC row yet; this is a recorded contract gap.

**Agents.** The agent registry records version, owner, purpose, prompt, model, tools, permissions, memory and retention, budgets, approval and evaluation; durable task ID, checkpoints, cancellation, unknown-result reconciliation, restricted tools, and audit of request, authorization, action and observed outcome. Child tasks cannot enlarge parent authority. The agent and orchestration requirements AO01–AO08 are listed with titles in [baseline/capability-register.md](baseline/capability-register.md) and [glossary.md](glossary.md). AI coding governance and runtime agent control are distinct.

## 6. From component source to a qualified stack

Flow stage: **release**.

The composer is embeddedos-stack (default branch `master`). It keeps the `efab.embeddedos.org/v1` format identifier and `EFAB_PIN_*` names because the format is declared stable. The public roadmap (`docs/roadmap.md`) lists six recipes:

| Recipe | Version | Status (2026-12-15) |
| --- | --- | --- |
| eai-edge | v0.1.0 | Shipped. Structural smoke test only as a CTest target; no CI build; pins disagree (v0.1.0 manifest vs v3.0.0 CMake default; the quickstart fetches v3.0.0); STM32F4 declared with no CI evidence |
| embedded-core | v0.2 | Planned: eos + eBoot + ebuild (ebuild is an engineering dependency, not installed on the device) |
| smart-edge | v0.3 | Planned: embedded-core + eAI + eIPC; no mandatory neural interface |
| devkit | v0.4 | Planned |
| appsuite | v0.5 | Planned |
| full-system | v1.0 | Planned |

The roadmap's five graduation criteria are the starting promotion rule. No recipe is LTS. G0 fixes the eai-edge pin authority (open decision 2) and adds a superproject build and collected smoke test in the allowlisted `ci.yml`.

New profiles are recipes in the same composer, not forks or repositories:

- `developer-stack`: engineering environment (ebuild, EoStudio, EoSim, adapters). Whether it replaces the planned `devkit` everywhere is open decision 8.
- `native-import`: standalone ebuild without the composer.
- `physicalai-design`: draft and validation workspace.
- `virtual-device` and `physical-device`: the EnviroSense device profiles (§9).
- `device-gateway`: the initial product reference.
- `smart-monitor`: extends `device-gateway` with a real optional local model.
- Possible staged recipes: `secure-edge`, `connected-edge`, `media-edge`, `agentic-edge`, `robotics-edge`, `industrial-edge`, `health-edge`, `aerospace-edge`, `fleet-cloud`, `enterprise-ai`, `silicon-epu`.

Qualify each exact operation. A stack is not necessarily installed on one processor; declare role placement and engineering vs runtime dependency class.

**Composer pipeline (EI01).** Required at G0: green `unified-build` with a matrix taken from the inventory, the artifact quota fixed, and releases with checksums, SBOM and provenance. Today `unified-build` has 0 successes in 283 runs (ES-02), CI fails at artifact upload (ES-03) and versions disagree (ES-05). The org inventory authority is open decision 1.

### 6.1 Three release scopes

| Scope | Required checks | Must not force |
| --- | --- | --- |
| Independent tool or component | Component contract, native fixture, security and tests, exact supported hosts and operations, signed release from a green tag-triggered `release.yml` | Every EoS product, PCB, enclosure, model or gateway |
| Physical design or reference kit | Hardware eligibility, rights, approved downstream generation, physical design and assembly checks, product evidence | Agent, LLM, clinical, fleet or custom silicon |
| Integrated runtime stack | Coherent profile and locks; boot, control, storage, network and model if required; device identity; upgrade and recovery; evidence and signature; support terms if promised | Every OS in the catalog or every optional service |

**Release record.** An integrated release binds every exact input into one record; the record names are proposed as the composer `stack.lock` (extending the efab Profile format; EC08, owner embeddedos-stack) and a per-release `release.json`, not a new universal package format.

- Bound inputs: hardware revision, BOM and HSI; firmware, boot, kernel, BSP and drivers; services, APIs, protocols and schemas; model, preprocessing, backend and policy; toolchain and environment; exact source and artifact digests; receipts and reviewers; intended use and migration and recovery (EB:B13).
- No atomicity is assumed across two chips or a fleet; the record declares a mixed-version window and an explicit maintenance transition (EI10).
- SBOM, hardware BOM, model and dataset rights and supplier firmware inventory stay separate but linked (EB:B13).
- The artifact registry addresses artifacts by content digest; version aliases are for discovery only (EB:B07).
- Source commits alone are not reproducibility. Builds are reproduced independently with the exact environment, and discrepancies are tracked (EB:B07).
- Signing uses a separate authority under eSec and release policy; ebuild prepares the candidate and cannot self-approve (EB:B13).
- Large models and bitstreams are stored outside ordinary Git blobs where rights permit (EI18).

**CI rules for releases.** Signing and evidence lanes run only in the allowlisted files (`ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml`, `docs.yml`) under `reusable-workflow-guard`, PR CI runs after an approving review (`reusable-approval-gate`), push, tag, schedule and dispatch runs are not gated, and no new workflow file is added. Per repository:

- ebuild: its 15 workflow files, including `vendor-drift.yml`, fold into the allowlisted names; one tag-triggered `release.yml` with a tag-equals-version check, a dry run, publishing only from a green run, and the duplicate `ci.yml` release job removed (EBUILD-002, EBUILD-003) (EI06).
- EoSim: the same release acceptance, since releases fail on every tag since v1.3.0 (EOSIM-01) (EI06).
- All repositories: reuse `reusable-sbom` and `reusable-kev-scan` and use hashed lockfiles (EB:B13).
- embeddedos-stack: it runs a second KEV scan beside the shared `reusable-kev-scan`; one KEV owner is chosen (EB:B13).
- eBoot: pin actions by SHA with no `@master` (EBOOT-006) (EB:B13).
- eNI: release workflows call a reusable workflow that does not exist; point them at existing workflows (ENI-004) (EI18).

### 6.2 Contracts (19 cross-project interfaces)

[contracts/contract-index.csv](contracts/contract-index.csv) maps EC01–EC19 with columns id, contract, producer, consumer, authority, current_schema_ref, ref_kind (existing, draft or none), artifact, minimum_semantics, negative_test and backlog_refs. It references existing schemas; it does not assert an implemented protocol.

| ID | Contract | Current binding |
| --- | --- | --- |
| EC01 | Product intent envelope | Draft. `build.yaml` and `eos.yaml` examples exist in `core/eos`; the optional `project.yaml` envelope is a draft (baseline `profile-draft.json` and the EnviroSense example); no `project.yaml` schema exists |
| EC07 | Component release | `component-v1.md` in embeddedos-stack; add "single version source" |
| EC08 | Stack lock and coherent release | `manifests/eai-edge.yml` in embeddedos-stack |
| EC09 | Programming and installation | eBoot `configs/*.schema.yaml`; eBoot `docs/adr` ADR-020..022 |
| EC10 | Observation, request, result | eIPC `protocol/*.go` and the baseline observation and request-result drafts; interim framing authority eIPC. The contract index is published in embeddedos-org/.github docs/ecosystem/contracts/ until open decision OD-4 names a permanent home |
| EC11 | Model bundle and task | eAI `manifest.h`; eLLM adapter under EI20 |
| EC15 | Boot-handoff ABI | eBoot `stage1-payload-handoff.md` and vectors; eos side missing; authority named by the EI05 ADR |
| EC16 | Firmware image format | eBoot and eFirmware headers; authority set by the EI05 ADR |
| EC17 | Status and error | none (to draft) |
| EC18 | Time and counter | none (to draft) |
| EC19 | Media buffer | baseline media-buffer draft (EI26) |

EC02–EC06 and EC12–EC14 keep their v10.2 scope with producer, consumer and backlog links added. All six baseline drafts are mapped: profile-draft (EC01), observation-draft and request-result-draft (EC10), model-bundle-draft (EC11), release-support-draft (EC12) and media-buffer-draft (EC19, EI26).

Rules: version each schema; mark mandatory vs optional extensions; unknown authority-critical fields fail closed; keep a compatibility matrix and golden fixtures. Generate C, Rust, Go, Python or TypeScript bindings where justified; deterministic serialization; distinguish byte hashes from value hashes. A breaking change keeps approved parallel versions or migrates with rollback or forward recovery; never silently rewrite native source. No two authorities sign the same semantic fact. Keep the v10 34 runtime connection flows in the baseline; EC01–EC19 are a cross-plane interface index, not additional runtime flows.

## 7. Developer and website experience

Flow stages: **idea** and **engineering** (entry), **feedback** (publishing).

**Web Lab (proposed).** The eBuild v2 source proposed `www.embeddedos.org/cad/` for a static EoStudio Web Lab launcher. That path is already used by 30 static KiCad files for the board pages (all rights reserved) and is required by a unit test. The path is open decision 3 (proposal `/eostudio/lab/`). Web Lab does not exist and EoStudio `new` crashes. EB:B10 depends on:

- a working EoStudio project open, edit and export path with tests;
- a decision between a static bundle and the existing EoStudio web backend;
- its own Content Security Policy (CSP) allowing WebAssembly workers, correct WASM MIME type, and no analytics tag on the lab route;
- the www CI repaired first (WWW-1);
- EI03 rights labels, so remix or export is offered only for redistributable designs;
- verified hosting details: actual routing, asset base path, cache headers and hosting access. A static bundle is used only if approved, and the EoStudio desktop implementation is not rewritten merely to share source.

Shared typed project schema, read-only preview parity, user-controlled local storage and export, and conformance fixtures connect desktop, browser and CLI. No forced sign-in or telemetry for drafts. The UI distinguishes draft, validation blocked, build verified, physical verified and released. It shows the native command, the precise error and fix, the source diff, unsupported operations, evidence and compatible targets, and links native prerequisites and reproducible commands. Export and download cover only content whose rights allow distribution; users may keep private source local. No live native tool invocation by default. Local tools, agent connectors and deployment never require a central hosted service.

Three execution modes:

1. Browser-local draft: explicit file import, IndexedDB if supported, constrained preview worker, safe ZIP, no private upload by default.
2. Local ebuild bridge or IDE: user-installed bridge with loopback authentication and origin allowlist, session and CSRF protection, narrow project scope, explicit operation and target. No arbitrary command endpoint exposed to websites; no signing keys in the browser; native tools need explicit approval.
3. Optional customer-hosted or isolated runner: job ID bound to tenant, manifest, operation, target, policy and expiry; scoped result URLs, quotas and cancel. A hardened sandbox or microVM for untrusted jobs (an ordinary container is not enough); no secrets in logs or cache; no release credentials in fork PRs. Docker, OCI and Kubernetes only if justified, never required for core.

**Portals.** Two portals exist: embeddedos-org.github.io and `www.embeddedos.org`. Both generate stack and compatibility pages from embeddedos-stack manifests and the single org inventory (open decision 1): revive www `pnpm sync:stack` and add a github.io generator. Proposed generator owner: the embeddedos-stack maintainers, with portal maintainers as reviewers (confirmed with open decision 7). Duplicate stacks, kids and hardware-lab content on both portals is merged. The embeddedos-org repository content is merged or retired. Books move into eBooks or eBooks is dropped as a co-owner (EI11b).

Teaching path: eBooks teaches with versioned exercises, EoStudio opens them, ebuild reproduces them, EoSim runs real virtual tests and users contribute reviewed PRs. The public catalog separates research candidates from verified combinations and never leaks private paths, signing policy or vulnerability evidence. GitHub write and release actions require authorization, review and explicit scope.

## 8. OS, SDK and tool ecosystem strategy

Flow stage: **engineering** (target and tool selection).

The OS seed ([registry/os-registry.seed.json](registry/os-registry.seed.json)) has 185 IDs across categories (20 RTOS, 24 general Linux, 25 commercial or mixed, 17 robotics, 15 secure or research, 14 embedded Linux, and smaller groups). It is a catalog only; none is supported. Do not advertise 185 OSs. Classification needs review: QEMU is an emulator, yet legitimately appears in the discovery seed.

Priority levels are per catalog and are candidate evaluation, not integration commitments:

| Catalog | P0 | P1 | P2 | P3 |
| --- | --- | --- | --- | --- |
| OS seed (185) | 2 (Zephyr, QEMU) | 14 | 66 | 103 |
| Tool seed (126) | 19 | 42 | 59 | 6 |

QEMU is P0 in the OS seed and P1 in the tool seed. The P0 lane therefore points at OS `zephyr` plus the tools West and Sysbuild. Six records overlap between the catalogs, and Yocto appears under several names; registry records get `alias` and `see_also` fields. Keep the two catalogs separate with cross-references, not one support number. In this table "existing" means a tool that at least one org repository already invokes today; it does not mean qualified.

| Adoption lane | First experiment | Promotion rule |
| --- | --- | --- |
| P0 existing tools | Host C native parity; Zephyr West virtual target with a real QEMU boot (EI22); hardware validation, rights and schematic parity | Exact supported host, tool, target and operation; only a small P0 subset at a time |
| P1 next target | FreeRTOS, NuttX or RT-Thread selected port; Buildroot then Yocto adapter fixture; vendor SDK (for example ModusToolbox); mechanical print; EoSim HIL | Proven user need and owner; no blanket support from source compatibility |
| P2 scale and domain | ROS 2, SDV, AAOS, licensed toolchains, remote runner and cache, RTL and model compilers, more targets | Interoperability, security and independent qualification |
| P3 research and history | Discontinued, legacy, experimental and unverified commercial ecosystems | Archive and monitor; explicit exceptions only |

Build systems: preserve CMake, Ninja, Make, Meson, Cargo, Kbuild and native West. Study PlatformIO for workflow; reuse native package tools and lock refs, Nix or Guix environments and ccache or sccache; remote cache or runner only after measured need. A Buildroot adapter test does not force a production gateway switch from Yocto; the gateway is chosen at G0 by BSP, support, recovery, licence and owner (open decision 6). ROS 2, AGL, AAOS and Eclipse SDV are not all kernels. Commercial EDA and mirrored models require rights. AI runtimes, backend tools and compiler plugins need operator, target and accuracy evidence before adoption. Upstream maintenance and licence are reviewed before adoption and again on a scheduled maintainer cadence.

**Registry records (EC02, EB:B06).** The seeds have no owner, evidence, checked_at, licence or score fields. EB:B06 defines the record schema and a seed-to-registry migration. Each candidate has strategy (evaluate, adopt, reference, reject, retire), checked date, upstream source and licence, SDK, host, architecture, operation, fixture, maintainer and evidence. Never fill unknown version, licence or maintenance status by guessing.

**Candidate scoring rubric (source B).** Demand 30%, friction removed 25%, ecosystem leverage 20%, testability 15%, inverse maintenance cost 10%, each on a 0–5 scale, weighted sum. EB:B06 defines the threshold, the rater role and the registry field that stores the score and date; scores are reviewed quarterly to match EB:B18. Hard veto: unresolved security, rights, or unsupported or unstaffed maintenance. A high score proposes one test, not permission to import untrusted code.

**Counts are not support.** The same rule applies to EoSim's platform counts (161 and 147 in different places) and to eos board counts. Benchmark matched workloads, hardware, flags, input and tool versions; record native vs ebuild overhead, cold and warm, errors, resource use and support cost. No superiority claims without data.

## 9. Reference product: EnviroSense

Flow stages: all, end to end, on one product.

EnviroSense is the common integration fixture, aligned with v10's nonclinical equipment-monitoring strategy: a low-voltage bench environmental monitor (temperature or another simple documented sensor) with a device controller, local status and telemetry, optional gateway and printable enclosure. No clinical diagnosis, flight or high-energy actuation. Use an existing approved board and supported sensor first; custom board fabrication is not a prerequisite for testing import, build or runtime.

Current state and open points:

- EnviroSense is not in the hardware inventory. Create it, or base it on an existing product (for example `industrial_sensors` or `civic_sensing`), and name the board (open decision 6). eFlow's example flow already fits.
- The source proposed Infineon KIT_PSE84_AI and KIT_PSE84_EVAL. No repository has PSE84 support today; the closest are EoSim `psoc6` (a different family) and parser substrings. Adopting it means a new ModusToolbox adapter (P1, evaluate) and a board profile. Kit availability is not verified. Do not assume Zephyr support.
- A virtual Zephyr fixture is an engineering proof, not proof for a physical board. Any build running the EoS native kernel instead of Zephyr is a separate native-experimental profile and is not evidence for the portable path.
- The "EoS Edge Kit" name from the source is a hypothesis (baseline register V1028), not a product.

Increments are named **ES01–ES07** (formerly F01–F07, which collided with baseline flow IDs F01–F34 and register F01–F12). Each maps to backlog items through their `increment` field; the Backlog column below lists exactly those items. Other items an increment also needs are listed in the [EnviroSense walk-through](end-to-end-flow.md#envirosense-walk-through-es01-to-es07).

| Increment | Cross-repo integration | Exit | Backlog |
| --- | --- | --- | --- |
| ES01 host C | ebuild -> native build | Clean build, header change and no-op, missing tool, source unchanged | EB:B01, EB:B04, EB:B05 |
| ES02 virtual external MCU | ebuild -> West -> EoSim | Real pinned build and virtual boot, unexpected-timeout negative test, no code migration (sequencing SEQ-01, extended) | EB:B05, EI22 |
| ES03 draft and validated circuit | EoStudio -> hardware -> ebuild gate | Source facts, pin-net parity, V0–V4 eligibility for protected outputs, denied path leaves no output | EB:B02a, EB:B02b, EB:B08, EI03, EI07 |
| ES04 physical geometry | hardware and MCAD -> EoStudio and ebuild | Real PCB STEP, printed enclosure fit and measurement, rights | EB:B09 |
| ES05 physical device | eos portable adapter + eBoot and eFirmware + EoSim bench | Calibrated sensor, physical boot, offline local behaviour, authorized flash and recovery | EI08 (device criteria) |
| ES06 gateway + optional smart monitor | eos/net MQTT, eDB, eSec, eAI optional | Local events, authenticated access, outbox, restart and offline; real model result and evaluation only for the AI profile | EI08 (gateway criteria), EI09, EI19, EI20 (AI profile only) |
| ES07 release and recovery | ebuild + embeddedos-stack + independent signer | Provenance and exact manifest, required evidence, failed or unauthorized update rejected, authorized restoration | EB:B13, EI10 |

**The ES02 chain is broken today:** West dispatch is untested, `ebuild sim` runs a QEMU stand-in, there is no ebuild -> EoSim path, and EoSim emulators run dry-run only. EI22 adds a real `west build` CI job, an ebuild -> EoSim connector and an EoSim real QEMU or Renode boot job, and names the stand-in machine.

[contracts/envirosense-product.example.yaml](contracts/envirosense-product.example.yaml) is an intentionally unresolved draft, not deployable configuration. It uses the §6 profile IDs including `virtual-device` and `physical-device`, sets `gateway.backend` and `controller.backend` to null until G0 (West is only the ES02 virtual-fixture backend), uses one project lock whose filename is decided by EB:B03 (`ebuild.lock` today), keeps a null `verification` block and null gateway-unit placeholders, and maps to EC01. Every unresolved mandatory field blocks the relevant plan or promotion.

**Pilot outcomes (proposed, not measured):** first small build median under 5 minutes after stated prerequisites (cold install measured separately); import under 2 minutes and virtual demo under 10 minutes in defined conditions; no-op wrapper under 500 ms and within 5% of a native warm build on fixtures; all required checks pass; no unexpected source changes; at least 90% supported task completion without maintainer help; 50% of activated teams using it weekly at day 30, with small-sample uncertainty. Recruit 10–20 teams including non-EoS users; compare against native in the same environment and cache; record abandonment, time, errors and support friction; no mandatory telemetry. Track conversion from import to build, to a first repeat, to optional component integration. The standalone pilot (EI11a) needs only the EI06 release candidate; the reference-product pilot (EB:B14 and EI11b) needs a hardware partner, workload and approved scope. Do not wait for PCB, AI or web work to learn whether the core build tool solves an existing problem.

## 10. Operations, update and feedback loop

Flow stages: **deploy**, **operate** and **feedback**, closing back to **idea**.

**Deploy.** Engineering artifacts, device identity and release authority never collapse into one credential. Factory release uses a reviewed design and process, exact work order, approved artifact, calibrated fixture, authorized programming, unique identity enrollment, final test and recorded serial, lot and revision. Repair, replacement and decommissioning have separate permissions. Programming uses one owner (EI21) with target-ID readback, pinned digest and operator confirmation (EI10, EC09).

**Update.** Device-side maintenance consumes an authenticated manifest, validates compatibility, resources, rollback floor and security epoch, authorizes staging and changes only approved regions. Trial boot checks the required function, not only a running process. Confirm, or recover to an authorized compatible state; data migration may need forward recovery; revoked images are never silently reinstalled. Use redundant transactional metadata, interrupted-power tests, correct media and independent protection. Key rotation, expiry, offline recovery and rollback floors are part of release acceptance. No automatic irreversible flash, OTP or debug changes. Current state: the eFirmware update agent and transports are not started and the image header disagreement (M03) is open.

**Operate.** Local health records bounded logs, metrics, traces, crash and device events and meaningful progress, with media privacy. Offline queues spool appropriately; no mandatory cloud. eDB manages host state, migration and backup; device state uses qualified storage. Collect measurements and incident data only with consent or appropriate rights, and minimise sensitive data.

**Feedback.** Remote report -> issue triage -> revised spec or ADR -> pinned build -> relevant negative tests -> independent release -> staged rollout -> health confirmation or recovery. Keep a defect owner, affected profile and version, CVE or incident status, evidence and support ledger (EC12). eSyncBridge-Agents may route authorized incident and work items to customer tools; no arbitrary remote code or automated install. Fleet desired state is an authorized request validated by the local receiver. A telemetry or model event is not permission to submit a release. AI-assisted feedback may draft an issue or PR; humans decide and an authorized signer releases. Security reports go through private advisories (EI15), never public issues.

<!-- diagram: diagrams/07-update-feedback.mmd -->

```mermaid
flowchart TD
  INC["Operate: observed incident or new requirement"] --> ISSUE["Triage + issue + org ADR + change-impact analysis"]
  ISSUE --> PLAN["New immutable plan and lock"]
  PLAN --> TEST["Build, affected tests and evidence in allowlisted workflows"]
  TEST --> APPROVE["Approving review + release signature"]
  APPROVE --> STAGE["Authenticated distribution + local staging"]
  STAGE --> COMP{"Compatibility, authority and maintenance mode valid?"}
  COMP -->|"No"| REJECT["Reject; preserve authorized active set"]
  COMP -->|"Yes"| TRIAL["Trial boot and required function health"]
  TRIAL -->|"Pass"| COMMIT["Confirm compatible set + maintenance ledger EI12"]
  TRIAL -->|"Fail"| REC["Authorized recovery, migration or restricted mode"]
  COMMIT --> INC
  REC --> INC
```

<!-- /diagram -->

## 11. Evidence and LTS across the ecosystem

Flow stage: **verify**, and the rule for every promotion.

Evidence dimensions are scoped: cataloged or described, implementation and build, host test, simulation, hardware boot and test, integrated qualification, supported. A successful hardware test does not require simulator coverage. Required operations and the exact fixture, hardware, environment and release identity determine scope.

A receipt (EC06) distinguishes native exit status, execution completeness, expected vs unexpected timeout, pass, fail, blocked, not run, unsupported, cancelled, required vs advisory, observed measurements and raw artifact evidence. A permitted expected-timeout test asserts the specified safe result; an unexpected timeout is always non-pass. Never mark a cached result fresh or treat a successful evidence-mode run as a hardware gate PASS. A design validator cannot prove product safety, manufacturing or regulatory status.

**EoSim timeout (M04, current state).** Timeout counts as success in the EoSim engine backend for both Renode and QEMU, reached through `get_engine()` from `eosim test`. A unit test locks this behaviour in and artifact manifests record it. The `eosim run` CLI paths are already fixed for both engines. Six other `success = True` sites still need checking. EI04 fixes this before any G1 or G2 reliance on simulation evidence.

**Evidence dimensions mapped to the org maturity scale (proposed).** The org rule applies throughout: nothing is complete or releasable without documented architecture, design, dependency and implementation flow, and automated verification evidence.

| Org maturity | Evidence dimensions required (cumulative) | Never sufficient on its own |
| --- | --- | --- |
| Experimental | Cataloged or described; code or design exists | A catalog entry, README or roadmap line |
| Alpha | Builds in CI on the default branch; automated host tests required and blocking (no `continue-on-error`, no `\|\| true`); README status matches evidence | A local run, or a green job that masks failures |
| Beta | Alpha + the full `docs/architecture/` set and ADRs; working release path (green tag-triggered `release.yml` with checksums, SBOM, provenance); simulation evidence where the component has a target | A release created by hand, or simulation with timeout counted as pass |
| Release Candidate | Beta + hardware boot and test on the exact target where applicable; signed release; integrated profile tests pass | Hardware evidence from a different board or a native-kernel run for the portable path |
| Stable | Release Candidate + integrated qualification of an exact profile; recurring drills pass (clean rebuild, restore to spare, key rotation, interrupted update); named primary and backup maintainer | Qualification borrowed from another profile |
| Production Validated | Stable + supported: funded LTS ledger entry, field operation evidence, incident drill | Upstream LTS status, or an unawarded grant |

Audited maturity labels are the Phase 1 audit's own assessment; they were not re-derived from this proposed mapping, and some audited-Alpha repositories do not yet meet it.

**Per-gate maturity floor (proposed).** Every component in the gated profile must meet the floor.

| Gate | Minimum maturity of every component in the profile | Additional requirement |
| --- | --- | --- |
| G0 | None to enter | Inventory entry, named owner, EI15 status recorded, claims cleaned (EI16) |
| Early engineering release lane | Released tool: Beta | Green signed tool release (EI06); EoSim evidence only from a component at Alpha or higher with EI04 fixed |
| G1 | Alpha with a working release path | Physical board selected; handoff and image vectors pass |
| G2 | Alpha | Hardware-derived artifacts only from a gate-mode PASS product |
| G3, G4 | Beta for trust, IPC and update components (eSec, eIPC, eFirmware, eBoot); Alpha for others | EI15 cleared for every profile component |
| G5 | Beta for AI components | Real model admission (EI20) |
| G6 | Beta; reference product assessed Release Candidate | ES01–ES07 pass for the profile |
| G7 | Release Candidate | Rebuild, restore, repair and migration drills |
| G8 | Stable; Production Validated only after field evidence under support | Funded LTS approval |
| G9 | New components enter at Alpha; same floors for promotion | Separate domain governance |
| X1–X4 | Experimental allowed | No promotion into a profile without meeting the floor |

**Evidence store.** CI artifacts are the short-term evidence store; release evidence is attached to signed releases in the producing repository. Retention, quota and owner per repository are set by EI18, which also adds conditional uploads and removes committed large media (about 236 MB in eos-health, 98 MB in EoStudio, 22 MB in eDB). The long-term store and its owner are recorded in EC06.

**LTS.** The LTS ledger opens at G0 for each tool, adapter, host and stack profile (EI12), but support begins only after qualification and explicit funded approval. The five-year standard target from qualified GA and up to ten years sponsored are v10 proposals, not guarantees for every adapter or model; narrower terms may be chosen per component. Multi-decade continuity means versioned portable contracts, repair, replacement and migration. Track exact board revision, BOM and SoC; flash controller and firmware; boot, kernel, BSP, drivers, services, runtime, model, schema and policy; tools and build hosts; dependency EOL, rights, supply and owners; security-fix scope; primary and backup maintainer; cost and committed funding; supported dates and replacement path. Record dependency coverage gaps, and for each one choose a maintained alternative, fund a backport or migrate before the end date. Make no support promise merely because an upstream project says LTS. Support costs include paid and volunteer capacity, CI, lab, licensing and parts, fixes, incident response, migration and archive. Unawarded grants are not committed funding.

**Release governance and evidence classes.** Releases keep signed manifests and an independent source and fixture archive under the applicable licences. Release governance uses an owner plus an independent reviewer, linked issues and PRs, and approved security handling; AI-made changes are never self-approved. Four evidence classes stay separate: public open-project material, customer-private project material, restricted PDK or vendor design material, and sensitive security evidence.

Before G8 support approval, an independent maintainer must pass these recurring drills (EI12): independent clean rebuild, recovery from interrupted update, restore to spare, key rotation while disconnected, alternative board or migration, model replacement and export or import, maintainer handoff and incident drill.

**Public claims.** Claims are generated from evidence: target, operation, version, date, limitation and status. The historical canonical product description is not a repository count; a catalog record is not a supported target; "open-source" is per artifact licence; a board CAD release is not fabricated hardware; certification wording requires scope and an independent process. EI16 adds a claim-evidence check in the shared `docs.yml` lane, retitles releases titled "Production Ready", and fixes false compliance and safety docs (EBUILD-001, EBOOT-001, EBOOT-002, EIPC-02, EAI-01, EPHYS-001, EOSIM-04, EH-01, EH-03). Local audit claims are verified privately, unsubstantiated claims are removed and security disclosure is protected. This implements baseline ADR-112.

## 12. Revised execution plan and cross-project dependencies

Keep G0–G9 and X1–X4 from v10. Backlog items from the eBuild source are always written EB:Bnn, because bare Bxx already occurs in historical service requirements (for example register B01 is eRegistry and B03 is eDM). V0–V4 keeps its hardware validation meaning. H0–H4 (hardware stages) and HC0–HC4 (health intended use) stay distinct. Write "native toolchain" for vendor and CMake builds and "native EoS kernel" for the research lane. Track optional work in parallel but never borrow qualification across profiles.

The backlog ([backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml)) uses one item schema: id, title, status, priority, owner_role, owner_repo, backup_owner, gates, depends_on, adr_refs, contract_refs, increment, source_refs, acceptance_criteria, evidence and github_issue. Sequencing corrections:

- **EB:B02 split.** EB:B02a "HardwareGenerationGate core coverage" depends only on EB:B01. EB:B02b "Hardware-scope admission and rights" depends on EB:B02a and EI03. EB:B07 depends on EB:B02a, so the independent tool lane (EI06 -> EB:B07) no longer waits on hardware rights.
- **EI11 split.** EI11a "Standalone developer pilot" depends on EI06 and runs in the early lane. EI11b "Reference-product pilot publishing" is at G6. EB:B14 depends on EI11a. The pilot is not gated at G1, which needs a physical board.
- Move minimum EoSim evidence and timeout checks (EI04) and the virtual MCU chain (EI22) before EB:B05 virtual boot.
- EB:B13 keeps its product-bundle dependencies; EI06 is the independent tool release.
- Support planning starts at G0 (EI12); promotion is at G8.
- Native EoS kernel and portable vendor targets keep separate evidence records. The Buildroot fixture is not a product gateway mandate.

New integration items: EI15 G0 security track via private advisories; EI16 claims and evidence cleanup; EI17 architecture doc set wave 1; EI18 evidence store and CI hygiene; EI19 gateway base units; EI20 eAI model admission and decomposition plus the EC11 eLLM adapter; EI21 component boundary migrations; EI22 virtual MCU chain.

In the gate view, the required path is G3–G4 -> G6. G5 (optional, AI profile only) -> G6 is conditional. The engineering stream EB:B01/EB:B03 (baseline and version reconciliation; versioned manifest and artifact contracts) feeds EB:B04/EB:B05/EB:B07 and the early tool release; EB:B02a/EB:B08 feed EB:B09/EB:B10 and then G6.

<!-- diagram: diagrams/08-qualification-lanes.mmd -->

```mermaid
flowchart LR
  E0["G0: inventory, contracts, ownership, security track EI15, claims EI16"] --> E1["G1-G2: real device, boot, storage and control"]
  E1 --> E2["G3-G4: identity, link, lifecycle"]
  E2 --> G6["G6: reference product pilot"]
  E2 --> G5["G5: real AI, AI profile only"]
  G5 -.->|"only when the AI profile is selected"| G6
  G6 --> E4["G7-G8: reproduce, recover, funded LTS"]
  E4 --> E5["G9: profile expansion"]
  B0["EB:B01 and EB:B03: native baseline + schema"] --> B2A["EB:B02a: HardwareGenerationGate core coverage"]
  B0 --> B1["EB:B04, EB:B05, EB:B07 + EI22: import, adapter, virtual MCU, DAG"]
  B2A --> B1
  B1 --> REL["EI06: independent tools release"]
  REL --> P11["EI11a: standalone developer pilot"]
  REL --> E1
  R03["EI03: hardware rights and scope"] --> B2B["EB:B02b: hardware-scope admission and rights"]
  B2A --> B2B
  B2B --> B3["EB:B08: schematic evidence"]
  B3 --> B4["EB:B09 and EB:B10: enclosure and Web Lab, proposed"]
  B4 --> G6
  P11 --> G6
  X["X1-X4: native, epu, eFPGA research"] -.->|"only qualified outputs"| E5
```

<!-- /diagram -->

### 12.1 Gate roadmap (capacity-dependent, no calendar promises)

The "Integration items" column lists exactly the backlog items whose `gates` field names that gate (the X1–X4 row lists every item with any X gate); `scripts/check_ecosystem_package.py` checks this. "Evidence per gate" names the allowlisted `workflow:job` lane. Lanes marked "proposed" do not exist yet; "TBD" means no lane has been designed.

| Gate or track | Main owners | Integration items | Exit evidence and sequence | Evidence per gate |
| --- | --- | --- | --- | --- |
| G0 truth, contracts, scopes | maintainers, embeddedos-stack, hardware, eSec, ebuild, .github | EI01, EI02, EI03, EI04, EI06, EI12, EI15, EI16, EI17, EI18, EI19, EI28, EI29, EI33, EI35, EI36, EI38; EB:B01, EB:B02a, EB:B02b, EB:B03 | Inventory reconciled to 33 with owners; open decisions 1–12 recorded; one workload, target and limits chosen; one hardware product at gate-mode PASS; EI15 findings fixed or owner-accepted for every candidate component; at least two CODEOWNERS per first-profile repository | `.github` `scheduled.yml:inventory-drift` (proposed); `docs.yml:claim-evidence` (proposed); ePhysicalAI `ci.yml:validate-gate` (proposed) |
| Early engineering release lane | ebuild, EoSim, .github | EI04, EI06, EI11a, EI22; EB:B01, EB:B02a, EB:B04, EB:B05, EB:B06, EB:B07 | Native fixture and truthful evidence; independent signed tool release; web and hardware are not prerequisites | ebuild `release.yml:release` (exists, failing; must be green); ebuild `ci.yml` native fixtures (TBD); EoSim `scheduled.yml:real-boot` (proposed) |
| G1 board bring-up | eos, eBoot, eFirmware, EoSim, hardware | EI03, EI04, EI05, EI06, EI07, EI08, EI10, EI21, EI22, EI23, EI28, EI34; EB:B02b, EB:B05, EB:B11, EB:B12 | Selected real boot and driver; handoff and image fixtures; physical board; no native-kernel requirement for portable | eBoot `ci.yml` vector drift test (exists); eos `ci.yml:boot-params-conformance` (proposed) |
| G2 control and storage | eos, hardware, EoSim | EI07, EI08, EI23, EI25; EB:B08, EB:B09, EB:B10 (separate stream) | Calibrated input and independent local authority; NAND, NOR or block geometry and power cuts where selected | TBD |
| G3 connectivity and trust | eSec, eIPC, eNet, eos, eDB | EI08, EI09, EI19, EI20, EI21, EI30, EI37, EI39 | Authenticated peers and capabilities, replay and freshness, offline, outbox and restart, correct result semantics | TBD |
| G4 lifecycle | eFirmware, eBoot, embeddedos-stack, eSec | EI05, EI08, EI10, EI27; EB:B13 | Coherent signed updates and recovery; wrong-target and power-cut tests; separate factory, maintenance and release authority | eFirmware and eBoot `ci.yml` image vectors (proposed) |
| G5 intelligence (AI profile only) | eAI, eLLM, eDB, eos | EI09, EI20 | Real model admission, task quality, budget and interference, fallback; EB:B17 research adapters do not block a basic qualified model | eAI `ci.yml:admission-negative` (proposed) |
| G6 reference product pilot | hardware, ebuild, EoStudio, EoSim, runtime, DX | EI11b; EB:B09, EB:B10, EB:B13, EB:B14 | ES01–ES07 for the profile; a real nonclinical partner; no market-fit claim from an internal demo | embeddedos-stack `ci.yml:superproject` (proposed) and `release.yml` |
| G7 maintainability | release and support, embeddedos-stack, owner teams | EI12; EB:B18 | Rebuild, restore, repair and migrate; security drill; cost and staffing ledger | `scheduled.yml` drills (proposed) |
| G8 funded LTS release | maintainers and Foundation governance | EI12; EB:B18 | Evidence for exact scope; support dates and funding; independent approval | `release.yml` signed release (TBD) |
| G9 expansion | domain, enterprise, fleet and agent maintainers | EI14, EI21, EI24, EI26, EI31, EI32; EB:B15, EB:B16 | Qualify optional media, world models, agents, MCP, other targets and sites | TBD |
| X1–X4 parallel research | epu, eFPGA, hardware, eAI, eos, EoSim | EI13, EI40; EB:B17 | Commodity benchmark, RTL and FPGA verification, ASIC feasibility and rights, silicon evidence; no initial release dependency | eFPGA `ci.yml:rtl-sim` (proposed) |

### 12.2 First 90 days (planning windows from authorization)

This plan supersedes the 30/60/90 plan in [baseline/roadmap.md](baseline/roadmap.md). Roadmap items T01–T25 map to EB and EI items through `source_refs`; T-items with no counterpart are "retained, not re-planned" (see [crosswalk.md](crosswalk.md)).

- **Days 1–15:** record open decisions; G0 facts and scopes; version, host and security metadata; rights and gate entry-point inventory; schema refs; pinned native host tests; timeout and failure fixtures; open the support record. Owners named for composer, ebuild, hardware, EoSim, EoStudio, eos, eBoot, eFirmware, security and review. Security track starts privately (EI15).
- **Days 16–30:** native read-only import and doctor; first real virtual target (EI22); schema, adapter and receipt contracts; hardware gate denial tests (EB:B02a); choose the board, SDK and partner. Recruit pilot teams and fix the pilot protocol. Start EI11a only after the EI06 release candidate (days 31–45 or later).
- **Days 31–45:** graph, cache, failure and reproducibility; native standalone release candidate; validated schematic and rights check; boot, image and HSI fixtures; first physical board under lab approval.
- **Days 46–60:** optional Web Lab local preview and enclosure; parity and geometry checks; real physical boot, driver and storage tests if ready. No protected output from an unverified draft.
- **Days 61–75:** real HIL and approved programming and recovery; local sensor, telemetry and gateway integration as qualified. AI is not a prerequisite. No native-kernel results mislabelled.
- **Days 76–90:** applicable signed component or reference package; standalone pilot feedback; scoped product pilot only if evidence supports it. Later: EB:B15 Linux and vendor expansion, EB:B16 self-host runner and robotics, EB:B17 silicon and model adapters, EB:B18 support governance. G7 and G8 are not promised in 90 days.

These are targets, not staffing or schedule commitments. Stop expansion if the baseline cannot be reproduced, rights are unclear, required negative tests fail, a protected generator is bypassed, native source changes unexpectedly, physical control behaviour is not demonstrated or maintenance capacity is inadequate. Never hide missing evidence behind a new architecture version. One person may cover several roles, but signing and approval segregation must be real.

## 13. Adoption and closure register

Preserve the 292 source entries exactly and update the alias and owner crosswalk without rewriting historic evidence. Do not assert that backlog items add new unique requirements. EB and EI items may satisfy several v10 IDs; owners map exact IDs and acceptance tests at G0 through `source_refs`. Keep one issue per genuine defect or requirement, with linked evidence, owner and gate. The per-repository actions are in [adoption-map.md](adoption-map.md). The rows below are the architecture amendment, not claims of completed work.

| Area | Disposition | Closure test or evidence |
| --- | --- | --- |
| v10 layers, zones, runtime and safety | Retain | No new layer IDs for ebuild; no direct AI or agent physical authority; seven zones |
| Phase 1 audit 2026-12-15 | Adopt as the investigation baseline | Each confirmed M-item has a backlog item and a pinned reproduction; sensitive items only through EI15 |
| ebuild engineering planes | Adopt EP0–EP6 | Native parity, backward compatibility, no mandatory EoS or cloud |
| Product envelope | Adopt as draft (EC01) | One schema ID, one lock; no second native build authority; supported CLI tests |
| `HardwareGenerationGate` | Adopt the existing contract; add coverage (EB:B02a) | All protected entry points and cache restore deny before mutation |
| CAD, 3D and mechanical | Adopt the design path, owned by the hardware repository | Facts and rights, parity, validation, print and fit test; no fabrication claim |
| Registries | Retain exact seeds; normalize classification | Evidence per profile and operation; owners and licences checked; aliases tracked |
| epu and eFPGA | Retain independent research homes | RTL and board evidence; no automatic silicon promotion |
| Renamed repositories and inventory | Update names; one inventory authority (open decision 1) | Inventory equals `gh repo list`; drift check in `scheduled.yml` |
| Native and portable lanes | Retain two lanes | Same semantics and vectors, separate qualification results |
| Independent releases and composer | Strengthen | Component release without composer dependency; immutable lock; green integrated build |
| ebuild backlog | Preserve all 18 with namespace; add EI01–EI40 | Acyclic dependency graph; ownership and acceptance per item; no invented issue links |
| Security track (EI15) | Add at G0 | Components with open private P0/P1 findings stay out of every profile until fixed or owner-accepted |
| Claims and evidence (EI16) | Add at G0 | Claim-evidence check green in `docs.yml`; listed false docs fixed; releases retitled |
| Architecture doc set (EI17) | Add at G0, wave 1 | ebuild, ePhysicalAI-PCB-Hardware-Designs, EoSim, EoStudio, embeddedos-stack, eos, eBoot, eFirmware, eSec have the 8-file set with Mermaid and ADRs |
| Evidence store and CI hygiene (EI18) | Add at G0 | Quota and retention set; required jobs without `continue-on-error` or `\|\| true`; large media removed |
| Gateway base units (EI19) | Add at G0–G3 | Owner, zone and first design for trustd, auditd, deviced, eventd, apid, updated |
| eAI admission and decomposition (EI20) | Add at G3–G5 | No stub success; digest and signature on load; responsibilities moved to their owners |
| Boundary migrations (EI21) | Add at G1, G3 and G9 | eOffice, eApps, EoStudio, eIPC services and programming-path migrations done with tests |
| Virtual MCU chain (EI22) | Add before EB:B05 | Real `west build`, ebuild -> EoSim connector, real emulator boot in CI |
| LTS and evidence | Strengthen from G0 | Ledger, scoped support approval, recovery, rebuild and migration drills |

## 14. Proposed repository layout (not an instruction to rename folders)

```text
embeddedos-org/.github
  canonical standards, reusable workflows, org ADR register (decisions/)
  interim contract index (docs/ecosystem/contracts/, until open decision 4)
  governance inventory (candidate authority, open decision 1)
embeddedos-stack (composer; eFab redirects here)
  recipes / profile locks / schemas (candidate contract home, open decision 4)
  test suites / evidence refs / support ledger
  efab legacy PCB toolkit (advisory; relocation is open decision 5)
ebuild
  existing CLI + modules
  registry / adapters / plans / graph / execution / cache / artifacts / tests
EoStudio
  workspace / PhysicalAI-CAD editor and preview (proposed) / local bridge client
ePhysicalAI-PCB-Hardware-Designs
  design data + authoritative schemas and V0-V4 validation
  approved CAD/MCAD generators / parts / boards / HSI / fixtures
EoSim
  backend capabilities / fixtures / run receipts / fault and HIL
epu / eFPGA
  cores / fabric / RTL / verification / prototypes
eos / eBoot / eFirmware
  BSP / HAL / drivers / kernel or portable adapters / boot / update / recovery
eNet / eIPC / eSec
  network design / IPC / trust and enforcement
eAI / eLLM / eDB / eFlow / eVera / eNI / eSyncBridge-Agents
  optional intelligence, governed data, workflows, agent UI and connectors
eApps / eBrowser / eOffice / eos-health / eos-aero
  independent apps and scoped domain work
eBooks / embeddedos-org.github.io / www.embeddedos.org / embeddedos-org
  education and evidence-backed discovery (embeddedos-org pending merge or retirement)
eSkill-Pilot / issue-tracker / standup
  org tooling, out of ecosystem scope until scoped
```

Do not copy vendor code into every repository. The stack lock stores immutable source and artifact references. Generate portal views; do not curate incompatible lists by hand. `.github` holds the one canonical standards set (today the scaffold is duplicated in 22 repositories); each repository keeps only its own AGENTS, MEMORY and TASKS files. Future package, registry or fleet repositories require the new-repo criteria in §2.

## 15. Verification and definition of done

The architecture is ready for maintainer review, not deployment. Under the org engineering standard, nothing is complete or releasable without documented architecture, design, dependency and implementation flow, and automated verification evidence.

Definition of done for any component entering a profile:

- The repository has `docs/architecture/{README,SYSTEM-OVERVIEW,COMPONENT-DESIGN,DATA-FLOW,DEPENDENCY-GRAPH,EXECUTION-FLOW,ERROR-HANDLING,SECURITY-ARCHITECTURE}.md` with Mermaid diagrams, plus `decisions/` (or `docs/adr` for eos and eBoot) with the ratification records. The Phase 1 audit found 0 of 30 repositories complete.
- It meets the §11 maturity floor for the gate, with evidence from an allowlisted workflow lane.
- It has EI15 status recorded and no open private P0/P1 findings unless owner-accepted.
- Its public claims pass the EI16 claim-evidence check.

Before any promotion:

- Reproduce historical reported defects on pinned commits; confirm composer pins (open decision 2).
- Choose exact hardware, media, SDK and target budget; have code, tests and rights for native tools and hardware evidence.
- Real build and simulation statuses; physical boot, control and recovery when applicable; signed artifacts and a reviewed release.
- Verify actual configuration, not the diagram.

Negative checks that must pass: native import unchanged; failure and timeout leave no stale output; hardware gate denial before callback, cache or output; missing or changed facts block; malformed images, models, signatures and incompatible boards rejected; no partial publish; cancelled bench job reconciled; required timing survives optional overload; disconnected restart, stale or duplicate requests, storage full and power loss, compatible rollback and key rotation; no direct agent access; restore and reproduce by an independent maintainer. Record limits and failures, not only pass counts. Security and regulatory review is scoped to the actual product and jurisdiction; it is not inherited from standard citations or from open-source upstreams.

### 15.1 Decisions for maintainers

Ratify roles and ADR-201..210 in the listed repositories. Decide the sixteen open decisions in [open-decisions.md](open-decisions.md): inventory authority, eai-edge pin authority, Web Lab path, contract home, efab relocation, first physical MCU, gateway, sensor and EnviroSense board, named owners and release reviewer, `developer-stack` vs `devkit`, and the gateway workflow owner. Decide the supported host matrix and assign funding. Agree the pilot, quantitative budgets, upstream choices and support terms. Decide native kernel and epu research milestones independently. Keep standalone ebuild and the nonclinical reference product as two parallel value streams. Treat source-specified pilot targets as hypotheses. Do not create new repositories until equivalents and maintenance capacity are confirmed.

## 16. Source references and package guide

Sources:

- **Source A:** earlier EoS chat archive and v2–v10 consolidation, the v10 engineering specification, register and annexes, and the v10.1 review. The Phase 1 audit (2026-12-15) replaces the earlier "reported private findings pending" status; public results are in [audit-2026-12/README.md](../../audit-2026-12/README.md), and 3 of the 33 repositories (eSkill-Pilot, issue-tracker, standup) were outside its scope.
- **Source B:** eBuild Master Engineering Design v2, supplied in Markdown and DOCX; the Markdown copy is [sources/eBuild_v2_source.md](sources/eBuild_v2_source.md).
- **Source C:** two byte-identical OS registry seeds (one kept), one tool seed and the original EB:B01–EB:B18 backlog.
- Master Design v2.0 and Platform Architecture v0.9 are listed in [sources/source-inventory.json](sources/source-inventory.json) as not shipped in this package, with a supersession note and no hash. For shipped files the inventory records SHA-256 hashes and `published_path` values.

No builds, simulations, hardware tests, licence-by-licence reviews or repository modifications were performed to produce this edition. Repository facts come from the Phase 1 audit, `gh repo list embeddedos-org` on 2026-12-15 and direct source checks of each named repository's default branch on 2026-12-15.

Selective public references, accessed 15 December 2026 (mutable documentation, not pinned qualification evidence):

- <https://github.com/orgs/embeddedos-org/repositories>: 32 public repositories visible; the org has 33 including one private.
- <https://github.com/embeddedos-org/ebuild>: native dispatch, vendored snapshots and the `HardwareGenerationGate` foundation.
- <https://github.com/embeddedos-org/ePhysicalAI-PCB-Hardware-Designs>: design stage, validation pipeline and licence exceptions for original and mirrored boards.
- <https://github.com/embeddedos-org/ePhysicalAI-PCB-Hardware-Designs/blob/master/docs/hardware-validation-contract-v1.md>: V0–V4 semantics and receipt eligibility.
- <https://github.com/embeddedos-org/embeddedos-stack>: composer, manifests, roadmap and the legacy efab toolkit.
- <https://embeddedos-org.github.io/stacks/index.html>: hand-written stack pages that still name eFab; to be generated from the composer.

Package guide (paths relative to this file):

| Path | Content |
| --- | --- |
| [README.md](README.md) | Reading order |
| [end-to-end-flow.md](end-to-end-flow.md) | The entire flow, stage by stage |
| [adoption-map.md](adoption-map.md) | All 33 repositories: maturity, ADRs to ratify, docs to add, backlog owned, actions |
| [glossary.md](glossary.md) | H0–H4, HC0–HC4, AO01–AO08, G0–G9, X1–X4, HSI, Z0–Z6, EP0–EP6, EB:Bnn, ES01–ES07 and other terms |
| [crosswalk.md](crosswalk.md) | Old to new names, ADR-101..114 to ADR-201..210 status, T01–T25 to EB and EI items |
| [open-decisions.md](open-decisions.md) | The sixteen decisions this edition does not make |
| [backlog/](backlog/) | Ecosystem backlog (EB:B01–EB:B18, EI01–EI22) and the preserved original eBuild backlog |
| [contracts/](contracts/) | EC01–EC19 index and the non-deployable EnviroSense example |
| [diagrams/](diagrams/) | Mermaid sources; the `.mmd` files are the source of truth for every diagram placeholder here |
| [registry/](registry/) | Exact OS and tool seeds, unchanged |
| [baseline/](baseline/) | The v10 specification, register, v10.1 review, catalogs, hardware reference, flow matrix, contract drafts and roadmap, updated to current names; conflicts with this design are listed in [crosswalk.md](crosswalk.md) |
| [sources/](sources/) | eBuild v2 source and the source inventory |
| [../../decisions/README.md](../../decisions/README.md) | Org ADR register |

The v10.2 package's duplicate root files and `.DS_Store` are not carried into this edition.

**Final recommendation:** ship independent, trustworthy tools now where evidence allows; use the same tooling to qualify one useful EoS physical product; scale through compatible native adapters and profile locks, not a mandatory monolith. Every piece of silicon, firmware, software, data, model, workflow and release should have an owner, a contract, a test and an affordable maintenance path.
