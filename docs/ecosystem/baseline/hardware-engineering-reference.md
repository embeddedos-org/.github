# Hardware engineering detail - retained source S03

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).
>
> Names kept because no current repository carries them: eFleet is deferred, and eos-specs does not exist (the contract/schema home is open decision 4 in [open-decisions.md](../open-decisions.md)). Register entry counts, IDs and evidence text are unchanged; every edit is listed in [ANNEX-CHANGES.md](ANNEX-CHANGES.md).

**Reference annex, not a second normative architecture.** The content below preserves the complete supplied v9 low-level manual. v10 master controls naming, gate numbering, trust/authority and release policy; `capability-register` maps every HW01-HW32 to v10. No new implementation evidence. Historical sources and dates retained as historical.

---

## EoS v9 — Low-level hardware, silicon, storage and firmware architecture

**Date:** December 10, 2026 | **Status:** Proposed engineering baseline; not an implemented or qualified release.

**Relationship to v8:** This extension expands v8 Layers 1–2 and the engineering/assurance plane, retaining its ten product layers, four runtime domains, all 12 service families and 200 mapped source entries. It defines missing hardware-level contracts and gates, not another OS fork. Where an earlier diagram shows an oversimplified boot, flash, or HAL sequence, this more specific boundary description governs the proposed design. Actual target configuration must be qualified before support. No hardware, RTL, firmware or GitHub changes were made in preparing this design.

## 1. What was missing, and what is already present

The v8 baseline (§§3–5, 8, 10–12 and Appendix A.L) already describes board profiles, DMA, HAL/driver ownership, storage geometry and endurance, flash/FTL as appropriate, FPGA research, security, recovery, manufacturing enrollment and hardware evidence. The gap is the **depth of the hardware implementation and qualification contract**. This revision explicitly specifies semiconductor technology, digital/analog design, interconnects, storage-controller responsibilities, boot media, flashing, factory test, physical board integration, and silicon/board lifecycle. Do not infer that a missing specification means the underlying code is absent. v8 public repo observations are historical as of its review; this extension does not claim a new comprehensive GitHub audit.

The user's hardware skills list contains repeated aliases. Deduplicate it into languages, engineering disciplines, hardware targets, interconnects, verification methods, EDA tools and configuration-management tools. TLC (triple-level cell) is the NAND storage term; Tcl is also a separate, useful EDA scripting language. NAND/NOR are memory architectures, not flash programming transports. A flash part is selected on its exact datasheet and workload, not the acronym alone.

## 2. Master stack: two views of the same system

### 2.1 Runtime stack — physical bottom to application top

Keep the ten stable v8 product layers, and expand the lower two into engineering sublayers rather than renumbering existing software contracts.

| ID | Runtime boundary | Required responsibilities |
| --- | --- | --- |
| L1.H00 | Semiconductor devices and fabrication technology | CMOS/transistors, memory cells, process choice, PDK and technology constraints; purchased components for initial release |
| L1.H01 | Circuit/macro/IP blocks | Logic cells, SRAM/ROM macros, analog/RF, ADC/DAC, PLL, oscillator, memory PHY, pads, ESD, security IP |
| L1.H02 | CPU and compute microarchitecture | ISA, pipelines, caches/TLB, privilege, interrupt controller, MPU/MMU, DSP, accelerators, memory protection |
| L1.H03 | SoC integration/interconnect | AXI/AHB/APB or other qualified fabrics, arbitration, DMA, coherency, clock/reset/power domains, address decode, isolation |
| L1.H04 | Physical memory subsystem | Boot ROM, OTP/eFuse, SRAM/DRAM, NOR/NAND, controller/ECC, managed storage, memory map, calibration/identity storage |
| L1.H05 | Silicon implementation and package | FPGA configuration or ASIC die, package/pins, die/package thermal limits, tested component revision and errata |
| L1.H06 | PCB and electromechanical integration | Power/PMIC, clocks, reset, signal integrity, EMI/EMC, connectors, sensors/actuators, power electronics, independent protection |
| L2.H07 | Platform ROM, security lifecycle and boot configuration | Reset vector, straps, immutable root, boot medium layout, debug lifecycle, authorized recovery |
| L2.H08 | Startup and platform firmware | Clock/reset and SRAM init, DDR training if needed, power/secure firmware, peripheral firmware, loader(s), initial vectors and memory map |
| L2.H09 | Storage and update mechanisms | Media driver, ECC/bad-block handling as needed, partition/volume layout, image authentication, power-loss recovery, write limits |
| L2.H10 | Architecture support and BSP | CPU exception entry, MMU/MPU/cache setup, linker, board descriptors, pinmux, device tree/config, resources, physical wiring, calibration |
| L2.H11 | HAL and driver model | Device-class APIs, bus/peripheral drivers, error/timeout semantics, ownership, IRQ/DMA, safe output initialization and power state |
| L3 | Kernel and execution runtime | Scheduler, memory, IPC, tasks/processes, syscalls where present, runtime and supervision |
| L4 | Security, identity and policy | Keys/trust, authorization, isolation, audit and enforcement at all boundaries |
| L5 | Services and connectivity | Device service, eIPC, eNet, MQTT, updates, time, health, APIs |
| L6 | Data/context/state | eDB, event store, twin, retention, governed context and provenance |
| L7 | Intelligence | eAI, embedded weights, inference, backend delegates, model lifecycle |
| L8 | Agent/workflow orchestration | eFlow, MCP, eVera, optional eSyncBridge-Agents, task state and budgets |
| L9 | Operator experience | Local UI, commissioning, diagnostics, approvals, recovery |
| L10 | Domain applications | Robotics, industrial, healthcare research, aerospace, education, enterprise |

This table is a responsibility decomposition, not a universal boot sequence. A memory subsystem and CPU interact in parallel; hardware and boot firmware are not strictly sequential software layers. Hardware, software, data, RTL, bitstreams, netlists and masks are different artifacts. For example, an FPGA bitstream configures logic; firmware executes on a processor. ASIC layout is a fabrication deliverable rather than a daemon.

### 2.2 Engineering plane — from design to physical product

```mermaid
flowchart TD
  REQ[Workload, intended use, requirements and hazards] --> ARCH[ISA / architecture / memory / interconnect / power budgets]
  ARCH --> RTL[Digital RTL and IP integration]
  ARCH --> AMS[Analog and mixed-signal design]
  RTL --> VER[Lint, simulation, assertions, coverage, formal and CDC/RDC]
  VER --> FPGA[FPGA synthesis, place/route, timing and prototype]
  FPGA --> BENCH[Physical board + driver + workload tests]
  BENCH --> DEC{Measured benefit and funded silicon program?}
  DEC -->|No| PROD[Qualified commodity device profile]
  DEC -->|Yes| SYN[ASIC synthesis and DFT]
  AMS --> PD[Physical layout and implementation]
  SYN --> PD
  PD --> SIG[STA, physical/electrical verification, reliability and signoff]
  SIG --> FAB[Authorized tapeout, fabrication, packaging and production test]
  FAB --> BRING[Silicon bring-up, characterization and errata]
  BRING --> QUAL[Board / firmware / OS / model qualification]
  PROD --> REL[Release, manufacturing provisioning and maintenance]
  QUAL --> REL
```

