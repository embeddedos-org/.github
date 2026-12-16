# v10 Delivery backlog and gate ownership

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).

The v10 master governs gate definitions. Windows are estimates from authorization; no funding or personnel assigned. A role is not a named committed maintainer. Each issue must obtain owner/backup, actual scope, predecessor, acceptance evidence, resources, and exclusions. All work below is unexecuted. Reference product: one MCU + one gateway, nonclinical monitoring, only a low-risk bounded bench actuator if separately accepted.

| Issue | Gate | Deliverable | Accountable role | Depends | Exit evidence |
| --- | --- | --- | --- | --- | --- |
| T01 | G0 | Commit-pinned repo/component/license inventory; publish evidence-derived status, correct public claims | architecture + release | none | every count/status maps to pinned artifact/report, unknowns explicit |
| T02 | G0 | Resolve specs/composer aliases, ADRs, source of truth, owners | technical steering | T01 | one contract and composer authority; no duplicate implementation |
| T03 | G0 | Exact device/gateway/flash/HSI, BOM, intended-use and threat/hazard budgets | platform + hardware + domain | T01 | reviewed profile and numerical acceptance plan; replacement/rights |
| T04 | G0 | Flow matrix, controller state machine, typed event/request/result, model and support schemas | systems + security | T02,T03 | reviewed default deny, golden/negative vectors |
| T05 | G0 | CI, artifact/evidence receipts, coding-agent governance | build + verification | T02 | protected signer, generated reports, no self-approval |
| T06 | G1 | Native west and BitBake builds, ebuild dispatch parity | build | T03,T05 | equivalent pinned artifacts or explained differences, logs and digests |
| T07 | G1 | Board bring-up, console, clocks/reset, IRQ/memory, eBoot vs MCUboot qualification selection | BSP + boot | T03,T06 | actual board logs, required interfaces and recovery entry |
| T08 | G1 | HSI, BSP and HAL explicit status, driver lifecycle | BSP + verification | T04,T07 | real device I/O, timeout/unsupported/reset tests |
| T09 | G2 | Deterministic local control, protection, sensor calibration and resource reservations | control + safety | T08 | no-model/no-network function and defined fallback, fault injection |
| T10 | G2 | Storage media contract, flash state/config, durability and wear | storage + hardware | T08 | correct media path, power-cut/full/corrupt and budget test |
| T11 | G2 | Bounded health/logs/metrics and HIL fixture | verification + ops | T08,T09,T10 | real fixture calibrated; CPU/RAM/timing/log full/overload results |
| T12 | G3 | Identity/PKI/TLS/credential scopes + crypto provider, local enrollment | security | T04,T07 | wrong root/peer/revoked creds denied, scoped identity |
| T13 | G3 | Real device link, Mosquitto, eIPC, controller ingress and replay/epoch | networking + control | T09,T12 | outage/reconnect, stale/duplicate/forbidden request, actual state reconciliation |
| T14 | G3 | Event validation, durable state/outbox, operator API and audit | gateway | T10,T12,T13 | restart/disk full/broker ACK distinct from physical outcome; operator diagnosis |
| T15 | G4 | Coherent signed firmware/OS release and local updater, health-confirm/rollback | boot + release | T07,T10,T12 | interruption at tested transitions, wrong signer/model/board and rollback rejection |
| T16 | G4 | Backup/export/schema migration, key rotation/offline renewal, artifact registry | security + data | T14,T15 | spare restore, clock/credential failure, incompatible data recovery |
| T17 | G5 | One real tiny model; tensor ABI, eAI admission, negative loader/backend tests | ML + systems | T09,T12,T15 | real model vectors, resource peaks/timing/quality, explicit failure; controller independent |
| T18 | G5 if needed | Selected media/fusion/world read-only test slice | media + ML/domain | T08,T14,T17 | time-aligned valid buffers, revoked/late inputs, quality and isolation |
| T19 | G6 | Partner nonclinical pilot, training and metrics | program + domain | T14,T15,T16; T17 if AI in scope | signed scope, actual acceptance evidence, repeat use, recovery/support effort |
| T20 | G7 | Independent build, patch, restore, incident, supply and trust drills | maintainer + verification | T19 | second engineer reproduces and recovers, actual support estimates |
| T21 | G8 | Approve funded first LTS exact tuple, versions, dates, migration, exclusions | support authority + finance | T20 | signed support decision, coverage of every dependency, named primary/backup |
| T22 | G9 | Durable eFlow, context, optional agent/MCP registry, read-only then bounded action | workflow + security | T14,T16; T17 if using model | parent budgets, injection/approval/cancel/restart tests, no direct device/key access |
| T23 | G9 | Fleet/site, desired/reported, rollout and tenant isolation | fleet + security | T16,T21 for supported release | site partition/reconnect, canary stop, device independent verification |
| T24 | G9 | Robotics/industrial/automotive/health domain adapter and additional boards | domain + systems | T21 and domain gates | specific intended-use risk/evidence/support, no inherited claims |
| T25 | G9 | Enterprise connectors, media UX, apps, optional server and cloud | product + security | T21 and need | approved scope, tenant/connector/stream isolation, support cost |
| X01 | X1 | Measured MCU/DSP/NPU reference and EPU hypothesis | HW research | T03, measured reference | workload, latency/energy/quality/power and feasibility |
| X02 | X2 | FPGA RTL, UVM/assertions/CDC/RDC, HSI and board comparison | RTL + V&V | X01 | reproducible verification and FPGA benchmark, no ASIC claim |
| X03 | X3 | ASIC PDK/IP/DFT/physical design and signoff, partner/funding | silicon + finance | X02 and independent review | authorized tapeout decision or no-go, foundry requirements |
| X04 | X4 | Fabricated silicon/packaging/test, bring-up, errata and qualified software | silicon + platform | X03 | actual silicon/system tests; promotion separately approved, fallback |

