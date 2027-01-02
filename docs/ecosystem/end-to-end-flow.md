# EoS v10.2.1 end-to-end flow: from idea to field feedback

- **Document:** EoS v10.2.1 — Unified Ecosystem Architecture (adoption edition), end-to-end flow chapter.
- **Date:** 2026-12-15.
- **Author:** EmbeddedOS (EoS) Research Foundation.
- **Status:** Proposal. Every target, rule and work item in this chapter is proposed. Architecture Decision Records (ADRs) ADR-201 to ADR-210 stay "Proposed" until each listed repository ratifies them (see [decisions/README.md](../../decisions/README.md)). Nothing here claims that a stage is implemented unless the "Current state" row cites evidence that it exists today.

## How to read this chapter

This chapter is the organising thread of the v10.2.1 design. It follows one change through the whole ecosystem, in twelve stages:

1. Intent and discovery.
2. Engineering plan.
3. Hardware design and validation.
4. Native build.
5. Verification.
6. Composition.
7. Release.
8. Factory and provisioning.
9. Deploy.
10. Operate.
11. Update and recovery.
12. Feedback and change.

Stages 1 to 7 are the **engineering plane** (EP0 to EP6, renamed from EB0 to EB6 so that they never collide with backlog IDs). Stages 8 to 11 are the **runtime plane** (stable layers L1 to L10). Stage 12 closes the loop. The two planes meet only through versioned, signed artifacts, typed evidence and feedback records (ADR-201, ADR-205).

Each stage has one table with the same ten rows:

| Row | Meaning |
| --- | --- |
| Purpose | Why the stage exists. |
| Actors | Roles that act in the stage. Roles, not people; named owners are [open decision 7](open-decisions.md). |
| Owning repos | Repositories (from the 33 in the organisation) that own the stage's behaviour. |
| Inputs | What the stage consumes. |
| Outputs and artifacts | What the stage produces. |
| Contracts and ADRs | Cross-project contracts EC01 to EC19 ([contract index](contracts/contract-index.csv)) and the org ADRs that govern the stage. |
| Gates and backlog | Product gates G0 to G9, research gates X1 to X4, the early engineering lane, and the backlog items in [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml). |
| Evidence and CI lane | The evidence a reviewer needs, and the allowlisted workflow file that must produce it. "TBD" means no job exists or has been named yet. |
| Current state (2026-12-15) | What exists today, what is missing, and the audited maturity of the owning repos from the Phase 1 audit. |
| Do not | Authority boundaries that the stage must never cross. |

Terms and acronyms are defined on first use and in [glossary.md](glossary.md). Repository roles and audited maturity for all 33 repositories are in [adoption-map.md](adoption-map.md). Historical names are mapped in [crosswalk.md](crosswalk.md).

### Conventions used throughout

- **Backlog IDs** are always written `EB:Bnn` (for example EB:B02a) or `EInn` (for example EI15). A bare `Bnn` never appears.
- **EnviroSense increments** are ES01 to ES07 (renamed from F01 to F07, which collided with the baseline flow IDs F01 to F34 in [baseline/flow-matrix.csv](baseline/flow-matrix.csv)).
- **Flow IDs F01 to F34** always refer to the baseline runtime flow matrix.
- **CI lanes.** Every organisation repository may use only these workflow files: `ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml`, `docs.yml`. The `.github` reusable-workflow-guard enforces the allowlist, and the reusable-approval-gate runs pull-request CI only after an approving review. Push, tag, schedule and manual dispatch runs are not gated. Signing and evidence lanes therefore live inside `ci.yml`, `scheduled.yml` or `release.yml`; this design never adds a new workflow file.
- **Maturity** uses the organisation scale: Experimental, Alpha, Beta, Release Candidate, Stable, Production Validated. Audited maturity comes from the Phase 1 audit (2026-12-15, 30 of 33 repositories, run twice with some run-to-run variance in security findings; public report in [audit-2026-12/README.md](../../audit-2026-12/README.md)). eSkill-Pilot, issue-tracker and standup were not audited and are org tooling, out of ecosystem scope until scoped.
- **Security.** Components with open private P0 or P1 security findings cannot enter any profile until the findings are fixed or accepted by the owner. These findings are tracked through private advisories under EI15. This chapter gives no further detail about them.

## The whole flow on one page

The diagram source is [diagrams/00-end-to-end-flow.mmd](diagrams/00-end-to-end-flow.mmd). The copy below must stay byte-equal to that file.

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

Reading notes:

