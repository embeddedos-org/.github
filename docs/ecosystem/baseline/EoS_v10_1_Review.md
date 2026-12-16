# EoS v10.1 proposed merge review — Unified Design Document

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).
>
> Names kept because no current repository carries them: eFleet is deferred, and eos-specs does not exist (the contract/schema home is open decision 4 in [open-decisions.md](../open-decisions.md)). Register entry counts, IDs and evidence text are unchanged; every edit is listed in [ANNEX-CHANGES.md](ANNEX-CHANGES.md).
**Date:** 2026-12-11  
**Scope:** review of `EoS_Unified_Design_Document.md` against `EoS_v10_Engineering_Specification.md`, v10 capability register and draft contract package. This is a design review, not a code audit or repository modification.

## Executive decision

Keep v10 as the proposed normative architecture. Preserve the entire new source as reference, merge only useful deltas after reconciliation. The source has 66,077 words and 28 numbered sections (0–27), plus two appendices. V10 has 10,836 words in its main specification plus separate engineering annexes. Section-level review disposition: 8 targeted merge sections, 12 reference sections, 8 requiring reconciliation. These are reviewer-selected categories, not a measured percentage of correct content or implementation progress. All valid requirements remain traceable; no section must be copied verbatim.

Highest value: the source's reported local repository inspection, especially the existence of a private `embeddedos-stack` composer, renames, pin disagreement, boot handoff and image-format mismatch, simulation timeout false success and copied source inventory. These reports are not independently verified by this review. Use them to generate reproducible audit tasks.

> Annex update 2026-12-15: `embeddedos-stack` is now a public repository (default branch master; formerly eFab). The Phase 1 audit of 2026-12-15 (30 of 33 repositories) re-examined several of the reported items below; [architecture.md](../architecture.md) records their current status.

## Preserve the v10 authority

- L1–L10 stable product responsibilities, detailed hardware sublayers and cross-cutting safety/security/lifecycle.
- C Control, I Intelligence, O Coordination/data, A Assurance/lifecycle; platform substrate shared by all. Engineering and manufacturing are distinct from deployment.
- Z0 controller, Z1 trust, Z2 local services, Z3 restricted workers, Z4 maintenance, Z5 engineering and segregated release signing, Z6 site/fleet/cloud. Separate trust and audit authorities even when grouped logically.
- Device + Gateway nonclinical equipment-monitoring reference configuration; portable product lane, native and EPU research lanes.
- Eight proposed baseline gateway units (systemd, Mosquitto, trustd, auditd, deviced, eventd, apid, updated). Updater staged/activated only under maintenance authorization; optional eIPC broker, aid/workers, workflowd, contextd, mcpd, agentd, mediad and fleetd as needed. This is not an inventory of running binaries.
- Keep published recipes eai-edge (eNI/eIPC/eAI), embedded-core (eos/eBoot/ebuild) and smart-edge (embedded-core/eAI/eIPC) as existing catalog entries, not qualified releases. Proposed Device+Gateway profile extends catalog rather than replacing it.
- 292 source/requirement entries: 137 + 63 service entries, 12 cross-project, 32 hardware, 8 agentic, 40 v10 refinements. Preserve stable IDs and 34 connection contracts, 29 v10 work packages until a crosswalk is approved. New requirements may add IDs; do not replace current counts with 200.
- G0–G9 plus X1–X4; HC0–HC4 domain gates distinct from H0–H4 hardware gates. Standard LTS 5 years from qualified GA, sponsored up to 10; continuity via migration. No date or support obligation without resources and exact configuration.

## Section-by-section adoption