## First 30 / 60 / 90 days

> **Superseded.** This 30/60/90 plan is superseded by §12.2 of [architecture.md](../architecture.md). It is retained for traceability only. T-items map to EB/EI backlog items through the `source_refs` field of the [ecosystem backlog](../backlog/ecosystem-backlog.yaml); T-items with no counterpart are retained, not re-planned.

- Days 1-30: T01-T05, choose one reference workload, interview one segment, write spec/flow/HSI, create no duplicate repositories. Start T06-T07 when board/toolchain available. Do not count cross-compile as boot.
- Days 31-60: T06-T10, real board boot/capture/control and storage error handling. Begin HIL fixture; prioritize deterministic baseline and protected startup. Separate no-AI behavior from model tests.
- Days 61-90: finish T09-T11 as feasible, start T12-T14; test one end-to-end authenticated local observation when ready. Draft lifecycle support record and compare boot/update alternatives. Use G4/G5 later if not yet qualified; don't compress schedule to announce LTS. Parallel X1 feasibility only if owners/funding permit.

## Historical work packages retained

| Previous WP/L plan (S06/S07) | v10 workstream |
| --- | --- |
| WP0 scope/partner | T01-T04, T19 |
| WP1/L01 platform | T06-T10 |
| WP2/L03 tensor/weights | T17, T18 |
| WP3/L04 connectivity | T12-T14 |
| WP4/L05 security/updates | T04,T12,T15,T16 |
| WP5/L06 verification | T05,T11,T20 |
| WP6/L10 healthcare adapters | T24, HC0-HC4 |
| WP7/L09 evaluation | T19; domain evaluation separately |
| WP8/L02 OSS/education/support ledger | T01,T05,T20,T21 |
| WP9/L07-L08 cost, suppliers, funding | T03,T20,T21 |

G0/G1/G2 baseline and secure link precede any agent tool that can act. The optional AI and media gates cannot block a useful deterministic monitoring-only product. G8 is a decision, not a promised launch date. Research X gates may run independently before G8, but promotion requires G7/G8-type evidence and funds. The 5/10-year targets require contract review; 10-20+ years means migration continuity. Freeze new optional app work in initial critical path; independent research and bug/security maintenance can continue if separately resourced.