Verification runs concurrently with design; it is not only a final stage. ASIC is conditional, not an initial release dependency. Design tools do not run in the controller; build and test agents do not hold production signing or factory-root authority. The diagram describes a simplified project flow, not guaranteed fabrication feasibility.

## 3. Semiconductor, circuit and SoC design

### 3.1 ISA and processor foundations

- CPU/MCU: Arm Cortex-M/A or RISC-V as relevant to chosen device; other architectures through qualified platform interfaces. An ISA is an instruction-set contract, not a ready-to-fabricate CPU core. Arm and third-party IP licensing must be evaluated; RISC-V ISA openness does not establish a core implementation's license, quality or support.
- CPU microarchitecture: privilege modes, reset vectors, pipeline, cache policy, TLB, interrupts, timers, memory barriers, atomic operations, debug/trace and performance counters. Specify ABI, endianness and alignment.
- Memory management: MPU for constrained cores where available; MMU for virtual memory; IOMMU or comparable DMA isolation when supported. Define protection before exposing device memory. Never infer independence from core count alone.
- Clock/reset/power: PLLs, clock gating, DVFS where supported, reset controller, watchdog, clock domains, synchronizers, isolation, retention and safe power transitions. Define reset ordering and domain ownership. Include common-cause failures across power, reset, clock and fabric.
- Analog/mixed-signal: reference clocks, ADC/DAC, voltage references, sensor AFE, regulators, PLL/PHY, ESD protection. For purchased IP use datasheet/vendor evidence; for custom IP require schematic, transistor simulation, corner and mismatch analysis, layout and extracted verification.

### 3.2 EPU candidate block architecture

```text
              Application CPU / optional SMP cluster
                       |  coherent fabric if needed
                       v
  Boot ROM / OTP  +-------------------+  DDR/LPDDR controller + PHY
  Security IP ----| main fabric / NoC |-----------------> external memory
                  | AXI / qualified   |
  Accelerator <---| interconnect      |---- DMA / SRAM / ECC
  (NPU/DSP)       +--------+----------+
                           | bridge / firewall / bounded mailbox
                  +--------v----------+
                  | control MCU/core  |-- local SRAM / timer / watchdog
                  | dedicated resources|-- AHB/APB where appropriate
                  +---------+---------+
                            | local peripheral driver path
                  sensor I/O / PWM / encoder / actuator interface
                            |
                  external power stage + independent protection
```

This is a research candidate, not a commitment to an Arm license, RISC-V core, memory technology, exact bus or custom silicon. A dedicated MCU or independent hardware protection can be external to the SoC. If control deadlines cannot be preserved when shared DRAM, DMA, caches or thermal resources saturate, move required control to a qualified independent resource/path. Do not give the application core or accelerator writable access to actuator registers by default. FPGA emulation of logic is not evidence of fabricated silicon timing/power/reliability.

### 3.3 Buses and physical interfaces

| Technology | Intended boundary | EoS responsibility |
| --- | --- | --- |
| AMBA AXI/AXI-Lite | High bandwidth memory-mapped transactions / simpler register access | Define protocol profile, ordering, burst/outstanding limits, timeout, access protection, error response and register semantics |
| AMBA AXI-Stream | Streaming without ordinary address channels | Frame boundaries, backpressure, overflow, ownership and reset |
| AMBA AHB/AHB-Lite | MCU/peripheral interconnect | Arbitration, clock domains, timing and protection |
| AMBA APB | Lower-bandwidth configuration/register devices | Register map, access width, reserved bits, side effects |
| ACE/CHI or selected coherent fabric | Coherent multicore systems where supported | Cache coherency and memory ordering verified end-to-end; do not require coherency for every DMA device |
| NoC / Wishbone / TileLink | Alternative SoC integration mechanisms | Evaluate concrete IP, licenses, bridges, latency and verification; not required baseline |
| DDR/LPDDR/HBM interfaces | Memory controller + PHY and DRAM | Training, refresh, timing, address mapping, ECC options, SI/PI and thermal limits |
| PCIe / USB / Ethernet / CAN | Off-chip or board connectivity | PHY/controller/driver, link state, hot-plug where applicable, DMA isolation and recovery |
| SPI/QSPI/OSPI, I2C/I3C, UART, SD/MMC, JTAG/SWD | Board peripherals, storage or debug | Correct protocol and electrical timing; debug authority is distinct from normal device access |

AMBA AXI, AHB, APB and CHI serve different integration needs [S3]. Do not use AXI as the external MQTT/event protocol. Do not call CXL/PCIe a memory cell type; optional memory expansion/interconnect is a later qualified profile.

## 4. Memory and storage taxonomy: fix the vocabulary

### 4.1 Volatile and nonvolatile memory

| Technology | Persistence | EoS placement |
| --- | --- | --- |
| Registers / flip-flops | Volatile | CPU state, peripheral control and hardware state machines |
| SRAM / cache / TCM | Volatile | Real-time code/data where applicable, buffers, small tensor arena; deterministic behavior depends on implementation |
| DRAM / SDRAM / DDR / LPDDR | Volatile | Host main memory, larger weights/activations, shared buffers; training/refresh/ECC if supported |
| HBM | Volatile | Accelerator-attached high-bandwidth memory; research/server profile if selected |
| Embedded DRAM (eDRAM) | Volatile | Possible on-chip research memory; not a substitute for nonvolatile weights |
| ROM / mask ROM | Nonvolatile, fixed | Immutable boot root, fixed code if platform uses it |
| OTP/eFuse | Nonvolatile, irreversible or constrained programming | Trust anchor digest, device lifecycle and authorized provisioning metadata, not ordinary storage |
| EEPROM | Nonvolatile | Small settings/calibration when suitable; endurance and atomic update still matter |
| NOR flash | Nonvolatile | Firmware, boot code, small state; execute-in-place (XIP) only on supported configurations |
| NAND flash | Nonvolatile | Higher-density data and firmware/model storage when supported; raw vs managed responsibility below |
| FRAM / MRAM | Nonvolatile | Evaluate for high-write state/industrial applications based on exact device properties |
| ReRAM / PCM and other emerging memory | Technology-dependent nonvolatile research | Optional evaluation, no production promise |

A DDR controller's DRAM refresh/ECC is not a NAND controller's ECC and bad-block layer. RAM admission remains distinct from persistent capacity. A model that fits in flash may not fit its runtime RAM/VRAM.