| Source section | Topic | Primary disposition | Action |
| ---: | --- | --- | --- |
| §0 | Document control | Reconcile | Do not supersede v10 or make 'keep every idea' a product rule. Preserve all sources; declare v10 normative proposed baseline; add explicit decision and requirement precedence. |
| §1 | Vision / positioning | Reference | Keep the vision and Option C rationale as product/strategy annex; scores are judgments, not benchmark evidence. |
| §2 | Invariants | Reconcile | Replace unconditional 'keep working' and 'everything signed/logged' with function-specific safe behavior, independent protection, bounded audit and scoped evidence; multidimensional maturity. |
| §3 | Architecture | Reconcile | Keep v10 L1-L10, C/I/O/A runtime domains, substrate separate, Z0-Z6, orthogonal profiles and engineering/manufacturing planes. Retain source's alternate view as explanatory mapping. |
| §4 | Compute / EPU | Reconcile | Keep processor matrix as research reference; remove zero latency, memory-wall elimination, guaranteed deterministic CiM and unmeasured power claims; time budgets depend on target. |
| §5 | Silicon, board, storage | Reference | Retain v9 HW01-HW32 and detailed HSI, raw/managed flash, pSLC and factory flows in hardware annex. Do not duplicate existing v10 hardware requirements. |
| §6 | Boot, BSP, HAL, drivers | Merge | Add explicit boot-handoff contract and firmware header compatibility tests; validate raw storage constraints and error-aware API migration. Use actual target-specific upstream boot mechanisms. |
| §7 | Kernel, runtime, MCU and IPC | Reconcile | Keep v10 controller state table, resource budgets, independent control, selected RTOS tasks (not universal MCU limitation). Remove unsupported formal verification and userspace-driver isolation claims. Resolve count. |
| §8 | Services and deployable units | Reconcile | Keep eight top-level proposed baseline units, optional AI/workflow/MCP/agents/media and optional eIPC broker; updater present but privileged activation maintenance-only. Count deployed processes from manifests. |
| §9 | Contracts and protocols | Merge | Add proposed boot handoff and shared error taxonomy after review, explicit feature negotiation, wire-vs-ABI rules, long-uptime clock rollover test; merge with existing v10 schemas/34 flows, not replacements. |
| §10 | End-to-end flows | Reference | Keep detailed pump, offline, reconnect, healthcare and community examples as sequence/test references. Reconcile authority and stale data with v10. |
| §11 | Weights / AI lifecycle | Reference | Retain formulas, placement, versioning, model admission, low-token experiments as AI appendix; separate raw weights vs peak RAM, KV and provider budgets. Preserve v10 draft bundle schema. |
| §12 | Agents / MCP / world models | Reference | Retain AO01-AO08, scoped memory, router, registry and security missions. Keep v10 authority, agent optionality and context/observed/inferred/predicted/simulated separation. |
| §13 | Security and supply chain | Merge | Incorporate concrete identity/provisioning and long-disconnected rotation checks, provenance and role separation into security annex/tests; protect signer separately from engineering. No automatic certification or unbounded audit. |
| §14 | Data, time, observability | Reference | Retain durable state, time/epoch and observability definitions as component details. Map tests to existing v10 IDs. |
| §15 | Media | Reference | Keep media backend and buffer/codec contracts in dedicated annex; optional only per profile. |
| §16 | Multi-SoC | Reference | Keep vendor/BSP/firmware/toolchain qualification and supply substitutions as hardware/AI annex. |
| §17 | Upstream choices | Reference | Keep technology admission radar, alternatives and dated lifecycle sources. Recheck supported branch, licenses, and support dates at selection; no claims inherited from upstream. |
| §18 | Competition | Reference | Retain category/benchmark taxonomy as strategy annex, not normative dependencies or measured market superiority. Benchmark matched hardware and workloads. |
| §19 | Product and experience | Reference | Retain Edge Kit and concepts as hypotheses. Start one nonclinical equipment monitor; no clinical or flight launch assumptions. |
| §20 | Programs, healthcare, funding | Reference | Keep opportunity register and domain research in separate program annex; confirm current grant eligibility/rights/approvals when pursuing them. Keep HC0-HC4 distinct from hardware H0-H4. |
| §21 | Capability adoption register | Reconcile | Original 200 + 12 preserved as historical crosswalk. Keep v10 machine-readable 292-entry register (200+12+32+8+40). Never reuse ambiguous G0-G7 gate fields as v10 gates. |
| §22 | Repository architecture | Merge | Reconcile reported private composer, names, work packages and ownership. Verify actual repository IDs, access, pin contradictions and duplicate source provenance. Do not freeze required eDB/eNet/portable adapter work or published eai-edge maintenance. |
| §23 | LTS, economics, governance | Merge | Add detail to v10 support ledger: forecast/committed usable funding, critical dependency gaps, support drills and signoff; maintain 5y/10y targets only from qualified GA. Keep data rights and key continuity. |
| §24 | Contradictions and ADRs | Merge | Keep 43-row historical register as reconciliation annex; resolve against current v10 ADR-101..114; don't assume source resolution wins. Correct stale counts and gate crosswalk. |
| §25 | Roadmap | Reconcile | Keep v10 G0-G9 and X1-X4; optional tracks may prototype in isolated environments, no promotion before gates. Pull boot/interface and evidence defects earlier. Day 90 target bench, not qualification. |
| §26 | Verification and evidence | Merge | Retain trace/evidence/failure matrix, add CI negative test for timeout false-success and source-copy drift. Track build, host/sim, hardware, integrated qualification and funded support independently. |
| §27 | Repository baseline | Merge | Most valuable new material; treat as reported local findings pending reproduction. Register commits, commands, logs, severity, affected release/profile, owner, tests and evidence. No private clone path or confidential evidence in public docs. |

