# Component catalog: from design to deployable unit

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).
>
> Names kept because no current repository carries them: eFleet is deferred, and eos-specs does not exist (the contract/schema home is open decision 4 in [open-decisions.md](../open-decisions.md)). Register entry counts, IDs and evidence text are unchanged; every edit is listed in [ANNEX-CHANGES.md](ANNEX-CHANGES.md).

Every row is a proposed responsibility, not a claim of shipped implementation. Full individual services and acceptance criteria: capability-register.md/json. Master sections 1-14 define invariants. Owner names are logical until assigned to maintainers. The catalog defines pieces by inputs/outputs, not brand names.

| Component cluster | Implementation home | Inputs -> output | Dependency / acceptance |
| --- | --- | --- | --- |
| Silicon/RTL/IP/analog/PDK | epu (RTL/IP), eFPGA (fabric/bitstream), ePhysicalAI-PCB-Hardware-Designs (board, analog) | requirements, HSI -> qualified RTL/netlist/bitstream/board | X gates; simulation, coverage, STA, actual prototype or silicon |
| Interconnect/clock/reset/DMA | ePhysicalAI-PCB-Hardware-Designs + eos | register spec, master IDs -> protected transfers, IRQ | bounds, common-cause, coherency and fault tests |
| Board, memory, storage | ePhysicalAI-PCB-Hardware-Designs + eos | BOM/geometry/calibration -> capability profile | physical revision, flash and durability tests |
| Boot ROM/root/bootloader | vendor/eBoot | verified manifest/image -> authorized boot/handoff | target ROM, keys, recovery and failure tests |
| Firmware/OTA/flashing | eFirmware/eBoot | package + maintenance approval -> installed trial/result | G4 interruption and health-confirm tests |
| BSP/HAL | eos | board resources + device request -> typed result | exact revision, explicit error, IRQ/DMA ownership |
| Drivers | eos/upstream | HAL/class calls -> actual peripheral operations | lifecycle, timeout, reset, invalid argument, real hardware |
| OS/runtime/libs | eos/selected OS | task/process, memory, IPC -> bounded execution | timing/resource/isolated execution; no AI in kernel |
| Protection/control | eos and independent hardware | valid acquisition and authorized request -> bounded output + feedback | no-model/network baseline, independent veto |
| eNet/link/time/discovery | eos/net, eNet | selected interface/identity -> bounded authenticated traffic | freshness, clock/lease, reconnect, ACL |
| Trust/key/identity/policy | eSec | scoped identity and operation -> decision/key-use handle | revocation, wrong root, denied access and separate signer |
| eIPC and broker | eIPC/upstream Mosquitto | authenticated peer and message -> delivery/result contract | no implicit authorization, bounded frames, replay tests |
| Local device service | eos-deviced | typed operation -> restricted controller request | receiver checks; unknown outcome reconciliation |
| Events and state | eos-eventd/eDB | observation/result -> deduped durable event/state/outbox | full disk, backup/restore, migration |
| Observability | eos/eObserve/eSec | health/log/result -> redacted record, alert | actual progress, bounded evidence, separate audit |
| Model management | eAI/eFirmware | signed compatible model -> admitted candidate | peak load/run, rights, vector/task tests, explicit error |
| Accelerator worker | eAI delegates | tensor+admitted resource -> typed observation | op/dtype/size/time/reset, worker sandbox |
| Media/graphics/audio | eos media/upstream | buffer/format/time -> scoped stream | handle ownership, backpressure, permissions and hotplug |
| Fusion/world model | eos control/eAI | calibrated observations -> estimate/proposal | clock/uncertainty, observed vs predicted, no direct output |
| Context fabric | eDB/eSec/eFlow | events/docs -> permission-filtered bounded view | quality, retention/revoke, separate tenants |
| Durable workflow | eFlow | event/operator/task -> scoped request/result | approvals, idempotency, checkpoint and reconciliation |
| Agent/MCP | eVera/eFlow | approved context/tool registry -> proposal | explicit budgets, isolation, read-only first |
| Enterprise | eSyncBridge-Agents/eOffice | approved connector auth -> scoped workflow/data | allowlist, consent, no physical command path |
| Operator UX | gateway UI/eApps | status, task and fault -> authorized intent/approval | clear state/error, recovery and accessibility |
| Fleet/cloud | eFleet (deferred) | inventory/desired config -> rollout/report | scoped tenancy, offline autonomy and reconciliation |
| Domain packages | eos-health/eos-aero/later domain | specific intended use -> scoped product | independent safety/regulatory/eval/support gates |
| Build/SDK/CI | ebuild/.github/EoStudio | pinned source/toolchain -> artifact, report, bindings | native parity, protected signing and reproducibility |
| Simulation/HIL | EoSim/ePhysicalAI-PCB-Hardware-Designs | models/fixtures/test vectors -> scope-labeled evidence | actual hardware for HIL, calibration and fidelity |
| Specifications/composer | contract/schema home (open decision 4) + embeddedos-stack | contracts/locks -> exact profile/release ledger | version/migration, tests, ownership, no duplicate code |
| Support/retirement | release/support authority | qualification + funds -> scoped support term | drills, dependency coverage, second maintainer, export/exit |

## Mapping the 12 service families

A connectivity -> eNet and eos; B lifecycle -> local eFirmware/eBoot + later eFleet; C security -> eSec; D storage -> eos/eDB; E observability -> eos/eSec/eDB adapters; F developer infrastructure -> ebuild/EoSim/.github; G app runtime -> eos/upstream/UI; H industrial -> selected domain adapters and controller; I cloud -> optional site/eFleet; J AI -> eAI/eFlow/eDB; K enterprise -> optional eSyncBridge/eOffice; L hardware -> ePhysicalAI-PCB-Hardware-Designs/epu/eFPGA/eos/EoSim. This assigns every family an implementation home without requiring a separate repo for each alias.