### 4.2 NAND cell types

| Cell type | Bits per cell | Nominal distinguishable states | General trade-off | Candidate EoS workload |
| --- | ---: | ---: | --- | --- |
| SLC | 1 | 2 | Generally greater endurance/retention margin, lower density | Endurance-sensitive firmware/state where justified |
| MLC (conventional two-bit usage) | 2 | 4 | Capacity/endurance balance | Industrial storage when qualified |
| TLC | 3 | 8 | Higher density, typically more demanding program/ECC behavior | General gateway mass storage, models |
| QLC | 4 | 16 | Still higher density; generally lower write-endurance margin and more complex cell-state management | Read-heavy large model/artifact stores when qualified |
| PLC | 5 | 32 | Research/future category; no assumed commercially supported EoS component | Research only |
| pSLC mode | typically 1 on eligible multi-bit media | 2 effective | Capacity sacrificed for workload-dependent benefits | Only where vendor documents mode and guarantees |

Micron distinguishes raw from managed NAND and documents SLC/MLC/TLC/QLC density and endurance trade-offs [S1]. No universal P/E cycle count follows from a cell label. Use part-number, controller/firmware, capacity, temperature, retention, ECC requirements, workload, spare reserve and vendor limits. 2D vs 3D NAND and floating-gate vs charge-trap are different technology dimensions; eMMC, UFS, SSD and SD are device/interface categories, not cell types. Flash programming (erase/program/verify) is not a synonym for using TLC. TLC and Tcl are unrelated.

### 4.3 Raw versus managed storage: two different software stacks

```text
RAW NAND (when selected and supported)
  NAND die / package -> parallel NAND or SPI-NAND interface
  -> controller + PHY / device driver
  -> ECC (controller or device, per part), OOB layout, bad-block handling
  -> raw flash / MTD interface
  -> UBI + UBIFS on supported Linux raw-flash profile
     OR qualified MCU NAND-aware translation / filesystem
  -> storage service / persistence / model artifacts

MANAGED NAND
  NAND + internal controller/firmware (FTL, ECC, bad blocks, wear leveling)
  -> eMMC / UFS / SD or SSD (NVMe over PCIe / SATA as selected)
  -> host controller + block driver
  -> block layer -> partition table / selected filesystem / encryption
  -> host eDB / artifact store / application state

NOR / INTERNAL FLASH
  flash controller + raw flash driver
  -> bounded regions / partition map
  -> firmware slots + small-state storage (littlefs where suitable)
  -> boot / update / config clients
```

The Linux MTD and NAND APIs explicitly distinguish erase/program semantics and raw NAND bad-block/ECC handling; UBI supplies logical erase-block volumes and wear management to UBIFS [S2,S4]. littlefs is a candidate for appropriately supported constrained flash, not a universal raw-NAND ECC solution [S5]. For managed flash, do not create a second generic FTL above the device just because the underlying NAND is TLC or QLC. Device firmware, logical-sector semantics, cache flush and actual power-loss guarantees matter. A Linux block filesystem or database transaction alone cannot guarantee durability on a device with unsuitable flush or power-loss behavior.

### 4.4 Flash and storage HAL contract (new P0 slice)

Expose two distinct interfaces: raw flash geometry/erase/program/read and logical block read/write/flush. Do not fake arbitrary overwrites on erase-before-write media. Define `unsupported` and `uncorrectable` explicitly. A managed storage backend may not expose internal ECC or erase geometry; record such fields as unknown/not applicable and use vendor health interfaces where available.

| Field / capability | Required semantics |
| --- | --- |
| Hardware identity | Exact manufacturer, part/revision, controller/firmware and board binding |
| Geometry | Capacity, addressable region, program/read alignment and granularity, erase unit; raw NAND page/block/OOB and bad-block rules where applicable |
| ECC | Required correction strength and codeword size per raw NAND datasheet; report corrected/uncorrectable states when exposed; distinguish on-die and host ECC |
| Raw-media management | Bad-block markers/tables, remap, spare reserve, wear policy, read disturb/retention and scrub policy when supported |
| Durability | `flush`/`sync` and barrier semantics, atomicity granule, cache behavior, power-failure model |
| Timing | Bounded or explicitly non-real-time erase/program/read; busy states; timeout/reset; XIP stall rules |
| Access policy | Read-only, authorized write, partition access, update-state restrictions, debug/factory lifecycle permissions |
| Recovery | Interrupted operation, uncorrectable data, missing media, full storage, unknown completion, reset, fallback |
| Health | Supported wear/health counters, media errors, remaining reserve when known, temperature and replacement policy |

Proposed driver APIs: `flash_get_geometry`, `flash_read`, `flash_program`, `flash_erase`, `flash_sync`, `flash_get_health`, and separate `block_read`, `block_write`, `block_flush`. They are semantic names for design, not existing EoS symbols. Error/status return values are separate from data. Every request validates range/alignment/overflow and buffer ownership. Use reviewed providers rather than reimplement ECC or encryption without a concrete unmet need.

### 4.5 Write endurance and memory budget

At G0 capture expected writes/day, burst behavior, data retention temperature, read disturb, write amplification, hot metadata, active model size, peak RAM and update staging. For a managed device use its applicable vendor-rated TBW/endurance for the stated workload and the planned lifetime. For a raw-flash feasibility estimate, physical writes are approximately host writes × measured write amplification; usable endurance depends on erase geometry, actual usable capacity, wear distribution, reserves and temperature/retention. This estimate is not a guarantee. Hot counters and crash logs can dominate wear. Bound logs/outboxes, aggregate telemetry, rate-limit writes, reserve recovery space, monitor wear where possible. Test near-full, aged media or a justified wear simulation, and physical power interruption. Keep calibration and identity recoverable but never restore old counters or revoked credentials improperly.

For models, raw weight storage is approximately parameters × bits / 8; quantization metadata, tokenizer, signed manifests, activation/scratch, KV cache, runtime and buffers add capacity. Model reads and storage writes must not starve control. Large language models belong only on capable processors; do not make QLC a prerequisite for device profiles. Maintain one authorized fallback bundle or recovery path, chosen against available storage.

## 5. Flash programming, boot, provisioning and recovery

### 5.1 Different programming and recovery paths