Appendix A: preserve glossary after mapping vocabulary to v10. Appendix B: preserve source traceability; add mappings to v10 IDs, actual pinned artifacts and issue evidence. Do not represent inline historical citations as new test evidence.

## Critical conflicts and corrections

| ID | Priority | Source location | Problem | Corrected v10 direction |
| --- | --- | --- | --- | --- |
| M01 | P0 | §27.1, §24 C-06 | Reported private composer and pin disagreement; old v10 preferred eFab pending discovery | Confirm remote repository identity, permissions and canonical branch; if confirmed adopt embeddedos-stack; publish a safe public recipe catalog; reconcile lockfile pin and exact commits; no duplicate composer. Annex update 2026-12-15: confirmed; `embeddedos-stack` is public (default branch master), formerly eFab, renamed in e6cd0d5 |
| M02 | P0 | §27.2 | Reported boot handoff EBPA vs EOSB mismatch | Reproduce from pinned eBoot/eos sources; define versioned bounded handoff ABI; choose upstream boot contract for portable targets; fail on invalid metadata before consuming it |
| M03 | P0 | §27.2 | Reported header v2 vs v1; any related security defect is tracked privately (EI15). | Verify exact formats and trust chain; golden image vectors, wrong version/key/length/digest rejection; authorized recovery and power cuts |
| M04 | P0 | §27.2 | Reported EoSim timeout counted as success | Fix evidence collection before G1 reliance; distinguish successful completion, timeout, skipped/not run, expected timeout; tests and nonzero status for unexpected timeout |
| M05 | P0 | §27.2 | Reported eAI stub success; any related security defect is tracked privately (EI15). | Reproduce at G0; deployment fail closed; negative missing/corrupt/unsupported/model-signature tests, real inference reference vectors and actual metrics |
| M06 | P0 | §27.2 | Reported security defect; tracked privately (EI15). | Reported security defect; tracked privately (EI15). |
| M07 | P0 | §27.2 | Reported standards-compliance claims conflict | Generate claim-to-evidence registry, remove unsubstantiated claims, label exact scopes; legal/licensing review |
| M08 | P1 | §27.2 | Reported 287 copied .c files in ebuild | Compare provenance/hash/license and generated/vendor exceptions; remove accidental forks, pin legitimate vendored sources and maintain patch lifecycle |
| M09 | P0 | §3.2–3.3, §24 C-02 | Collapses intelligence/coordination and omits Z6 fleet/cloud | Keep C/I/O/A and Z0-Z6. Distinct model worker, task owner, identity and remote roles. Enforce local authority even when gateway/fleet compromised |
| M10 | P0 | §7.6, §8.3, §24 C-35 | 9/10/8 service counts; AI/workflow/MCP required; updater listed optional | Keep v10 minimal profile; maintenance lifecycle mechanism required in maintained profile but may run on demand; AI/workflow/MCP only profile optional; count actual processes/units |
| M11 | P0 | §4.1–4.3, §7.5 | Zero-latency, memory-wall removal, deterministic inference, lower power, 'formally verified' claims | Research hypotheses only; measure full latency incl. transfers/queue/fallback, energy per inference and shared-resource contention. Never infer certification from RTOS/microkernel |
| M12 | P1 | §6.10, §7.7, §8.1 | User-mode drivers supposedly cannot crash kernel, MCUs categorically no processes | Isolation requires MPU/MMU/IOMMU or equivalent, fault and DMA tests; describe chosen target/task model not universal claims |
| M13 | P1 | §9.6 | Proposed unified error enum and boot memory-map pointer need ABI/wire definition | Namespaced stable errors, unknown-code handling, retryability and effects; no raw cross-domain pointers, define lengths, alignments, relative offsets or validated target-specific addresses and lifetime; version, bounds, CRC/integrity and auth semantics; bootloader/eos tests |
| M14 | P1 | §21, §25, §26.7 | Old G0–G7 mapping references new gates; 34 vs 43 contradictions; evidence ladder treated as linear | Preserve IDs/legacy_gate + v10_gate; auto-check source/actual counts; maturity dimensions separate; no linear implication that a simulator proves hardware |
| M15 | P1 | §22.8 | eDB frozen while required by gateway; native eos called critical path and research; eNI frozen despite eai-edge | Maintain needed integration/release/security fixes; freeze unrelated feature expansion only; native kernel research doesn't block portable baseline; support exact recipes separately |
| M16 | P1 | §5.17, §22.7, §25.2–25.3 | H3 includes real model but G5 optional; boot compare W14 G4 too late for G1; day-90 conflates gates | At G0 select boot/media candidates; reproduce mismatch before G1; make AI optional in H3 unless required; secure update recovery qualified G4; day-90 lab candidate only |
| M17 | P0 | §27.2 | Reported security defect; tracked privately (EI15). | Reported security defect; tracked privately (EI15). |