- The G0 node is drawn once, but G0 is a programme gate, not a per-build check. A build passes "through" G0 only in the sense that its scope, owners, contracts and rights must have been settled at G0 before any result can be promoted.
- An independent tool release skips stages 3, 6 and 8 to 11. A physical design kit skips stages 6 and 8 to 11. Only an integrated runtime stack uses every stage. See [Minimum path per release scope](#minimum-path-per-release-scope).
- A failed decision never turns into a pass. A failed check either sends work back upstream or stops it, and stage 12 records why.

## Stage 1: Intent and discovery

| Row | Detail |
| --- | --- |
| Purpose | Let a user enter the ecosystem without an account, cloud service, model or custom kernel, through one of two journeys (ADR-204). **Journey A** imports an existing native project read-only. **Journey B** starts a new physical product from a reviewed, redistributable template or the user's own design. |
| Actors | Developer, researcher or product team; developer-experience maintainers; portal maintainers. |
| Owning repos | ebuild (command line interface, CLI), EoStudio (desktop workspace and editor), `www.embeddedos.org` and embeddedos-org.github.io (portals), eBooks (education, currently a scaffold). |
| Inputs | Existing native project files (CMake, Make, Meson, Cargo, Kbuild, West, vendor SDK projects), or a template or draft circuit; the OS and tool discovery seeds (`registry/os-registry.seed.json`, 185 catalog records, none supported; `registry/tool-adoption.seed.json`, 126 rows, all "evaluate"). |
| Outputs and artifacts | A detection report with explicit ambiguity, a `doctor` report of missing prerequisites, an overlay preview with no source edits, and the selected journey and release scope. For Journey B, a local draft that is clearly labelled unapproved. |
| Contracts and ADRs | EC01 product intent envelope (`build.yaml` / `eos.yaml` plus optional `project.yaml`), EC02 target capability record, EC13 web, local and worker bridge. ADR-202, ADR-204. |
| Gates and backlog | Early engineering lane: EB:B04 (read-only import and doctor), EB:B06 (discovery registry). G0: EI01 (inventory and aliases), EI02 (contract index). Web and desktop entry: EB:B10 and EI07 (G2). |
| Evidence and CI lane | ebuild `ci.yml`: detection and doctor fixtures that prove source hashes are unchanged and missing tools are diagnosed (job TBD). Registry schema validation in ebuild `ci.yml` (job TBD). Portal pages generated from embeddedos-stack data in the portal repos' `docs.yml` or `ci.yml` (job TBD). |
| Current state (2026-12-15) | ebuild already has `build`, `test`, `sim` and `doctor --json`. `detect`, `import --dry-run/--apply`, `plan --json`, artifact listing and `release --dry-run` are new; `doctor --target` is a new option. EoStudio is a Tkinter application plus a canvas-streaming web backend; about 33 of its 43 CLI commands crash (EOSTUDIO-05). The PhysicalAI-CAD workspace and the Web Lab exist in no repository. The `/cad/` path on `www.embeddedos.org` already serves static KiCad files, so the Web Lab path is [open decision 3](open-decisions.md). eBooks is an empty GitBook scaffold; the books themselves live on the two portals. Audited maturity: ebuild Beta, EoStudio Experimental, `www.embeddedos.org` Beta, embeddedos-org.github.io Beta, eBooks Experimental. |
| Do not | Do not edit native source by default. Do not execute project scripts during inspection (even native configure steps can run code). Do not require signup, upload of proprietary source, the EoS kernel or a subscription. Do not advertise catalog records as supported targets. Do not let a website hold any runtime or signing authority. |

## Stage 2: Engineering plan (EP0 to EP3)

| Row | Detail |
| --- | --- |
| Purpose | Turn intent into an immutable, reviewable plan. EP0 is the experience layer (CLI, Python SDK, EoStudio, CI). EP1 is intent and discovery. EP2 resolves schemas, target, board, SDK, tool profile and cross-component compatibility. EP3 schedules component-level tasks with an isolated native process runner, cache, logs and cancellation (ADR-201). |
| Actors | ebuild maintainers; adapter authors; composer maintainers (for stack locks). |
| Owning repos | ebuild (planning, graph, cache); embeddedos-stack (stack locks consumed by the plan). |
| Inputs | EC01 envelope; native project files; pinned host, tool and SDK identities; the selected stack lock (EC08) when EoS components are used; the pinned V0-V4 bundle reference when hardware-derived outputs are requested. |
| Outputs and artifacts | An immutable plan and project lock with full commit and artifact identities; a task graph (DAG) of component-level tasks, each declaring argv, cwd, inputs, outputs, tools, environment, resource limits, timeout and authorization class. The project lock references the stack lock digest; the stack lock never references the project lock; the release record references both. |
| Contracts and ADRs | EC01, EC02, EC05 build plan, task and result, EC08 stack lock (input only). ADR-201, ADR-202, ADR-203. |
| Gates and backlog | Early lane: EB:B01 (baseline and version reconciliation), EB:B03 (versioned manifest and artifact contracts), EB:B05 (native adapter SDK and real MCU fixture), EB:B07 (DAG, cache and reproducibility; depends on EB:B02a, not on hardware rights). G0: EI02. |
| Evidence and CI lane | ebuild `ci.yml`: cycle, duplicate-output, failure, cancellation and timeout tests; native no-op and header-change tests; envelope and lock round-trip tests (jobs TBD). Two clean comparable builds before any reproducibility claim. |
| Current state (2026-12-15) | `build.yaml`, `eos.yaml` and `ebuild.lock` exist. There is no `project.yaml` schema; the source draft `ebuild.product/v1` is superseded, and EB:B03 must not add a third configuration file or a second lock. The `ebuild.plugins` entry-point group is declared but empty, so `BackendAdapter` is a new interface. Graph and scheduler code exist in `core/graph.py` and `core/scheduler.py`; `packages/cache.py` is a marker, not a content-addressed cache. The `ebuild --profile` option named in a composer manifest header does not exist, and builds are not yet pinned by default. Python version metadata disagrees across files. Audited maturity: ebuild Beta, embeddedos-stack Alpha. |
| Do not | Do not build a second native compile graph; the DAG covers cross-component tasks only. Do not concatenate shell strings from untrusted YAML. Do not treat a mutable tag as an identity; tags are discovery aliases. Do not define two competing runtime component pins. Do not restore protected output from cache without re-authorization (stage 3). |

## Stage 3: Hardware design and validation (V0 to V4, HardwareGenerationGate)

| Row | Detail |
| --- | --- |
| Purpose | Keep hardware facts, validation and protected generation under the hardware owner's contract (ADR-205, ADR-206). The hardware contract v1 defines five validation gates: V0 schema, V1 sanity, V2 cross-artifact invariants, V3 golden cases, V4 corner and failure cases. Eligibility means execution complete, exactly one result for each of V0 to V4, all PASS, and an overall PASS. ebuild's `HardwareGenerationGate` then verifies the exact bundle and request before any protected downstream generation. |
| Actors | Hardware maintainers; ebuild maintainers (gate consumer); rights reviewer; EoStudio maintainers (draft editor only). |
| Owning repos | ePhysicalAI-PCB-Hardware-Designs (registry, ECAD and MCAD generation, V0-V4 receipts, rights); ebuild (HardwareGenerationGate); epu and eFPGA (processor and fabric research, X1 to X4); EoStudio (draft editing and preview). |
| Inputs | Draft circuit, BOM, layout and mechanical sources; component facts; rights metadata; the pinned contract and schema set. |
| Outputs and artifacts | An immutable source, receipt and evidence bundle per product, bound to repository identity, full commit, contract version, schema-set and receipt digests, product ID and scope. After the gate allows it: protected outputs such as generated board files, headers and hardware/software interface (HSI) bindings, staged and atomically promoted. |
| Contracts and ADRs | EC03 hardware validation and authorization, EC04 hardware/software interface. ADR-205, ADR-206, ADR-208. |
| Gates and backlog | EB:B02a "HardwareGenerationGate core coverage" (depends on EB:B01 only; issue embeddedos-org/ebuild#156; seed writers: `pipeline --hardware`, `analyze`, `generate-project`, `generate-boot`, `generate-board`, `build --board`, `sdk`, `package-deliverable`, plus cache-restore denial). EB:B02b "Hardware-scope admission and rights" (depends on EB:B02a and EI03). EI03 rights and generation-scope admission (G0, G1). EB:B08 AutoSchematic, EB:B09 enclosure, EI07 draft/validation/generation boundary (G1, G2). EI13 silicon research (X1 to X4). |
| Evidence and CI lane | ePhysicalAI-PCB-Hardware-Designs `ci.yml`: a required job running the validator in gate mode for the selected product, with ERC and DRC re-run from source by a pinned KiCad CLI (proposed; today the job runs in evidence mode only). ebuild `ci.yml`: denial tests asserting no callback invoked, no protected directory changed and no cache restored (job TBD). eFPGA `ci.yml`: RTL simulation (EFPGA-1, job TBD). |
| Current state (2026-12-15) | Gate code and the validation contract exist, but no product is eligible and no protected writer is gated yet; per-repository details follow the table (audited maturity: ePhysicalAI-PCB-Hardware-Designs Alpha, ebuild Beta, EoStudio Experimental, epu Experimental, eFPGA Experimental). |
| Do not | Do not redefine V0 to V4 or substitute an ebuild status name. Do not count missing, skipped, unavailable, stale, incomplete or inconclusive results as PASS. Do not treat an evidence-mode run or a gate-mode exit code as authorization; eligibility is the per-product verdict that the consumer recomputes from pinned bytes. Do not let a preview, relabelled task or cache hit bypass the gate. Do not use `efab` output as V0-V4 evidence. Do not treat validation receipts as fabrication, safety or regulatory approval. Do not create separate HAL or driver repositories; extend `eos/hal` and `eos/drivers`. |

Current state of stage 3 on 2026-12-15, per repository:

- ebuild: the V0-V4 contract and the `HardwareGenerationGate` class exist, but the gate has no consuming entry points, so the writers listed above are ungated (EB:B02a).
- ePhysicalAI-PCB-Hardware-Designs: no product is eligible; 0 of 125 products pass, and the CI validation job is green in evidence mode (EPHYS-003) (EI03).
- ePhysicalAI-PCB-Hardware-Designs: some product datasheets carry unsupported regulatory and maturity claims (EPHYS-001) (EI16).
- ePhysicalAI-PCB-Hardware-Designs: the producer's eligibility flag ignores execution completeness, so consumers must recompute it (EI03).
- ePhysicalAI-PCB-Hardware-Designs: generated product PCBs are unrouted placeholders (EI07).
- ePhysicalAI-PCB-Hardware-Designs: all original board designs are all-rights-reserved under a revocable licence that does not allow passing them on, so they cannot be offered as remixable templates (EI03).
- ePhysicalAI-PCB-Hardware-Designs: EnviroSense is not in the hardware inventory (EI08).
- embeddedos-stack: it still ships the legacy `efab` PCB toolkit, whose DRC docstring overstates coverage (ES-04); its output is advisory only (EI01).

## Stage 4: Native build (EP4)

| Row | Detail |
| --- | --- |
| Purpose | Build firmware, images, models and host tools with each ecosystem's native tools, dispatched through versioned ebuild adapters, so that native users can reproduce every step outside ebuild. |
| Actors | ebuild maintainers; component maintainers (eos, eBoot, eFirmware, eAI, eLLM and others); adapter authors. |
| Owning repos | ebuild (adapters and runner); eos (kernel research, portable adapters, BSP, HAL, drivers); eBoot (boot); eFirmware (image packaging and update integration); eAI and eLLM (model build, optional); EoStudio (calls ebuild for embedded targets). |
| Inputs | The immutable plan from stage 2; pinned toolchains and SDKs; protected outputs from stage 3 when the build is hardware-derived. |
| Outputs and artifacts | Native build outputs with digests; boot images and firmware images; optional model bundles; per-task records with exact native commands and logs; a component manifest skeleton (EC07). |
| Contracts and ADRs | EC04, EC05, EC07 component release, EC11 model bundle and task (EC08 `manifests/eai-edge.yml` binding for the eai-edge recipe), EC15 boot-handoff ABI, EC16 firmware image format. ADR-201, ADR-206. |
| Gates and backlog | Early lane: EB:B05 (real MCU fixture), EB:B07. G1: EI05 boot image and handoff contract, EB:B12 native EoS and vendor-board reference. EI21 component boundary migrations (EoStudio build dispatcher through ebuild adapters). EI22 virtual MCU chain (real `west build` job). EB:B15 Linux and vendor SDK expansion and EB:B17 silicon and model adapters come later. |
| Evidence and CI lane | ebuild `ci.yml`: native parity fixtures for CMake and Make first, then Meson, Cargo and Kbuild (jobs TBD); a real pinned `west build` job (EI22, proposed). eos, eBoot and eFirmware `ci.yml`: cross builds for the selected target (job TBD). |
| Current state (2026-12-15) | ebuild dispatches to native backends, but several build paths are parallel, untested or unpinned; per-repository details follow the table (audited maturity: ebuild Beta, eos Alpha, eBoot Alpha, eFirmware Alpha, eAI Experimental, eLLM Alpha, EoStudio Experimental). |
| Do not | Do not introduce a second native build engine. Do not route embedded targets around ebuild adapters (generic web and mobile builds are a documented exception). Do not auto-download tools or licensed SDKs without explicit consent. Do not report success when a prerequisite is missing. Do not treat a binary built from an unpinned or vendored copy as a release input. |

Current state of stage 4 on 2026-12-15, per repository:

- ebuild: West dispatch is untested end to end (EI22).
- ebuild: the authoritative Zephyr adapter is ebuild `firmware.py`; the eos C `zephyr_backend` is a separate path (EB:B05).
- ebuild: ebuild carries vendored eos and eBoot snapshots with provenance pins and a drift guard, but the pins are far behind upstream and `layers/*` has no pin or guard; eos ADR-019 (Proposed) plans the replacement (EB:B01).
- EoStudio: `BuildSystemManager` is a parallel dispatcher over about 17 build systems that runs shell strings for anything other than ebuild and falls back silently to `make` (EI21).
- eos: the HAL (`hal.h`, `hal_extended.h`) has void writes, a boolean `gpio_read` and no SPI or I2C timeout, so the proposed HAL v2 requirement is not met (EB:B12).
- eAI: unbuilt backends return stub success (EI20).

## Stage 5: Verification (EP5: native tests, EoSim, HIL, receipts)

| Row | Detail |
| --- | --- |
| Purpose | Produce typed, scoped evidence for each exact target, operation and artifact (ADR-208): native tests, simulation and emulation in EoSim, bench hardware-in-the-loop (HIL), and CAD, RTL and model checks. Evidence dimensions stay separate: tool success, simulation, hardware, product qualification and support are never merged. |
| Actors | Component maintainers; EoSim maintainers; hardware lab operator; independent test reviewer. |
| Owning repos | EoSim (simulation, HIL adapters, receipts); ebuild (test orchestration); component owners for their own suites; ePhysicalAI-PCB-Hardware-Designs (hardware checks); eBoot (boot vectors). |
| Inputs | Built artifacts from stage 4; fixtures; pinned emulator and tool versions; lab device leases. |
| Outputs and artifacts | Test receipts that record native exit status, execution completeness, expected versus unexpected timeout, PASS, FAIL, blocked, not run, unsupported or cancelled, required versus advisory, measurements, raw logs and artifact digests. |
| Contracts and ADRs | EC06 test receipt, EC15 and EC16 (golden and rejected vectors), EC17 status and error, EC03 (hardware receipts). ADR-208. |
| Gates and backlog | Early lane and G0/G1: EI04 test evidence semantics before promotion. EI22 virtual MCU chain (ebuild to EoSim connector, real QEMU or Renode boot job). G1: EB:B11 EoSim simulation and HIL evidence, EI05 vectors. EI18 evidence store and CI hygiene (G0). |
| Evidence and CI lane | EoSim `scheduled.yml`: a job that installs a real emulator and boots one real image (proposed). EoSim `ci.yml`: the inverted timeout test (job TBD). eos `ci.yml`: payload-side boot-handoff conformance test against the eBoot commit eos CI already pins (proposed). Required jobs must run without `continue-on-error` and without masking a failing command (EI18). |
| Current state (2026-12-15) | No verification lane produces typed, trustworthy evidence yet; per-repository details follow the table (audited maturity: EoSim Alpha, ebuild Beta, eBoot Alpha, ePhysicalAI-PCB-Hardware-Designs Alpha). |
| Do not | Do not promote mock, timeout, skip or cache results to PASS. Do not mark a cached result as freshly executed. Do not borrow qualification between profiles, or between the native EoS kernel lane and the portable RTOS lane. Do not treat a simulator result as hardware evidence. |

Current state of stage 5 on 2026-12-15, per repository:

- EoSim: the engine backend counts an unexpected timeout as success for both Renode and QEMU, and a unit test locks this in (M04); the `eosim run` CLI paths are already fixed (EI04).
- EoSim: no workflow installs QEMU or Renode; emulators are tested in dry-run only (EOSIM-03) (EI22).
- EoSim: test receipts are not implemented, and fault injection exists only in the BCI simulator (EB:B11).
- ebuild: `ebuild sim` uses a QEMU stand-in and is not EoSim evidence (EI22).
- eBoot and eos: eBoot already has boot-handoff documentation, a header-to-schema drift test and test vectors; eos has no payload-side conformance test (EI05).
- All audited repositories: the audit found no repository with verified hardware evidence (EI08).
- Compiled C and C++ repositories: sanitizers run in an active per-PR job in only 2 of 11 (EI18).
- ePhysicalAI-PCB-Hardware-Designs: some required static-analysis steps are non-blocking (EPHYS-004) (EI18).

## Stage 6: Composition (embeddedos-stack locks and profiles)

| Row | Detail |
| --- | --- |
| Purpose | Bind independently versioned components into coherent, tested combinations (ADR-203, ADR-209). The composer owns stack locks, recipes and profiles, integrated test execution and the maintenance and support record. Components still build and release without the composer. |
| Actors | Composer maintainers; component maintainers (linked reviews for breaking changes); release and support owners. |
| Owning repos | embeddedos-stack (composer; public; default branch `master`). |
| Inputs | Component releases with manifests, SBOMs and provenance (EC07); verification receipts (EC06); each component's audited maturity on the organisation scale. |
| Outputs and artifacts | A stack lock with pinned commits and digests, target roles, boot images, models, policies, schemas, migrations and evidence references; a profile record. Proposed names: `stack.lock` plus a per-release `release.json` (ratified under ADR-203 in embeddedos-stack). |
| Contracts and ADRs | EC07, EC08 stack lock and coherent release (bound today to `manifests/eai-edge.yml`), EC12 maintenance and support record. ADR-203, ADR-209, ADR-210 (all three ratified in embeddedos-stack). |
| Gates and backlog | G0: EI01 (inventory, pins, aliases), EI12 (maintenance ledger opened), EI18. G1 to G4: EI08 reference EnviroSense profile and coherent deployment. G7 and G8: EI12, EB:B18. |
| Evidence and CI lane | embeddedos-stack `ci.yml`: a job that configures and builds the eai-edge superproject and runs a collected smoke test (proposed). `scheduled.yml`: drift check of the composer inventory against the organisation (proposed). |
| Current state (2026-12-15) | The public roadmap lists six recipes: eai-edge (shipped), embedded-core, smart-edge, devkit, appsuite and full-system. The eai-edge pins disagree: `manifests/eai-edge.yml` pins v0.1.0 while the superproject CMake defaults to v3.0.0 ([open decision 2](open-decisions.md)). No CI builds or smoke-tests the superproject. `unified-build` has had 0 successful runs out of 283 (ES-02), and CI fails at artifact upload because the storage quota is exhausted (ES-03). Four version sources disagree (ES-05). `ecosystem.json` lists 29 repositories, and three organisation inventories compete ([open decision 1](open-decisions.md)). The repository records no ADRs. Whether the proposed `developer-stack` replaces the planned devkit profile is [open decision 8](open-decisions.md). Audited maturity: embeddedos-stack Alpha. |
| Do not | Do not fork recipes into new repositories. Do not include a component below the maturity floor set at G0, or one with open private security findings (EI15). Do not force every repository to share one version. Do not use `efab` toolkit output as evidence. Do not claim a recipe is LTS. |

## Stage 7: Release (EP6: independent review, signing, release record)

| Row | Detail |
| --- | --- |
| Purpose | Turn a candidate into a signed, reviewed release for one of three scopes (independent tool, physical design kit, integrated runtime stack). ebuild prepares the candidate; an independent reviewer and a separate signer authorize it (ADR-205). |
| Actors | Change author; independent release reviewer (not the author); release signer under the release policy; composer maintainers for integrated releases. |
| Owning repos | Each producing repository for its own component release; embeddedos-stack for integrated releases; `.github` for the shared workflow guard, approval gate and reusable supply-chain workflows; the owner of the signing policy is undecided between `.github` release rules and eSec ([open decision 11](open-decisions.md)). |
| Inputs | Candidate artifacts, receipts, stack lock, SBOM, hardware BOM where applicable, licence notices, provenance and the hardware authorization reference where applicable. |
| Outputs and artifacts | Signed artifacts; a release record that references the project lock and stack lock digests, artifact inventory, receipts, SBOMs, provenance and signature verification; release notes stating exact scope and limitations. |
| Contracts and ADRs | EC06, EC07, EC08, EC12. ADR-204, ADR-205, ADR-208, ADR-210. |
| Gates and backlog | Early lane and G0/G1: EI06 independent build-tool release lane. EB:B13 secure release and PR evidence (full product bundle). EI10 separated build, maintenance, factory and runtime authorities (G1, G4). EI16 claims and evidence cleanup (G0). EI18. |
| Evidence and CI lane | `release.yml` in each producing repository: one tag-triggered path, a tag-equals-version check, a dry run, publishing only from a green run, checksums, SBOM (through the reusable SBOM workflow) and provenance. Signing happens in `release.yml` on tag push, never in a pull-request run. |
| Current state (2026-12-15) | No signed release exists for ebuild. 26 of the last 30 ebuild `release.yml` runs failed and the package is not on PyPI (EBUILD-002); the package version and tags disagree and a duplicate release job races `release.yml` (EBUILD-003). EoSim releases have failed on every tag since v1.3.0 (EOSIM-01). Release workflows failed on recent tag runs in 11 repositories, and fifteen repositories have a release titled "Production Ready" or "Production Release". Many action references are not pinned by SHA (EBOOT-006). ebuild has 15 workflow files that must fold into the allowlisted names. 11 of the 30 audited repositories (14 of 33 including org tooling) have no CODEOWNERS file on their default branch, checked 2026-12-15, and no release reviewer is named ([open decision 7](open-decisions.md)). |
| Do not | Do not let ebuild, a coding agent, a browser or pull-request CI self-approve or sign. Do not expose signing credentials to fork pull requests. Do not add a new workflow file for signing or evidence. Do not publish from a red run. Do not title a release "Production Ready" without evidence for that maturity level. |

## Stage 8: Factory and provisioning

| Row | Detail |
| --- | --- |
| Purpose | Turn a signed release into a physical unit with a unique identity, under an authorized work order and a calibrated fixture. Programming is an explicit transaction, separate from build, and never atomic by file rename. |
| Actors | Factory or lab operator (zone Z4 factory sub-role); enrolment authority (zone Z1); hardware maintainers (fixtures); release signer (upstream only). |
| Owning repos | eFirmware and eBoot (programming and installation); ePhysicalAI-PCB-Hardware-Designs (fixtures, assembly data); eSec (identity enrolment policy, target owner); EoSim (bench HIL programming paths). One owner for programming is chosen under EI21. |
| Inputs | Signed release and release record; work order; physical board of the exact revision; fixture calibration; operator authorization. |
| Outputs and artifacts | Programmed unit; enrolled device identity; recorded serial, lot and revision; final test record; audit entries. |
| Contracts and ADRs | EC09 programming and installation (bound to eBoot `configs/*.schema.yaml`), EC15, EC16. ADR-205, ADR-207. Baseline flow F27 (factory to enrolment). |
| Gates and backlog | G1 and G4: EI10, EI05. EI21 (one owner for flashing among eBoot `eflash.py`, `ebuild flash` and `eosim hil flash`). EI19 (`trustd` and `auditd` for enrolment). |
| Evidence and CI lane | TBD. Programming happens on a bench, not in CI. Negative tests (wrong target, revoked signature, unauthorized operator, interrupted power) run in the owning repository's `ci.yml` against a simulated target where possible, and in a lab procedure whose record is attached to the release. |
| Current state (2026-12-15) | Three programming paths exist: eBoot `tools/eflash.py`, `ebuild flash` and `eosim hil flash`. `ebuild flash` is an ungated irreversible entry point. eFirmware's update agent and transports are "Not started". There is no implementation of an enrolment service: `trustd` and `auditd` are proposed units only. The first physical MCU, gateway, sensor and EnviroSense board are undecided, and no repository has Infineon KIT_PSE84 support ([open decision 6](open-decisions.md)). Audited maturity: eFirmware Alpha, eBoot Alpha, eSec Experimental, EoSim Alpha. |
| Do not | Do not perform OTP, eFuse or irreversible debug changes automatically. Do not let an autonomous agent invoke an irreversible operation. Do not program without target-identity readback, a pinned artifact digest and operator confirmation. Do not reuse build or release credentials for factory programming or enrolment. |

## Stage 9: Deploy (device D and gateway G profiles)

| Row | Detail |
| --- | --- |
| Purpose | Install a qualified profile on its roles. **Device D:** one documented MCU with a portable RTOS (or a separately evaluated native EoS kernel), boot, BSP, HAL, drivers, local controller, watchdog and protection, calibrated acquisition, bounded communications and persistence. **Gateway G:** a selected Linux with a supervisor, a local MQTT broker if the profile selects one, and the base units `trustd`, `auditd`, `deviced`, `eventd`, `apid` and `updated` (eight top-level units including supervisor and broker). Optional units (inference, context, workflow, MCP, agent, media, fleet) are added only when qualified. |
| Actors | Site installer; maintenance role (Z4); operator. |
| Owning repos | eos (device runtime, `deviced` home in `eos/services`); eBoot and eFirmware; eSec (`trustd`, `auditd`, target); eDB (`eventd` adapter); eFirmware and eBoot (`updated` integration); `apid` owner TBD; eIPC (host messaging); eNet (design; implementation in `eos/net`); embeddedos-stack (profile). |
| Inputs | Signed release, stack lock and profile; provisioned units from stage 8; site configuration. |
| Outputs and artifacts | A running, inventoried profile: unit list with owner, zone, dependencies, readiness and restart policy (`gateway.units[]` in the draft profile schema); recorded installed set. |
| Contracts and ADRs | EC08, EC09, EC10 observation, request and result (bound to eIPC `protocol/*.go` for framing), EC14 agent and context (optional profiles only). ADR-207, ADR-209. |
| Gates and backlog | G1 and G2: EI08 (device), EB:B12. G3: EI19 gateway base units (owners, zone, first design), EI09. G5 (AI profile only): EI20. G9: EI14 (optional agent, site and enterprise profiles). |
| Evidence and CI lane | TBD per unit. Each unit's owner adds readiness and negative tests to its `ci.yml`; profile-level deployment tests run in embeddedos-stack `ci.yml` or `scheduled.yml` (jobs TBD). |
| Current state (2026-12-15) | None of the gateway base units is implemented and several runtime roles still live outside their target owners; per-repository details follow the table (audited maturity: eos Alpha, eSec Experimental, eNet Experimental, eIPC Alpha, eDB Alpha, eFlow Alpha, eVera Alpha, eAI Experimental). |
| Do not | Do not require a broker, Python, Go, a vector database, a container or an LLM on the device. Do not deploy a component with open private security findings (EI15). Do not count names as units; count actual manifests. Do not transfer qualification between native and portable lanes. Do not let deployed services run engineering jobs or change their component locks. |

Current state of stage 9 on 2026-12-15, per repository:

- eos, eSec, eFirmware and eDB: none of the gateway base units is implemented; `apid`, `mediad` and `fleetd` have no owning repository (EI19).
- eSec: it holds design only; its code lives in `eos/services/crypto` and `eos/services/security` (Experimental, with RSA and ECC stubs), and the move is open in eSec issue 5 (EI19).
- eNet: it holds design only; the socket API and MQTT codec live in `eos/net` (EI09).
- eIPC: `eipc-server` has no test coverage and is an unqualified demo binary (EI09).
- eVera: active and in the design as the optional local-first agent UI at layer L8; its packaging and test coverage need work before it can enter a profile (EI14).
- eos: the only device hardware run reported is an ESP32 scheduler output, which the audit marked unverified (EI08).

## Stage 10: Operate (local control authority, trust zones, observability)

| Row | Detail |
| --- | --- |
| Purpose | Run the product with local control authority and seven trust zones (ADR-207). Physical control follows sensor, qualified acquisition, deterministic controller, validated output limits and protection, actuator. Optional AI proposes; eFlow and eSec decide the allowed request; the controller independently rechecks mode, sensor state, bounds, epoch and deadline. |
| Actors | Operator (through `apid`); local controller (Z0); trust and audit services (Z1); restricted local services (Z2); inference workers, agents, MCP adapters and connectors (Z3); maintenance (Z4); site or fleet administration (Z6). |
| Owning repos | eos (controller, HAL, drivers, `deviced`); eSec (policy, identity, audit; target); eIPC and eNet; eDB (events, state, audit log); eAI and eLLM (optional inference); eFlow (workflow); eVera (optional agent UI); eSyncBridge-Agents (optional enterprise connectors); eApps, eBrowser, eOffice (optional applications). |
| Inputs | Observations; operator goals; authorized requests; desired state from Z6 (optional). |
| Outputs and artifacts | Request-bound outcomes (received, authorized, accepted, executing, completed, rejected, expired, outcome unknown); bounded logs, metrics and crash records; audit records; health states that distinguish process alive, service ready, stream fresh and workflow healthy. |
| Contracts and ADRs | EC10, EC11, EC14, EC17 status and error, EC18 time and counter. Baseline flows F01 to F34, including the forbidden flows F28 to F34. ADR-207. |
| Gates and backlog | G2: EI08 (local bounded behaviour). G3: EI09 authenticated events, model admission and context; EI19. G5: EI20 eAI model admission and decomposition, including the EC11 eLLM adapter. G9: EI14. EI21 (eOffice identity to eSec, storage to eDB, AI to eAI). |
| Evidence and CI lane | Owning repositories' `ci.yml`: negative tests for every forbidden flow F28 to F34 and for replay, stale epoch and unknown outcome (jobs TBD). |
| Current state (2026-12-15) | Local control authority is designed but not implemented, and several services still sit with the wrong owner; per-repository details follow the table (audited maturity: eos Alpha, eSec Experimental, eDB Alpha, eFlow Alpha, eAI Experimental, eLLM Alpha, eVera Alpha, eSyncBridge-Agents Alpha, eOffice Experimental). |
| Do not | Do not give an LLM, MCP tool, agent, workflow, cloud service or MQTT topic a direct path to HAL or actuators. Do not treat a broker acknowledgement as command completion. Do not retry a side-effecting command blindly after reboot; reconcile actual state. Do not make the control loop depend on network, model, gateway or audit disk. Do not run EDA tools on deployed controllers. |

Current state of stage 10 on 2026-12-15, per repository:

- eSec: zone Z1 has no implementation (EI19).
- eDB: it provides multi-model storage and a security audit log; events, outbox, tasks and provenance are planned, and encryption at rest is not verified (EI09).
- eFlow: a v0.1.0 host-only dataflow authoring tool with one read-only MCP tool; durable tasks are planned, and the durable-task owner is [open decision 9](open-decisions.md) (EI14).
- eAI: eAI contains field-protocol, agent, secure-boot, update, BCI and LLM-catalogue code that EI20 moves to their owners (EI20).
- eLLM: its binding to the eAI contract is planned (EI20).
- eOffice: it runs its own identity and user store, storage and AI providers (EI21).
- eos: devices speak MQTT 3.1.1 today (EI09).

## Stage 11: Update and recovery

| Row | Detail |
| --- | --- |
| Purpose | Change the installed set safely. Device-side maintenance consumes an authenticated manifest, validates compatibility, resources, rollback floor and security epoch, stages to approved regions only, trial-boots against required function health, then confirms or recovers. |
| Actors | Maintenance role (Z4 `updated`); boot (eBoot or a qualified upstream boot loader per target); operator for maintenance mode; release signer upstream only. |
| Owning repos | eBoot (boot authentication, selection, recovery, handoff); eFirmware (image format integration and install); eos (payload side of the handoff); eSec (trust epoch and keys, target); embeddedos-stack (compatible sets and migrations); eDB (data migration and restore of local state, register HW19). |
| Inputs | Signed update and release record; current installed set; maintenance authorization. |
| Outputs and artifacts | Confirmed compatible set or recovered authorized set; update ledger entry; incident record on failure. |
| Contracts and ADRs | EC09, EC15 boot-handoff ABI, EC16 firmware image format, EC08, EC18. ADR-205, ADR-207, plus a per-target boot ADR (eBoot or upstream). Baseline flows F18 to F21 and F30. |
| Gates and backlog | G1 and G4: EI05 (one versioned handoff structure, one image-header authority, shared good and bad vectors), EI10. G3/G4: EI19 (`updated`). EB:B13 (signed updates). |
| Evidence and CI lane | eBoot and eFirmware `ci.yml`: shared v1 and v2 image vectors, good and bad (job TBD). eos `ci.yml`: payload-side handoff conformance (proposed). Interrupted-power, wrong-target and revoked-image tests on a bench, recorded with the release (TBD). |
| Current state (2026-12-15) | eBoot and eos define incompatible boot-handoff structures (magic, layout and checksum differ, and both are labelled v1); no linker script places the shared region and the eos reader is not implemented (M02). eBoot writes image header v2 while eFirmware parses only v1. The eFirmware README claims it owns the format; one image-header authority and one boot-handoff authority are named by the EI05 ADR (eBoot, eos and eFirmware), and until then both formats are frozen and covered by shared good and bad vectors. eBoot is a candidate only for stm32f4-class targets (13 ports with jump, 3 with `flash_write`, no hardware runs); choosing MCUboot or another upstream boot loader is a per-target ADR. No persistent filesystem or managed-media backend exists in eos (the filesystem is RAM-only). Audited maturity: eBoot Alpha, eFirmware Alpha, eos Alpha. |
| Do not | Do not overwrite the only recoverable image. Do not silently reinstall a revoked image. Do not let an ordinary workflow, agent or operator API activate a slot (F30). Do not assume atomicity across two chips or across a fleet. |

## Stage 12: Feedback and change (issue to ADR to plan)

| Row | Detail |
| --- | --- |
| Purpose | Close the loop: remote report, triage, issue, revised specification or ADR, new pinned plan, affected negative tests, independent release, staged rollout, health confirmation or recovery. Humans decide; AI may draft issues and pull requests only. |
| Actors | Operator or user reporting an incident; maintainers of the affected repositories; ADR deciders; release reviewer; pilot teams (EI11a, EB:B14). |
| Owning repos | The affected component repository (issues and fixes); `.github` (org ADR register in `decisions/`, shared templates and policy); embeddedos-stack (support ledger); eSyncBridge-Agents (optional routing to customer tools). |
| Inputs | Incident and health records collected with consent; pilot measurements; audit findings; private security reports. |
| Outputs and artifacts | Issues with owner, affected profile and version, evidence and status; ADRs or ratification records; a new plan (back to stage 2); updated support ledger; public claims generated from evidence. |
| Contracts and ADRs | EC12, EC06, EC01. All ADRs; the org register numbers new decisions uniquely and does not renumber existing ones. |
| Gates and backlog | G0: EI15 (security track via private advisories), EI16 (claims and evidence cleanup), EI17 (architecture doc set wave 1). Early lane: EI11a standalone developer pilot. G6: EI11b reference-product publishing, EB:B14. G7 and G8: EI12, EB:B18. |
| Evidence and CI lane | `docs.yml`: claim-evidence check (EI16, proposed). `.github` `scheduled.yml`: inventory drift check (proposed). `pr-policy.yml`: linked issue and reviewer rules. |
| Current state (2026-12-15) | ADR-style records exist only in eos (`docs/adr` ADR-012 to ADR-019), eBoot (`docs/adr` ADR-020 to ADR-022) and eFPGA (a local series that must be prefixed, for example EFPGA-001). No repository has the full eight-file `docs/architecture` set (0 complete, 28 partial, 2 missing). The audit counted 62 contradicted documentation claims across 26 repositories, including false compliance documents (EBUILD-001, EBOOT-001, EBOOT-002, EIPC-02, EAI-01, EPHYS-001, EOSIM-04, EH-01, EH-03). The support ledger does not exist yet. Audited maturity: `.github` Beta. |
| Do not | Do not treat a telemetry or model event as permission to release. Do not publish vulnerability details; use private advisories (EI15). Do not hide missing evidence behind a new architecture version. Do not renumber existing ADRs. |

## Cross-stage authority and credential separation

Engineering artifacts, device identity and release authority never collapse into one credential (ADR-205). Each row below is a separate authority with a separate credential. The "Negative test" column cites the baseline flow matrix where one applies.

| Authority | Holder (role and repo) | Zone | Stages | May | Must never | Negative test |
| --- | --- | --- | --- | --- | --- | --- |
| Draft editing and preview | Developer in EoStudio, Web Lab or CLI | Z5 (untrusted workspace) | 1, 3 | Edit drafts, run previews, propose changes and pull requests | Call protected generators, sign, program devices, or hold release keys | Gate denial tests (EB:B02a) |
| Pull-request CI identity | `.github` reusable workflows in each repo | Z5 | 2, 4, 5 | Build and test untrusted contributions after an approving review | Access signing keys or release tokens; publish | F31 |
| Hardware validation workspace | ePhysicalAI-PCB-Hardware-Designs | Z5 | 3 | Build and validate candidate artifacts; publish immutable V0-V4 bundles | Produce protected or released artifacts | EI07 acceptance |
| Protected generation | ebuild `HardwareGenerationGate` | Z5 | 3, 4 | Allow a protected generator after verifying the exact bundle, request, rights and scope | Act as a release signature, factory permission or device activation | EB:B02a, EB:B02b |
| Composition | embeddedos-stack maintainers | Z5 | 6 | Pin tested combinations; record profiles and support | Sign artifacts; override component owners' releases | EC08 negative tests |
| Release review | Independent reviewer, not the change author | Z5 | 7 | Approve or reject a candidate | Be the author; be an agent | F24 |
| Release signing | Release signer under the release policy (policy owner: open decision 11) | Z5 (isolated) | 7 | Sign approved candidates | Export keys; sign unapproved candidates; run inside agent or untrusted CI identity | F24, F25, F31 |
| Factory programming | Factory or lab operator | Z4 factory sub-role | 8 | Program an exact target with an exact signed artifact under a work order | Change OTP or eFuses automatically; program unsigned or wrong-target images | EI10 acceptance |
| Identity enrolment | `trustd` (eSec, target) | Z1 | 8 | Enrol a unique device identity in an approved lifecycle state | Enrol duplicates; export raw keys | F27, F29 |
| Maintenance and update | `updated` (eFirmware and eBoot integration) | Z4 | 11 | Stage and install approved images in maintenance mode | Hold a release-signing key; accept calls from ordinary workflows or agents | F18, F20, F30 |
| Local control | Device controller and protection | Z0 | 10 | Own assigned outputs; validate every received request | Accept unauthenticated, stale or out-of-bounds requests | F09, F28, F34 |
| Policy and audit | `trustd`, `auditd` (eSec, target) | Z1 | 10 | Decide scoped operations; append audit records | Run model or agent code; allow audit deletion | F06, F07, F17, F29 |
| Workflow and agents | eFlow, eVera, MCP adapters, eSyncBridge-Agents | Z2 (workflow), Z3 (agents, connectors) | 10 | Propose typed requests within budgets and allowlists | Reach HAL or actuators; enlarge delegated authority; sign or program | F13, F26, F28, F33 |
| Fleet and site administration | Optional fleet service (owner TBD) | Z6 | 10, 11 | Publish authorized desired state and signed artifacts | Command actuators directly; inherit local control access | F22, F32 |

## Minimum path per release scope

ADR-204 defines three release scopes. Each scope uses only the stages it needs, and no scope may force the work of another.

| Scope | Stages used | Stages skipped | Minimum backlog items | Release evidence | Must not force |
| --- | --- | --- | --- | --- | --- |
| Independent tool or component (for example an ebuild release) | 1 (Journey A), 2, 4, 5, 7, 12 | 3, 6, 8, 9, 10, 11 | EB:B01, EB:B03, EB:B04, EB:B05, EB:B02a, EB:B07, EI02, EI04, EI06, EI15, EI16, EI18; then EI11a pilot | Native fixtures in `ci.yml`; one tag-triggered `release.yml` with tag-equals-version, dry run, checksums, SBOM, provenance and signature | Any PCB, enclosure, model, gateway, composer lock or EoS kernel |
| Physical design or reference kit | 1 (Journey B), 2, 3, 4 (protected generation only), 5, 7, 12 | 6, 8, 9, 10, 11 | EI03, EB:B02a, EB:B02b, EB:B08, EB:B09, EI07, EB:B13; EB:B10 only for the optional Web Lab | Gate-mode V0-V4 PASS for the exact product; ERC, DRC and parity from source; physical fit check; rights record per file | Agents, LLMs, clinical claims, fleet services or custom silicon |
| Integrated runtime stack | All twelve stages | None | EI01, EI03, EI05, EI08, EI09, EI10, EI12, EI15, EI19, EI22, EB:B02a, EB:B02b, EB:B11, EB:B12, EB:B13; EI20 only for an AI profile | Coherent stack lock and release record; boot, control, storage and network receipts on the exact target; device identity; update and recovery tests; independent signature; support terms only if promised | Every catalogued OS or every optional service |

Note on dependencies: before the EB:B02 split, the independent tool lane waited on hardware-rights admission through EI06, EB:B07, EB:B02 and EI03. With EB:B07 now depending on EB:B02a (core gate coverage, which needs only EB:B01), the tool lane no longer waits on EI03.

## EnviroSense walk-through (ES01 to ES07)

EnviroSense is the first reference product (ADR-209): a low-voltage, nonclinical bench environmental monitor with a device controller, local status and telemetry, an optional gateway and a printable enclosure. It is an integration fixture, not a certified device. The exact MCU, gateway, sensor and board are [open decision 6](open-decisions.md). The draft envelope is [contracts/envirosense-product.example.yaml](contracts/envirosense-product.example.yaml); it is not deployable configuration, and every unresolved mandatory field blocks planning or promotion.

| Increment | What it proves | Stages exercised | Backlog items | Gate | Exit evidence | Blocked today by |
| --- | --- | --- | --- | --- | --- | --- |
| ES01 host C | ebuild drives a native host build without changing source | 1, 2, 4, 5 | EB:B01, EB:B04, EB:B05 | Early lane | Clean build, header-change rebuild, no-op repeat, missing-tool error, source hashes unchanged | `detect` and `import` do not exist yet; release path red (EBUILD-002) |
| ES02 virtual external MCU | A pinned Zephyr project builds and boots in a real emulator | 1, 2, 4, 5 | EB:B05, EI22 | Early lane, G1 | Real pinned `west build`, real virtual boot, unexpected-timeout negative test, no code migration | West dispatch untested; no ebuild-to-EoSim connector; emulators dry-run only (EOSIM-03); timeout counted as success (M04) |
| ES03 draft and validated circuit | A draft circuit reaches V0-V4 eligibility, and a denied request leaves no output | 1, 3 | EB:B02a, EB:B02b, EB:B08, EI03, EI07 | G1, G2 | Source facts, pin and net parity, gate-mode PASS, denial test with no mutation | EnviroSense not in the hardware inventory; 0 of 125 products eligible (EPHYS-003); gate has no consumers |
| ES04 physical geometry | Enclosure fits a real PCB | 3, 5 | EB:B09 | G2 | Real PCB STEP, printed enclosure fit and measurement, rights | Depends on ES03; generated PCBs are unrouted placeholders |
| ES05 physical device | The selected board boots, reads a calibrated sensor and behaves correctly offline | 4, 5, 8, 9, 10 | EI08 | G1, G2 | Physical boot, calibrated sensor, offline local behaviour, authorized flash and recovery | Board undecided; boot handoff and image header mismatches (M02, image v2 versus v1); three programming paths |
| ES06 gateway and optional smart monitor | Local events, authenticated access, outbox and restart; real model result only for the AI profile | 9, 10 | EI08, EI09, EI19, EI20 (AI profile only) | G3; G5 for AI | Local events, authenticated access, outbox and restart, offline; real inference with resource evaluation if AI is enabled | Gateway units unimplemented; Z1 has no implementation; eAI stub success for unbuilt backends |
| ES07 release and recovery | A signed, coherent release can be installed, rejected when unauthorized and restored | 6, 7, 11, 12 | EB:B13, EI10 | G4, G6 | Provenance and exact manifest, required evidence, failed and unauthorized update rejected, authorized restoration | Composer pipeline never green (ES-02, ES-03); no signed release path |

The "Backlog items" column lists exactly the items whose `increment` field names the increment (the same mapping as the backlog `increments` table and [architecture.md §9](architecture.md#9-reference-product-envirosense)). Other items the increments also need are not mapped to them: ES02 also needs EI04; ES05 also needs EI05, EI10, EB:B11, EB:B12 and EI21; the ES07 product pilot also needs EI12, EI11b and EB:B14.

The product can be demonstrated in this order: source import, virtual device, design preview, physical monitor, connected gateway, optional intelligence, recovery. Every demonstration must show the current evidence dimension and its exact limitations. The standalone developer pilot (EI11a) can start after the EI06 release candidate and does not wait for ES03 to ES07.

## Where the flow breaks today

Each blocker below is a concrete gap found by a direct source check of the named repository's default branch on 2026-12-15 or by the public Phase 1 audit (cited by ID), mapped to the backlog item that fixes it. None of these items is started by this document.

1. **Stage 1, 6, 12: no single organisation inventory.** Three inventories compete (a hand-written README, `.github` `governance/repositories.json` with 26 entries and a stale name, and embeddedos-stack `ecosystem.json` with 29), against 33 actual repositories (GH-02). Fix: EI01, after [open decision 1](open-decisions.md).
2. **Stage 2 to 7: the independent tool lane waited on hardware rights.** EI06 depended on EB:B07, which depended on EB:B02 and therefore on EI03. Fix: split EB:B02 into EB:B02a and EB:B02b; EB:B07 depends on EB:B02a.
3. **Stage 3: `HardwareGenerationGate` protects nothing yet.** Eight writers and cache restore are ungated. Fix: EB:B02a (embeddedos-org/ebuild#156).
4. **Stage 3: no product is eligible.** 0 of 125 products pass and CI runs in evidence mode only (EPHYS-003); some datasheets carry unsupported claims (EPHYS-001). Fix: EI03 drives one selected product to a gate-mode PASS and makes that job required; EI16 removes the claims.
5. **Stage 1 and 3: board designs cannot be remixed.** All original boards are all-rights-reserved. Fix: EI03 (rights labels per design), EB:B10 offers remix or export only for designs EI03 marks redistributable.
6. **Stage 1: the design entry points do not exist.** PhysicalAI-CAD and the Web Lab exist in no repository, most EoStudio CLI commands crash (EOSTUDIO-05), and `/cad/` is taken. Fix: EB:B10 and EI07, after [open decision 3](open-decisions.md).
7. **Stage 4: parallel build and programming paths.** EoStudio runs its own build dispatcher, and three tools program devices. Fix: EI21.
8. **Stage 4 and 5: the virtual MCU chain is broken end to end.** No real `west build` job, `ebuild sim` is a QEMU stand-in, no ebuild-to-EoSim path, and EoSim emulators run dry-run only (EOSIM-03). Fix: EI22.
9. **Stage 5: a timeout can count as success.** EoSim's engine backend reports an unexpected timeout as success, and a test locks it in (M04). Fix: EI04.
10. **Stage 5: required checks can be green while failing.** Some required steps use `continue-on-error` or mask a failing command (EPHYS-004), CI artifact storage is exhausted (ES-03), and large media files are committed in several repositories. Fix: EI18.
11. **Stage 6: the composer pipeline has never succeeded.** `unified-build` has 0 successes in 283 runs (ES-02), no CI builds the eai-edge superproject, and the pins disagree (v0.1.0 versus v3.0.0). Fix: EI01 and EI18, after [open decision 2](open-decisions.md).
12. **Stage 7: no signed release path.** ebuild's release runs mostly fail and the package is not on PyPI (EBUILD-002, EBUILD-003); EoSim releases fail on every tag (EOSIM-01); action references are not SHA-pinned (EBOOT-006); ebuild's workflow files are outside the allowlist. Fix: EI06 for tools, EB:B13 for product bundles.
13. **Stage 7 and 12: release claims outrun evidence.** Fifteen repositories have a "Production Ready" or "Production Release" title, and several compliance documents are false (EBUILD-001, EBOOT-001, EBOOT-002, EIPC-02, EAI-01, EPHYS-001, EOSIM-04, EH-01, EH-03). Fix: EI16.
14. **Stage 7: no named owners or independent reviewer.** 11 of the 30 audited repositories (14 of 33 including org tooling) have no CODEOWNERS file on their default branch, checked 2026-12-15; they include the composer and eSec. Fix: [open decision 7](open-decisions.md), recorded at G0 under EI01.
15. **Stage 8 and 11: the boot handoff and image header disagree.** eBoot and eos use incompatible handoff structures and the eos reader is missing (M02); eBoot writes image header v2 and eFirmware parses only v1. Fix: EI05 (one handoff structure, one image-header authority, shared vectors, eos payload-side conformance test).
16. **Stage 8 and 11: no update agent or enrolment service.** eFirmware's update agent and transports are not started, and `trustd`, `auditd` and `updated` are proposed units only. Fix: EI19, with EI05 and EI10.
17. **Stage 9 and 10: the gateway has no implemented units and no trust zone Z1.** `apid`, `mediad` and `fleetd` have no owner; eSec holds design only. Fix: EI19.
18. **Stage 10: intelligence boundaries are not enforced.** eAI returns stub success for unbuilt backends and has no model admission; eAI contains field-protocol, agent, secure-boot, update, BCI and LLM-catalogue code that EI20 moves to their owners. Fix: EI20, including the EC11 eLLM adapter.
19. **Stage 10: application components duplicate core services.** eOffice runs its own identity, storage and AI providers; eApps vendors plain copies of other repositories with no digest, signature or compatibility fields. Fix: EI21.
20. **Stage 10: no owner for durable gateway workflows.** eFlow today is host-only dataflow authoring. Fix: EI14 and EI19, after [open decision 9](open-decisions.md).
21. **Stage 9 and 10: open private security findings.** Some components have open private P0 or P1 security findings. Fix: EI15 (private advisories); affected components stay out of every profile until fixed or owner-accepted.
22. **All stages: no architecture documentation set.** No repository has the eight-file `docs/architecture` set required by the organisation engineering standard on its default branch; draft sets for 30 repositories were opened as pull requests on 2026-12-15. Fix: EI17 (wave 1: ebuild, ePhysicalAI-PCB-Hardware-Designs, EoSim, EoStudio, embeddedos-stack, eos, eBoot, eFirmware, eSec).
23. **Stage 8 and 9: no physical target.** The first physical MCU, gateway, sensor and EnviroSense board are undecided, and no repository supports Infineon KIT_PSE84. Fix: EI08, after [open decision 6](open-decisions.md).
24. **Stage 2 and 6: contract homes are unsettled.** No shared specifications repository exists, and EC01 has no `project.yaml` schema. Fix: EI02 and EB:B03, after [open decision 4](open-decisions.md); no new repository until the new-repository criteria are met.

25. **Stage 7: component release lanes do not conform.** Many producing repositories have two release-creating paths, no tag-equals-version check, failing release runs on recent tags, no checksums, SBOM or provenance, and no single version source (repository architecture documents, 2026-12-15). Fix: EI27; the signing-policy owner is [open decision 11](open-decisions.md).
26. **Stage 5: stubs and skipped suites count as success outside EoSim.** Scaffold paths, platform adapters, canned AI endpoints, placeholder suites and all-skipped smoke runs return success in several component repositories, and echo-only deploy jobs pass. EI04 covers EoSim and ebuild only. Fix: EI28.
27. **Stage 2, 6 and 10: interfaces with no contract row.** Application catalog and packages, application-to-AI requests, application identity and storage, portal use of hardware facts, the eFlow flow document, EoSim tool surfaces, eNI interfaces, domain-package outputs and the eBooks exercise format have no row in the contract index. Fix: EI29.
28. **Stage 9 and 10: components with no trust zone.** The boot path, website and portals, eNI, eosllm-server, cross-host eIPC, eOffice, the eBrowser runtime host, the eSyncBridge-Agents nodes surface, the eDB service and L10 domain packages have no zone in ADR-207 or architecture.md section 5.3. Fix: EI30.
29. **All stages: domain packages are outside the flow.** eos-health and eos-aero appear in no flow stage, contract or release scope, and their firmware does not use eos components. Fix: EI31.
30. **Stage 7, 9 and 11: application packages have no lifecycle.** No stage describes releasing, installing or updating an application package, and no owner enforces application permissions. Fix: EI32.
31. **Stage 2 and 12: components with no owner.** The eos host build tool, several eAI framework parts, three shared `.github` services and several repository tracks have no target owner in the design. Fix: EI33, with [open decision 7](open-decisions.md).
32. **Stage 3 and 4: board descriptor authority is reversed.** eos, EoSim and eBoot descriptors carry no board ID, and the hardware repository names eos descriptors as its source of truth, against ADR-206. Fix: EI34.
33. **Stage 7: licence and version metadata disagree.** Licence statements and version strings disagree within at least fourteen repositories. Fix: EI35, with EI16.
34. **Stage 1: two portals or one.** The design keeps two generated portals, while a proposal in embeddedos-org.github.io would merge it into the website. Decide: [open decision 12](open-decisions.md).
35. **All stages: capability register entries are allocated to nothing.** Most of the 292 register entries that name a repository have no backlog item, no deferral and no acceptance lane, and several owner columns disagree with the component catalog and diagrams (repository architecture documents, second pass, 2026-12-16). Fix: EI36.
36. **Stages 5, 9 and 10: flows the matrix does not cover.** Bench programming and debug, engineering-tool model calls, pull-request CI, agent use of engineering MCP tools, application network egress, companion-device requests for physical output and silicon or fabric paths have no flow-matrix row, and "local IPC" names no binding. Fix: EI37.
37. **Stage 1 and 2: repositories and subsystems with no catalog home.** Portals, documentation and education, optional applications, local LLM serving, the neural interface, hosted surfaces and several engineering subsystems have no component-catalog row and appear in no ecosystem diagram. Fix: EI38, with [open decision 13](open-decisions.md) for the agent runtime.
38. **Stage 10: forbidden flows have no test lane.** No CI lane runs negative tests for flows F28 to F34, and the AI worker flows F04, F14 and F15 have no acceptance tests. Fix: EI39.
39. **Stages 3 and 4: silicon and fabric work has no lane.** The build DAG has no RTL simulation, fabric-generation or bitstream lane, and the fabric bitstream has no contract row. Fix: EI40, with [open decision 15](open-decisions.md).
40. **Design contradictions found by tracing repositories to the design.** Who owns interconnect and register descriptions (catalog versus diagram 09) and who orchestrates tests (register versus stage 5) is stated differently in different files; whether domain packages and optional applications may keep their own identity and security modules is not stated. Decide: [open decisions 14 to 16](open-decisions.md).

## Related documents

- [architecture.md](architecture.md): planes, layers, zones and ownership.
- [adoption-map.md](adoption-map.md): role, audited maturity and adoption actions for all 33 repositories.
- [open-decisions.md](open-decisions.md): the sixteen decisions this design records but does not make.
- [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml): every backlog item cited above, with gates, owners, dependencies and acceptance criteria.
- [contracts/contract-index.csv](contracts/contract-index.csv): EC01 to EC19 with producer, consumer, authority and current schema reference.
- [baseline/flow-matrix.csv](baseline/flow-matrix.csv): baseline runtime flows F01 to F34.
- [glossary.md](glossary.md) and [crosswalk.md](crosswalk.md).
- [decisions/README.md](../../decisions/README.md): the org ADR register.