| Path | Purpose | Design constraint |
| --- | --- | --- |
| SWD/JTAG debug/programming | Board bring-up and supported target flash access | Authorized lab only; correct voltage, target/part, tool version, lifecycle/debug policy; readback where allowed |
| ROM serial/USB/DFU boot mode | Vendor-defined initial/recovery image loading | Exact SoC-supported transport and authenticated recovery policy; do not assume universal DFU |
| In-system programming (ISP) / IAP | Device-mounted programming or application-controlled update, as platform supports | Approved regions, power-safe state, compatibility and watchdog/time constraints |
| External flash programmer | Preprogram supported component before assembly or authorized repair | Exact NAND/NOR algorithm, ECC/OOB and bad-block compatibility with target ROM/controller; no generic raw image assumption |
| FPGA JTAG / boot configuration flash | Volatile prototype configuration or persistent FPGA boot image | Pin bitstream to device/board/tool/IP; verify authorization where platform supports and qualify recovery |
| Factory provisioning | Program approved build, enroll identity, calibrate, final-test and set lifecycle | Controlled keys, audit, readback/verification, irreversible operations separately approved |
| OTA or approved offline field update | Deliver authorized firmware/OS/model/config changes | Coherent release, stage, trial, verify required application health, commit or recover |

Do not program OTP/eFuses, disable debug, erase a real device or change irreversible boot security settings merely from a proposed manifest. Require reviewed part-specific procedure, verified recovery, authorized operator, independent confirmation, and logged outcome. Keep dev and production keys and programming paths distinct. A/B is one candidate, not a universal minimum for a small MCU.

### 5.2 Board-specific boot flow

```text
Power/reset -> platform ROM and selected boot media
  -> minimal clock/memory/boot-media setup (order is target-specific)
  -> authenticate next-stage code under platform trust policy
  -> loader(s): slot and compatibility selection, required memory init
  -> authenticate selected firmware/OS/bitstream bundle where applicable
  -> architecture startup / BSP / RTOS or kernel / drivers
  -> local controller enters defined startup mode and required protections
  -> optional services + model admission -> application health trial
  -> confirm compatible release or authorized recovery
```

Raw NAND boot is a special hardware/software boundary: match ROM-supported page geometry, boot copy locations, ECC algorithm/layout, bad-block rules, and permissible boot regions to the device specification. A correct generic NAND filesystem does not make an image ROM-bootable. For NOR XIP prove the behavior during flash erase/program, cache misses and concurrent access; move required code/data to an independent RAM/bank when required or prohibit update during critical operation. For Linux managed storage, verify its partition/boot area selection and bootloader support. Do not assume that every SoC has the same eBoot Stage 0/Stage 1 layout.

### 5.3 Conceptual storage layout (no addresses assigned)

```text
immutable ROM / OTP trust anchor (if provided)
protected boot code + redundant boot selection metadata
firmware/system slot A | firmware/system slot B (if capacity permits)
model bundle A        | model bundle B / authorized recovery model (if required)
versioned configuration / calibration / protected identity handles
bounded persistent data + event/crash log
reserved recovery / spare capacity
```

For constrained targets a recovery-loader/streamed or swap-style strategy may be appropriate, but must prove power-loss recovery. Store boot state redundantly or transactionally as supported; never overwrite the only recoverable image. Separate immutable recovery, normal rollback, anti-rollback/security epoch and persistent data migration. Commit anti-rollback metadata at the correct authenticated activation boundary, not so early that a failed trial makes the previous authorized recovery image unusable. The exact floor and recovery authorization mechanism must be documented; revoked/insecure images cannot be silently reintroduced. Android's verified A/B documentation illustrates why slot confirmation and rollback metadata ordering matter [S6]. No particular Android mechanism is mandated.

## 6. Close the register-to-driver contract

The hardware team and OS team need a shared, versioned **hardware/software interface (HSI)**. This is the critical link between RTL, FPGA/ASIC and HAL. It should be the single source for controlled register definitions and test fixtures, not manually duplicated headers. Consider SystemRDL or a suitable register-description format (CMSIS-SVD for compatible MCU workflows, IP-XACT where needed); select and pin one authoritative source for each hardware block. Generated C/Rust headers and docs are derivative; use toolchain/code review and reproducible generation. Standard formats are candidates, not proof of compatibility.

Required HSI fields:

- Hardware IP ID and revision, compatible revisions, memory/address map, bus/protocol and access width/alignment, endianness, privilege/region.
- Registers, reset values, readable/writable/reserved fields, read-clear/write-one-to-clear and other side effects, ordering barriers, posted write semantics.
- Clocks/resets, clock-domain crossings, interrupt routing and trigger semantics, DMA addressability/cache coherency, shared memory ownership and lifecycle.
- Feature discovery, capability flags, maximum queue depth, descriptors and firmware ABI, timing/timeout bounds, resource/power limits.
- Errors and interrupt acknowledgement, fault containment, safe reset, quiesce/removal, errata and workaround version ranges, negative tests.

```text
HSI specification (versioned, reviewed)
   +--> RTL register implementation / hardware VIP
   +--> generated register headers + documented semantics
   +--> simulation models / register tests
   +--> BSP bindings / device-tree properties when appropriate
   +--> HAL and drivers
   +--> conformance and HIL evidence
```

Software-facing semantic contracts belong in `eos-specs`; block-specific source register descriptions belong with the owning hardware design, pinned by a manifest. Do not mix physical register details into portable task/observation APIs. Native `eos/hal` and `eos/drivers` can access approved target mechanisms; Linux applications use OS interfaces (`/dev`, socket, syscall, subsystem APIs) through restricted adapters, not arbitrary MMIO access. Userspace drivers need actual memory/DMA/interrupt/power isolation. eAI accelerator delegates own model/compute semantics; kernel/device drivers own low-level device control and DMA. No independent actor may write an actuator register outside the authoritative local controller/protection design.

## 7. Complete board/driver/firmware stack and daemons

### Board bring-up order (adjust to chosen platform)

Check schematic/BOM/revision, rails/current, reset and clocks; verify console/debug access under lab policy; run minimal boot and memory tests; bring up timer/interrupt/watchdog, GPIO/pinmux, buses, storage, DMA and sensor/output interfaces; measure clock/timing/power; initialize outputs in a safe defined state; verify calibrated input and control fallback; then add networking/optional AI. Verify actual fault behavior with controlled lab rig and independent limits before actuator operation. Record component revisions, equipment, calibration, environmental conditions, fixtures and test artifacts.

| Driver responsibility | Examples / acceptance |
| --- | --- |
| Architecture/platform | CPU startup, timers, IRQ controller, clocks, reset, pinctrl, MPU/MMU, watchdog; interrupt storm/reset tests |
| Buses / PHYs | SPI, I2C, UART, CAN, PCIe, USB, SD/MMC, Ethernet PHY; timeout, bus recovery, link and concurrency tests |
| Memory/storage | Flash/NAND/NOR, DMA, eMMC/SD/NVMe if relevant; geometry, ECC, full/storage error, power-cut tests |
| Sensor / acquisition | ADC, IMU, camera, temperature, encoder, microphone, GNSS, biosignal; valid timestamps/calibration and disconnect behavior |
| Output / power | PWM, GPIO, motor/servo/valve interfaces, PMIC/regulator, thermal; default output, independent limits, watchdog and reset |
| Compute / trust | GPU/NPU/DSP/FPGA, secure element/TPM, crypto; buffer ownership, auth, timeouts, reset, saturation and interference |