P0 is release-blocking for affected scope, not a CVSS score. Some reported defects may already be fixed or may not apply to chosen portable profiles. Do not publish exploit details or private repository evidence.

## Additional draft contracts and acceptance criteria

1. `boot-handoff` — architecture/target-specific handoff format, magic, major/minor, total length, endianness/alignment, verified image/slot identity, boot/reset reason, security epoch, validated memory region descriptors, optional measured-boot reference. No secrets; a digest field alone does not prove trust. Verify compatible versions, invalid offsets/overflow, wrong image, reset and stale state; define lifetime, ownership and immutable vs mutable fields. On Linux adopt the selected bootloader/kernel handoff and expose a typed EoS readiness record rather than inventing a competing generic boot ABI.
2. `image-format-compatibility` — format version, hardware and slot identity, sizes/alignment, signed manifest binding payload, signer/key role, compatibility/security epoch, permitted recovery. Test eFirmware producer -> selected boot verifier -> actual boot -> application confirmation -> rollback/recovery. HSI/storage constraints part of evidence.
3. `status-error` — common portable status vocabulary plus component-specific detail, unknown code mapping, retryability, idempotency and effect certainty; never equate success/zero with unsupported. Separate operation lifecycle state from reason code. Generate bindings and adapters for existing APIs.
4. `evidence-result` — test runner reports pass/fail/timeout/skipped/not run, expected failure explicitly scoped; commit/tool/target/test/conditions/log digests; no empty tests, timeout or tool error counted as success. EoSim and CI integration; actual HIL evidence distinct.
5. `time-counter` — monotonic clock width/frequency/wrap arithmetic, boot/session epoch, lease issued by receiver, wall time uncertainty, reboot recovery; verify 32-bit tick rollover (source reports about 49.7 days for millisecond ticks), long uptime, skew and replay. Use compatible extended API only where needed.
6. `composer-inventory` — canonical repo ID/remote/visibility, pinned revision, profile, dependencies, rights, digest, maturity evidence, ownership and support; reconcile manifests and public generated catalog without publishing private code or secrets.
7. `support-coverage` — exact tuple, upstream dependency coverage gaps, funded maintenance costs/committed resources, primary and backup, dated migration/restore/key-rotation drills, supported features/exclusions, hardware replacement and retirement. No support claim from design or a funding application.
Merge these as refinements to existing v10 contracts and requirements; no automatic claim that seven new independent projects are missing. Proposed IDs assigned only after deduplication.

