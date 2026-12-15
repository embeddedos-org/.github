# Competitive landscape and benchmark plan

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).

Source: S01 Base_Competitors.rtf, plus S05/S10/S11 adoption options. This is a research backlog, not a claim of parity, certification, license compatibility, adoption or market superiority. Classify the candidate before comparison. Pin actual release, hardware, license and maintenance terms; review upstream docs at selection. Competitors may also be dependencies, partners or independent application references.

| Family | Source examples to retain | Capability to evaluate | EoS decision / gate |
| --- | --- | --- | --- |
| Small RTOS | Zephyr, FreeRTOS, Apache NuttX, RT-Thread, RIOT, ChibiOS, RTEMS, Tock, Embox, Apache Mynewt, Eclipse ThreadX, Contiki-NG, eCos, LiteOS | driver ecosystem, memory footprint, timing, scheduling, portability, power, networking, update | one Zephyr candidate first; FreeRTOS partner-specific; others compare G9/X |
| Embedded Rust/framework | Ariel OS, Hubris, RTIC, Embassy, Wasefire; Apache TVM micro runtime as ML, not RTOS | memory safety, task model, resource control, tooling, tensor runtime | selected research/adapter; do not conflate framework and kernel |
| Embedded Linux | Yocto/OpenEmbedded, Buildroot, OpenWrt/ImmortalWrt, Ubuntu Core, Debian, Alpine, Armbian, Raspberry Pi Linux, postmarketOS, OpenMandriva | BSP, package/update/recovery, small image, vendor support, reproducibility | Yocto appliance first; Buildroot alternate; distribution support checked by target |
| Real-time / hypervisors | PREEMPT_RT, Xen, Jailhouse, KVM, ACRN, Bao | measured latency, partitions, DMA, fault/boot lifecycle | research until exact configured product requires it; not universal isolation proof |
| Automotive ecosystem | AAOS/AOSP, AGL, Eclipse SDV, OpenHarmony, KUKSA, Velocitas, iceoryx, Ankaios, uProtocol, Chariott, Zenoh, Cyclone DDS | vehicle data/UX, application isolation, lifecycle and middleware | reference adapter only; vehicle safety/IVI separate; G9 partner |
| Commercial automotive/high assurance | QNX, VxWorks, INTEGRITY, PikeOS, SAFERTOS, EB corbos Linux, NVIDIA DRIVE OS, AliOS, Arene, BMW OS, Huawei cockpit, Flyme Auto, MB.OS, Rivian, Tesla | mixed criticality, partner workflow, commercial support and licensing | market and design references, no assumption of open source/redistribution; G9 |
| General Linux | Ubuntu, Fedora, Arch, Mint, openSUSE, Gentoo, NixOS, Kali, Rocky/Alma, openEuler, Void, Slackware, plus Debian/Alpine | package/security, UX, development tools | engineering/host reference, not device critical path |
| BSD / independent OS | FreeBSD, OpenBSD, NetBSD, DragonFly, GhostBSD, MidnightBSD, OPNsense, TrueNAS; Haiku, ReactOS, Redox, MINIX 3, Hurd, illumos/OpenIndiana, Genode, Fuchsia, Plan 9, SerenityOS, FreeDOS, KolibriOS, HelenOS, Xous | design/driver/service isolation, UX, storage and network lessons | research only; no promise to port every OS |
| Mobile / UX | AOSP, LineageOS, GrapheneOS, /e/OS, Ubuntu Touch, postmarketOS, Plasma Mobile, Mobian, OpenHarmony | app sandbox, permissions, media, accessibility, transactional lifecycle | optional application profile; no mobile kernel fork |
| Security / trust | seL4, L4Re, Genode, Tock, OP-TEE, OpenTitan, CHERI research | capability isolation, formal assurance scope, trust root, DMA | study mechanisms and verify exact selected platform; no inherited proof |
| Robotics/industrial | ROS 2, Open Robotics, Zenoh, PX4, ArduPilot, OpenPLC, Machinekit, LinuxCNC | sensor/time/frame semantics, control/mission authority, lifecycle and faults | one robot/industrial adapter after core; independent flight/clinical gates |
| Lifecycle/cloud | Eclipse Mosquitto, hawkBit, Mender, Eclipse Kura, AWS IoT Core as reference, Ubuntu Core, Kubernetes | device registry, local messaging, staged update, desired state, offline, observability | select small local mechanisms first; cloud optional, no Kubernetes on critical path |
| AI/media | eAI vs LiteRT Micro, ONNX Runtime, llama.cpp, CMSIS-NN, vendor backend; GStreamer, PipeWire, V4L2/ALSA/DRM | tensor/stream semantics, resource admission, failure, task quality and latency | qualified one model/backend first; other optional capability clusters |
| Developer and EDA | Zephyr west, BitBake, CMake, GDB, Eclipse/VS Code, Renode/QEMU, ModelSim/Questa, Vivado, Cadence and open ASIC flow | reproducibility, cross-toolchain, HIL, RTL signoff, repair/maintainability | ebuild dispatch; actual test artifacts; EDA research distinct |

## Benchmark cards (fill per exact reference configuration)

| Test ID | Experiment | Metric and acceptance approach |
| --- | --- | --- |
| BENCH-01 | same board, boot and initialize required I/O | boot trace, time, verified profile, correct output startup, explicit errors |
| BENCH-02 | control loop under maximum documented concurrent load | missed deadlines, tail/jitter, response-time argument, ISR and shared-resource stress; compare same workload |
| BENCH-03 | memory, media, power | peak RAM/flash/VRAM, thermal/energy, queue bounds, storage write amplification and retention assumptions |
| BENCH-04 | network link and auth faults | bytes, latency/age/drop, reconnect, invalid credential/stale request rejection, dedupe |
| BENCH-05 | power cut during update + corrupted image | recovery outcome, time, state/data migration, explicit forbidden rollback |
| BENCH-06 | model execution | real reference vectors, task quality/uncertainty, peak memory, latency/energy, invalid/unsupported errors |
| BENCH-07 | developer workflow | independent rebuild, time to first operation, installation effort, test/report reproducibility |
| BENCH-08 | support/migration | maintenance hours, upstream dependency/EOL coverage, restore to spare, independent patch/restore |
| BENCH-09 | EPU versus MCU/DSP/NPU/FPGA | equivalent workload, accuracy, end-to-end latency, energy, resource/area, thermal, update and failure; silicon claims require actual silicon |
| BENCH-10 | isolated operator pilot | partner baseline, diagnosis and recovery success, repeat use, support effort; no fabricated satisfaction or market size |

Require hardware revision, software/build/model digests, source rights, temperature/load/fixture, test repetitions, raw logs and uncertainties, known limitations and accountable reviewer. Run negative tests and report non-runs; not a feature-checkmark contest. Source competitor descriptions may be stale or imprecise; verify specific versions/rights when evaluating, not by broad project brand.