Retain v8's driver lifecycle UNBOUND → PROBED → INITIALIZED → READY → ACTIVE → QUIESCING → STOPPED/SUSPENDED; FAULTED and REMOVED are explicit; recovery revalidates identity/state. All HAL APIs state ISR/thread context, timeout/blocking, resource ownership, buffer sizes, error codes and reset semantics. On MCU use bounded tasks for capture/control/protection, telemetry and update. On Linux use systemd or selected supervisor and existing v8 services (eos-deviced, eos-identityd/policyd, eos-eventd, eIPC, Mosquitto, eDB, eAI, eos-updated, eos-healthd, etc.). Extend rather than duplicate:

| Proposed logical function | Home | Connection |
| --- | --- | --- |
| Media health / wear monitoring | eos storage driver, optional eos-healthd on host | Typed, capability-aware health observations, no raw write privilege |
| Local flash/update writer | eos/eFirmware with eBoot activation policy | Restricted update operation; exclusive writer for protected regions |
| Manufacturing programming station | ePhysicalAI-PCB-Hardware-Designs manufacturing + eSec + ebuild | Authorized signed release + device identity + approved test fixture; no production runtime dependency |
| Hardware test runner | EoSim/HIL and ebuild | Pinned board/bitstream/image, instrument readings, evidence receipt; no direct field command authority |
| Hardware registry / support state | Stack composer + eFleet later | Board/SoC/IP/media revision and compatible release, not an additional source of truth |

## 8. Hardware design and verification tools — adopt the full skills list

Tools are candidates; open-source project licenses and commercial/PDK/IP agreements must be checked per project and version. No requirement to buy all listed tools. Preserve legacy tool versions only where a maintained legacy target needs them; select a reproducible supported toolchain for new work.

| Group | User terminology and additions | Recommended EoS use |
| --- | --- | --- |
| Hardware design disciplines | Computer Architecture, Design, Component Design, Digital Circuit Design, Integrated Circuit Design, VLSI, RTL design | Requirements, microarchitecture, circuit/RTL/IP, power/timing budget and integration |
| Hardware targets | ASIC / Application-Specific Integrated Circuits; FPGA / Field-Programmable Gate Arrays | Commodity first, FPGA for research/prototyping, ASIC only with funded signoff and fab/test path |
| HDL | Verilog, VHDL, SystemVerilog | Synthesizable RTL in selected language subset; SystemVerilog for assertions/testbenches; maintain VHDL when required by IP |
| Software and automation | C, C++, Perl; add Python, Tcl, shell, Rust where justified | Firmware, golden models, drivers, tools, EDA automation. Avoid creating redundant languages in a minimal product |
| HDL simulation | ModelSim/Questa (licensed edition/version); open candidates Verilator, Icarus Verilog, GHDL | RTL unit/regression tests; tool capabilities differ, especially full UVM and mixed-language support |
| Verification methodology | UVM, OVM, assertion-based verification, functional verification, coverage-driven verification, V&V, functional/code coverage | UVM on compatible tools for appropriate complexity; OVM legacy maintenance; lighter cocotb/testbenches and formal where effective. Requirement traceability and negative tests regardless of framework |
| FPGA implementation/debug | Xilinx ISE, ChipScope; Vivado + appropriate ILA/System ILA/VIO for supported devices; other vendor tools as required | Legacy ISE/ChipScope for exact existing target only; migrate supported new designs; pinned constraints and bitstreams |
| Analog/mixed-signal | Cadence Virtuoso, Spectre; ngspice and compatible open tools for selected research | Schematic, analog/RF/memory/mixed-signal simulation, PVT, mismatch and extracted behavior; signoff requires accepted models/tools |
| Digital ASIC flow | Add synthesis, physical design, STA, DFT, extraction/signoff tools; Yosys/OpenROAD/OpenSTA/KLayout as research candidates | RTL to netlist to layout with suitable PDK, timing and physical constraints. Foundry-approved tools/rules for actual tapeout |
| Source/config management | Perforce, Perforce Data Management, Git/GitHub | Choose one authoritative source per artifact; pin HDL, netlists, PDK/IP refs, tools, board docs and generated outputs; separate public from restricted files |

Accellera's UVM is a SystemVerilog-based methodology/standard [S7]. AMD documents migration from ISE/ChipScope and newer debug cores [S8]. Cadence documents Virtuoso/Spectre for analog/mixed-signal engineering [S9]. OpenROAD provides a public digital RTL-to-GDS flow example [S10], not universal ASIC signoff for every process. No tool is a deployed OS layer; commercial tool access and proprietary PDK/IP rights are not assumed.

## 9. Verification, validation, physical signoff and manufacturing

| Stage | Tests and evidence | Promotion condition |
| --- | --- | --- |
| Requirements / architecture | Traceability, intended use, timing/power/memory budget, threat/hazard/common-cause analysis, interface specification | Approved requirements, acceptance criteria and owners |
| RTL / IP | Lint, unit simulations, directed/constrained random testing, scoreboard/reference model, protocol assertions (SVA), code/functional coverage, negative cases | Required scenarios covered, reviewed exclusions and reproducible logs; coverage percentages alone are insufficient |
| Formal and crossings | Property checking, equivalence where applicable, CDC/RDC, reset and X/initial-state behavior, memory ordering | Critical properties discharged or documented limitations; assumptions and bounds recorded |
| FPGA implementation | Synthesis, timing constraints, place/route, STA, pinout/clock/power, board debug, HSI/driver interoperability | Exact FPGA/board/bitstream/tool versions tested; measured workload and interference; not ASIC timing proof |
| ASIC DFT and physical | Scan/ATPG, MBIST/LBIST where justified, boundary scan; synthesis/equivalence, floorplan/PDN, placement, CTS, routing, extraction, setup/hold across required PVT corners, SI/IR/EM and thermal | Review DFT/test coverage and foundry-required timing/electrical/physical checks; no outstanding unapproved critical violations |
| Analog/physical verification | Schematic, PVT, Monte Carlo/mismatch as appropriate, extracted simulation, DRC/LVS/ERC and package/board SI/PI | Qualified device/model assumptions, required signoff and controlled waivers |
| Fabrication and packaging | Licensed PDK/IP, tapeout database, mask/fab route, wafer probe/sort, assembly/package and final ATE | Contracted foundry/test partner, known test limits and traceability; no fabrication claim from GDS alone |
| Silicon bring-up and board qualification | Power/reset/clock, scan/diagnostics, memory, boot, buses, firmware, measured timing/power, characterization/errata, stress and environmental tests matched to use | Specific silicon stepping and board rev, verified HSI, recovery and relevant limits |
| System HIL and product | Sensor/actuator, workload, model quality, resource interference, storage power cuts, corrupted images, identity and recovery, EMC/reliability tests where required | Independent reviewed evidence for exact configuration and intended use |
| Factory release and service | Programming station, calibration, serial/lot/board trace, unique enrollment, approved debug state, RMA and decommission | Controlled process and operators; manufacturing change/requalification and support funded |