## Recommended first work order

| Gate | Work | Owner(s) | Evidence |
| --- | --- | --- | --- |
| G0 | Reproduce §27 findings, confirm private composer and canonical inventory, reconcile pins, approve specs authority, public claim register, exact hardware and intended use | architecture + release + maintainers | immutable commit refs, sanitized logs, approved ADRs and target budgets |
| G0–G1 | Fix evidence runner semantics; choose boot chain; define/verify handoff, image format and minimal storage API; native builds then ebuild parity | EoSim, eBoot, eFirmware, eos, ebuild, specs | real board boot and negative tests; no timeout-as-pass; documented differences if artifacts not byte identical |
| G1–G2 | Driver, watchdog, local control and storage recovery | eos, ePhysicalAI-PCB-Hardware-Designs, EoSim | named board, no-model control, IRQ/DMA/timing evidence, safe fault response |
| G3 | eIPC auth, local identity, policy, MQTT and durable event/result | eIPC, eSec, eNet, eDB | negative access/replay and restart tests; no stale authority |
| G4 | End-to-end signed install, trial, rollback and persistent-data recovery | eBoot, eFirmware, eSec, eos, composer | signed correct/incorrect artifacts, power interruption tests and restore |
| G5 if selected | real local model and typed tensors, mandatory admission and resource tests | eAI, eLLM if needed | reference vectors and real measurements; no silent stubs |
| G6–G8 | Pilot, independent reproduction, patch/restore and funded support | product, assurance, release/support | approved scope and support ledger; no premature LTS |
| G9 / parallel | Agent, fleet, media, robot and domain qualification; EPU X1–X4 research | eFlow/eVera/eFleet/eAI/epu/eFPGA and domain teams | separate threat/hazard/resource/quality evidence and approvals |

Use optional laboratory experiments earlier when isolated and funded; do not count their results as production support or let them block the reference product. For P0 defects not relevant to a selected profile, record applicability and prevent the affected component from promotion.

## Document control and public/private separation

Keep one architecture baseline and a controlled annex for source reconciliation, historical roadmaps, hardware details, contracts, verification, competitor data, grant/health program and support economics. Generate diagrams/deck/registers from consistent canonical IDs. Keep security audit evidence and restricted hardware/PDK/partner records access-controlled. Publish capability-level truth, not private file paths, passwords, keys or unaudited vulnerability details.

Suggested next revision name: **EoS v10.1 — Integration and Evidence Amendment**. Do not call this v11 or replace the v10 specification without maintainer approval. Reviewer's decisions: keep v10 vocabulary, use section dispositions above, prioritize evidence reproduction before code changes; no actual repositories or prior v10 files changed. Remaining blockers: authenticated repository access/pinned revisions and tests, exact hardware/profile, owners, license rights and support funds.