V&V distinguishes verification (meets defined requirements) from validation (appropriate for intended use). A simulation coverage number, DRC pass, or cryptographic signature is not a system safety or regulatory certification. Choose relevant standards with domain/quality leads (e.g., applicable functional safety, electrical safety, EMC, cybersecurity, reliability, and medical/aviation requirements); scope and evidence must be assessed separately. For all stages create signed or access-controlled objective evidence from CI/lab tools, not solely AI-generated summaries. Capture exact source commit, HSI rev, board/SoC revision, tool and IP/PDK version, constraints, test seed, environment/instrument calibration, actual measurements, logs and reviewer. Record what was not tested and the limitations of formal assumptions.

## 10. Manufacturing, hardware lifecycle and LTS

A device release record must now bind: chip part/stepping/package and approved alternatives; board revision and BOM; component datasheets/errata; hardware IP/register contract; RTL/netlist/bitstream and tool/constraint version where applicable; boot ROM and supported media; flash part/controller/firmware and geometry or block capabilities; endurance/retention assumptions; boot/partition and security lifecycle; test fixtures and calibration; firmware/OS/drivers/services/models/policies; exact support start/end; maintenance, replacement, migration and funding. Preserve access to allowed design sources, tool licenses and reproducible build images; never publish restricted PDK, IP or secrets. Document PCN/EOL and approved substitutions, requalification triggers, spares and RMA. A different density, controller firmware or flash geometry can require new qualification even when marketing name/pinout is unchanged.

Factory flow: authorized BOM/revision and work order -> approved signed artifacts -> controlled station/fixture -> programming and verify where permitted -> board tests and calibration -> unique identity enrollment -> review intended lifecycle/irreversible operations -> final test and release record -> ship -> monitored operation -> repair/replacement -> authorized retirement. Maintain distinction between device enrollment, device identity, user access and signing authority. Provisioning must not expose private keys in logs or duplicate one key across a fleet. Debug/repair authority is separate from normal runtime. For regulated domains do not claim production use or certification from an engineering demo.

LTS must include hardware supply, maintenance of vendor BSPs, security and storage reliability—not just OS branch maintenance. A 5-year target from a future qualified release (extended support up to 10 years only when separately funded and scoped) remains a proposal. Upstream versions and supplier availability are checked at release; no guaranteed 10-year part supply. Maintain a migration drill with substitute board/media and backup/restore, key continuity and qualified compatibility. Replacement can be a new configuration with conformance tests and explicit transition; do not promise old binaries run on any new silicon. Do not invent TBW, P/E, power, clock, thermal or deadline budgets before selecting exact target.

## 11. Repository ownership and proposed directory structure

Use the existing v8 ownership model. These paths are proposed additions within existing repositories; not claims of current folders. Confirm private/renamed projects before creating duplicates.

> **Annex update 2026-12-15 (v10.2.1, per proposed org ADR-206).** The repository homes in this section now use the current organisation. Boards, schematics, BOM, power, SI/PI, fixtures and manufacturing go to `ePhysicalAI-PCB-Hardware-Designs`. RTL, processor cores, registers and design verification go to `epu`. FPGA fabric, constraints and bitstreams go to `eFPGA`, which consumes the `epu` roadmap by pinned reference. HAL work extends the existing `eos` layout under `hal/include/eos` instead of adding a parallel HAL tree. The cross-project contract and schema home is open decision 4 in [open-decisions.md](../open-decisions.md); no `eos-specs` repository exists. The single composer is `embeddedos-stack` (formerly eFab).

| Capability | Home | Decision |
| --- | --- | --- |
| Hardware/reference boards | `ePhysicalAI-PCB-Hardware-Designs` | Extend board manifests, schematics/BOM, power, SI/PI, fixtures and manufacturing; EPU research is homed in `epu` and `eFPGA` (next two rows) |
| RTL / silicon design | `epu` | Processor cores, RTL/IP and design verification under a research-only label; use a restricted location only if licenses or patent plans require it |
| FPGA fabric and bitstreams | `eFPGA` | FPGA constraints, fabric and bitstream research; consume the `epu` roadmap by pinned reference, no duplicate `epu` architecture |
| HSI contracts | Contract/schema home is open decision 4 (`embeddedos-stack/schemas` or a future specs repository); hardware-specific source stays with its IP owner | Stable cross-repo contracts, revision compatibility, generated fixtures |
| BSP, raw/block storage, HAL, drivers | `eos` | Extend existing paths, including `hal/include/eos`; use upstream portable target providers, no parallel eHAL/eDrivers/eNAND repos |
| Boot, recovery and flash programming integration | `eBoot` + `eFirmware` + local update service | eBoot trust/boot policy, eFirmware image/update integration, shared storage contract; no independent redundant flash stack |
| Build, SDK, RTL generation | `ebuild` + hardware repo CI | Pin vendor/open tool versions and recipes; hardware build tasks remain engineering-only |
| HIL and simulation | `EoSim` plus hardware verification tooling | Separate RTL, FPGA, emulator, physical-board and silicon evidence; lab automation can become a separate project if necessary |
| Security and factory identity | `eSec` + authorized manufacturing process | Trust, keys, provisioning/attestation when supported, debug lifecycle |
| AI accelerator | `eAI` delegates + `epu` RTL + `eos` driver | Distinguish hardware, kernel driver, and tensor job interface |
| Integration and support | `embeddedos-stack` (composer); later `eFleet` (deferred, no repository) | Lock exact hardware/firmware profile, track support and rollout, no direct register authority |

```text
# Proposed additions, not a current repository tree
 ePhysicalAI-PCB-Hardware-Designs/
   boards/<board>/<revision>/{schematic,bom,layout,bringup,tests}
   manufacturing/{fixture-specs,provisioning-procedures,qualification}
 epu/                          # processor cores, RTL/IP, registers, DV (research-only)
   {architecture,ip,rtl,registers,dv,physical-design}
 eFPGA/                        # FPGA fabric, constraints, bitstreams; pins the epu roadmap
 eos/
   arch/<isa>/                 # startup, exceptions, memory protection
   soc/<family>/               # registers, clocks, reset, IRQ, DMA
   boards/<board>/             # BSP and approved hardware descriptors
   hal/include/eos/            # extend existing HAL headers: core, bus, io, storage, compute, power
   drivers/{platform,bus,memory,storage,sensors,actuators,compute}/
   services/{storage,update,health}/
 eBoot/                        # selected boot medium/verification/recovery
 eFirmware/                    # image and update integration
 (contract/schema home)        # open decision 4: embeddedos-stack/schemas or a future specs repository
 EoSim/                        # simulation + HIL orchestration
 ebuild/                       # reproducible build/SDK/EDA recipes as applicable
 embeddedos-stack/             # the single composer (formerly eFab)
   profiles/ locks/ hardware/ qualification/ support/
```

Do not create repositories named eVerilog, eNAND, eTLC, eMLC, eAXI or eUVM merely from these terms. Start as capability modules or research workstreams; new repositories require independent interfaces, consumers, maintainers and budget. The `epu` and `eFPGA` repositories already exist (2026-12-15); keep their scope justified by IP/license/access and lifecycle requirements, not by branding. Coordinate patent counsel and IP rights before disclosing enabling custom-chip details if protection is intended; no patentability assessment is made here.

## 12. Gate-based roadmap: commodity product and parallel EPU research

Preserve v8 G0–G7. H-gates below expand low-level work; they are not separate calendar promises and do not make custom silicon mandatory for first LTS.

| Hardware gate | Relation to v8 | Deliverable | Exit evidence |
| --- | --- | --- | --- |
| H0 Exact workload and selection | G0 | One board/SoC, one boot medium, one state store, HSI/media contract, numeric budgets, risk review | Reviewed part datasheets, BOM, memory map, toolchain, owner and test plan |
| H1 Board and boot bring-up | G1 | Commodity board, power/reset/clock, console, boot, BSP, required I/O, local protection | Actual physical target logs, controlled reset/fault tests, verified authority |
| H2 Storage and memory | G1–G3 | Media driver, raw/managed distinction, persistence, recovery, power-cut/near-full tests, resource bounds | Geometry and durability evidence, bad-block/ECC tests when applicable, timing/interference tests |
| H3 End-to-end Device + Gateway | G2–G3 | Real eAI model, signed images, eNet/MQTT, eDB, update and recovery | Offline function, failed/unauthorized update, model fallback, hardware tests and independent rebuild |
| H4 Supported hardware baseline | G5 | Reproducible hardware configuration, evidence, factory/repair process appropriate to volume, approved support and migration | Named maintainers, exact scope, hardware supply plan, funded maintenance; only then announce LTS |
| X1 EPU architecture research | Parallel X / G7 | Reference workload, measured commodity bottleneck, register/RTL experiment | Measurable research goal; legal/IP and safety constraints identified |
| X2 FPGA research | X / G7 | One accelerator/interconnect/protection mechanism, verification, software HSI adapter | Verified RTL and measured FPGA comparison against conventional baseline |
| X3 ASIC feasibility and signoff | X / conditional | PDK/IP rights, partner, PPA and cost study, DFT, verification, physical/signoff plan | Funded tapeout authorization, independent design review and foundry-required signoff |
| X4 First silicon and promotion | X / conditional | Fabricated/package-tested device, characterization, errata, board/firmware drivers, lifecycle plan | Actual silicon/system evidence and independent support decision; retain commodity fallback |

FPGA and ASIC research may start independently without blocking commodity delivery; promotion remains evidence-driven. H4 is not a fixed time or guarantee of clinical/aviation suitability. Only add second board, NAND class, new storage controller or ASIC stepping after its qualification/support burden is approved.

### First 90 days from authorization (proposed)

- Days 1–15: select one MCU/RTOS + gateway and supported media; review datasheets; assign owners; define HSI/media contract, acceptance budgets, hazards and support record; reconcile canonical specs and composer.
- Days 16–30: prove physical boot, console/timer/IRQ, required I/O, independent control protection and storage read/write/erase/flush contract; establish fixture and firmware-image identity.
- Days 31–60: test flash/storage power cuts, full media, invalid/corrupt images, real workload, resource interference and authenticated network. Add one admitted model and evidence-bound device observations, not generic LLM control.
- Days 61–90: integrate a trial update/recovery path; demonstrate offline/reboot behavior; independent rebuild and restore; record all failed/unexecuted tests and maintenance estimates. Research team may compare one FPGA block to commodity baseline separately.

Suggested workstreams and accountable roles: architecture/HSI; digital RTL/FPGA; verification/validation; board/analog/power; BSP/drivers/storage; boot/security/provisioning; runtime/AI/network; test/release/LTS. Assign actual primary and backup maintainers before qualification. ASIC physical design, DFT, fabrication/test and analog specialist roles are conditional research resources, not required headcount for the first device.

## 13. New low-level requirement register

The register supplements the 200 v8 source entries; these 32 proposed requirements are newly explicit or refined (not all wholly new capabilities). Every acceptance test is planned/unexecuted until linked to actual evidence.

| ID | Requirement | Proposed owner | Gate | Acceptance criterion |
| --- | --- | --- | --- | --- |
| HW01 | Hardware identity/BOM/errata | ePhysicalAI-PCB-Hardware-Designs | H0 | Exact revisions, supplier limits and compatible profile recorded |
| HW02 | ISA/ABI/privilege | eos | H0/H1 | Startup and ABI tests on named target; privilege boundary defined |
| HW03 | HSI/reg map versioning | ePhysicalAI-PCB-Hardware-Designs + eos-specs | H0 | Generated header/RTL/mock agree; invalid revision rejected |
| HW04 | Clock/reset/power domains | ePhysicalAI-PCB-Hardware-Designs + eos | H1 | Reset/clock fault tests and defined startup outputs |
| HW05 | Interconnect access control | ePhysicalAI-PCB-Hardware-Designs + eos | H1/X2 | Unapproved master cannot reach protected regions |
| HW06 | DMA/cache/IRQ ownership | eos | H1/H3 | Stress and restart tests; no stale/overwritten buffers |
| HW07 | Memory hierarchy and map | eos/ePhysicalAI-PCB-Hardware-Designs | H0/H1 | Linker/MPU/MMU and reserved regions checked |
| HW08 | DRAM init/training if applicable | BSP | H1 | Selected board memory tests and recovery behavior |
| HW09 | Flash cell/media taxonomy | ePhysicalAI-PCB-Hardware-Designs/eos | H0 | Exact part and raw/managed responsibilities documented |
| HW10 | Raw flash geometry/program semantics | eos | H2 | Misaligned/out-of-range/invalid operations rejected |
| HW11 | Raw NAND ECC/OOB/bad blocks | eos | H2 if selected | Correctable/uncorrectable and bad-block handling verified |
| HW12 | Managed storage flush/cache | eos | H2 if selected | Power-cut/durability checks match declared guarantees |
| HW13 | Wear/retention budgeting | eos + ePhysicalAI-PCB-Hardware-Designs | H2 | Workload and vendor limits support target life or migration |
| HW14 | Media health and full behavior | eos/health | H2 | Bounded logs, full-device response, supported health flags |
| HW15 | Boot ROM media compatibility | eBoot/BSP | H1 | Selected media boots using exact ROM constraints |
| HW16 | Authorized flashing paths | eFirmware/ePhysicalAI-PCB-Hardware-Designs | H1–H3 | Correct target/image and logged verification; no unauthorized write |
| HW17 | Factory identity and debug lifecycle | eSec/ePhysicalAI-PCB-Hardware-Designs | H3/H4 | Unique enrollment, approved irreversible-operation controls |
| HW18 | A/B or alternative recovery | eBoot/eFirmware | H3 | Interruptions at tested stages restore authorized operable configuration |
| HW19 | Security epoch / data migration | eBoot/eSec/eDB | H3 | Failed trial cannot destroy authorized recovery; old forbidden image rejected |
| HW20 | XIP and storage contention | eos | H2/H3 | Required control remains within validated bounds or enters approved fallback |
| HW21 | PCB SI/PI/thermal/EMC | ePhysicalAI-PCB-Hardware-Designs | H1/H4 | Intended-use electrical/environmental evidence |
| HW22 | Independent control/protection | eos/ePhysicalAI-PCB-Hardware-Designs | H1/H3 | Controlled fault tests and authority/common-cause analysis |
| HW23 | RTL style, lint and simulation | hardware research | X1/X2 | Repeatable regression and reviewed failures |
| HW24 | Assertions/formal/CDC/RDC | hardware verification | X2 | Critical properties and crossing checks with assumptions |
| HW25 | Functional/code coverage and V&V | hardware verification | X2 | Requirement coverage with reviewed exclusions and test results |
| HW26 | FPGA constraints and bitstream | eFPGA research | X2 | Named board/bitstream and measured timing/workload |
| HW27 | Analog/mixed signal verification | ePhysicalAI-PCB-Hardware-Designs research | X3 if custom | Required PVT/extracted/mismatch tests |
| HW28 | ASIC synthesis/DFT/physical signoff | conditional epu | X3 | Foundry-required checks and approved test plan |
| HW29 | Fab, package, silicon characterization | conditional epu/partner | X4 | Actual test/errata and qualification records |
| HW30 | Board test, fixture and factory trace | ePhysicalAI-PCB-Hardware-Designs/EoSim | H4/X4 | Reproducible test, calibrated instruments and traceable release |
| HW31 | Supply/repair/migration and tool rights | release/support | H4 | Approved alternatives or plan, backups, maintainers and funding |
| HW32 | Separation of dev and production authority | .github/ebuild/eSec | H0–H4 | AI/CI cannot self-approve signing, factory security state or release |

## 14. Reference profile record (illustrative, not deployable)

```yaml
schema_version: proposed-hw-profile-v0
status: proposed_unqualified
profile_id: TBD
board:
  part: TBD
  revision: TBD
  bom_digest: TBD
soc:
  part: TBD
  stepping: TBD
  isa_abi: TBD
  hsi_revision: TBD
  errata_review: TBD
memory:
  volatile_map: TBD
  storage:
    part_and_controller_firmware: TBD
    interface: TBD
    kind: TBD # raw_nor / raw_nand / managed_block / other
    cell_type: TBD # if known and applicable
    raw_geometry_ecc: TBD # only if raw; exact part constraints
    flush_and_power_loss_contract: TBD
    endurance_workload: TBD
boot:
  rom_constraints: TBD
  approved_boot_chain: TBD
  release_layout_digest: TBD
  recovery_strategy: TBD
  debug_lifecycle: TBD
build:
  source_locks: TBD
  tool_versions: TBD
  fpga_bitstream_digest: null # if applicable
qualification:
  required_deadlines: TBD
  power_temperature_envelope: TBD
  test_evidence: []
  board_qualification: not_run
support:
  status: research_only
  primary_owner: TBD
  backup_owner: TBD
  supplier_eol_migration: TBD
  approved_start_end: null
```

No guessed flash addresses, erase sizes, ECC strength, key values, permanent lock settings or pass results. Generated configuration may be used only after validation against exact hardware documentation and authorized review.

## 15. Sources and limits

Design baseline: `EoS_v8_Unified_Architecture_and_Service_Adoption_Roadmap.md` (Dec 10, 2026), v5–v7 as preserved in v8, both gap-analysis inputs and the current user's hardware/EDA list. The following targeted primary technical references were consulted for the new low-level distinctions. Tool lists, profiles, ownership, gates, IDs and implementation choices are new proposals, not existing EoS code or compliance assertions.

- S1 [Micron — choosing the right NAND](https://www.micron.com/products/storage/nand-flash/choosing-the-right-nand): cell type and raw/managed distinction; select exact part datasheets.
- S2 [Linux MTD NAND driver interface](https://docs.kernel.org/driver-api/mtdnand.html): raw NAND error correction and bad-block handling.
- S3 [Arm — AMBA specifications](https://www.arm.com/architecture/system-architectures/amba/amba-specifications) and [protocol overview](https://www.arm.com/architecture/system-architectures/amba): AXI/AHB/APB/CHI and related protocols.
- S4 [Linux MTD, UBI and UBIFS](https://docs.kernel.org/filesystems/ubifs-authentication.html): raw media interface/volume/filesystem boundaries.
- S5 [littlefs](https://github.com/littlefs-project/littlefs): intended constrained flash filesystem behavior and underlying sync contract.
- S6 [Android Verified Boot flow](https://source.android.com/docs/security/features/verifiedboot/boot-flow): example ordering of A/B success and rollback metadata; not a requirement to adopt Android.
- S7 [Accellera UVM](https://accellera.org/downloads/standards/uvm): reference implementation and standard.
- S8 [AMD ISE to Vivado debug migration](https://docs.amd.com/r/en-US/ug911-vivado-migration/Migrating-ISE-ChipScope-Logic-Analyzer-to-Vivado-Hardware-Manager) and [Vivado HDL instantiation/debug](https://docs.amd.com/r/en-US/ug994-vivado-ip-subsystems/Using-the-HDL-Instantiation-Flow-in-IP-Integrator): tool/core support is device- and release-specific.
- S9 [Cadence analog design](https://www.cadence.com/en_US/home/explore/analog-design.html): Virtuoso/Spectre and analog layout/verification scope.
- S10 [OpenROAD Flow Scripts user guide](https://openroad-flow-scripts.readthedocs.io/en/latest/user/UserGuide.html): example open digital physical-design flow, not universal signoff.

**Immediate decision to ratify:** one commodity MCU plus gateway, one exact storage medium per device role, an explicit HSI and flash contract, and the H0–H4 qualification plan. Retain EPU/FPGA and ASIC as a separate research line; promote only on measured value and evidence. This design closes the low-level architectural specification, not the implementation or validation backlog.
