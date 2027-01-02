# Design-flow traceability: repositories to the v10.2.1 design

- Author: EmbeddedOS (EoS) Research Foundation
- Date: 2026-12-16
- Status: **Proposed.** Index of the per-repository traceability tables required by
  [architecture-template.md](architecture-template.md) rules 8 and 9.

Each repository's `docs/architecture/README.md` has a "Design-flow traceability" section.
It maps the repository to the [component catalog](baseline/component-catalog.md), the
[capability register](baseline/capability-register.md), the baseline
[flow matrix](baseline/flow-matrix.csv) (flows F01 to F34), the ecosystem diagrams
(`diagrams/00` to `09`, `baseline/diagrams/01` to `08`), the
[end-to-end flow](end-to-end-flow.md) stages and the contracts. Every row says
implemented, partial, not implemented or not applicable and cites a repository path or
a reason. Each set also has a subsystem coverage table (rule 9). This file indexes those
tables and records what tracing all repositories together showed about the design
itself. The repository tables are the source; this file does not repeat their rows.

## How the tables were produced

On 2026-12-16 one agent per repository read the code at the commit named in the set
and wrote the tables. A separate reviewer then rebuilt the subsystem list from
`git ls-files`, checked at least 25 claims and at least 12 traceability rows against the
code and the design files, and corrected what was wrong. The reviewer also applied the
private-advisory rule (EI15), ran markdownlint and parsed every Mermaid block. The
tables are proposals until each repository's pull request merges.

```mermaid
flowchart LR
  CAT["Component catalog (30 clusters)"] --> T["Repository traceability table (rule 8)"]
  REG["Capability register (292 entries)"] --> T
  FM["Flow matrix (F01 to F34)"] --> T
  DG["Ecosystem diagrams 00 to 09"] --> T
  ST["End-to-end stages 1 to 12"] --> T
  EC["Contracts EC01 to EC19"] --> T
  CODE["Repository code at a recorded commit"] --> T
  T --> GAPS["Repository gaps: checklist issues"]
  T --> PKG["Design gaps: EI36 to EI40, OD-13 to OD-16"]
```

## Repository index

"Subsystems" is the number of top-level subsystems the independent reviewer found in
the repository; each set describes all of them. Lines are the size of the
eight-file set before and after the second pass. The catalog clusters shown here are
the ones the repository's own table names (at most six are shown). "Design gaps" is the
number of verified gaps whose fix belongs in this design package; "repository gaps" are
filed on the repository's architecture-gap checklist.

| Repository | Catalog clusters named in its table | Subsystems | Set size (lines) | Design gaps | Repository gaps | Pull request |
| --- | --- | --- | --- | --- | --- | --- |
| .github | Build/SDK/CI; Service family F developer infrastructure; Specifications/composer (interim contract index home); Support/retirement; All other clusters | 16 | 865 to 1477 | 5 | 2 | [.github#65](https://github.com/embeddedos-org/.github/pull/65) |
| eAI | Model management; Accelerator worker; Fusion/world model; Agent/MCP; Media/graphics/audio; Context fabric | 24 | 892 to 1538 | 7 | 2 | [eAI#206](https://github.com/embeddedos-org/eAI/pull/206) |
| eApps | Operator UX (gateway UI/eApps); Specifications/composer; Build/SDK/CI; Enterprise; Domain packages; Media/graphics/audio; Model management; Agent/MCP | 36 | 809 to 1789 | 10 | 4 | [eApps#107](https://github.com/embeddedos-org/eApps/pull/107) |
| eBooks | Build/SDK/CI (ebuild/.github/EoStudio); Specifications/composer; Documentation/education content | 4 | 544 to 753 | 4 | 0 | [eBooks#3](https://github.com/embeddedos-org/eBooks/pull/3) |
| eBoot | Boot ROM/root/bootloader; Firmware/OTA/flashing; BSP/HAL; Board, memory, storage; Trust/key/identity/policy; Build/SDK/CI | 20 | 944 to 1627 | 5 | 5 | [eBoot#281](https://github.com/embeddedos-org/eBoot/pull/281) |
| eBrowser | Operator UX (gateway UI/eApps); Trust/key/identity/policy (eSec); eNet/link/time/discovery (eos/net, eNet); Media/graphics/audio; Build/SDK/CI (ebuild/.github/EoStudio); Specifications/composer (embeddedos-stack) | 35 | 767 to 1489 | 5 | 4 | [eBrowser#125](https://github.com/embeddedos-org/eBrowser/pull/125) |
| ebuild | Build/SDK/CI; Simulation/HIL; Firmware/OTA/flashing; Board, memory, storage; Model management; Specifications/composer | 33 | 1040 to 1991 | 7 | 2 | [ebuild#599](https://github.com/embeddedos-org/ebuild/pull/599) |
| eDB | Events and state; Context fabric; Service family D storage; Service family E observability adapters; Service family J AI context; Durable workflow task storage (OD-9) | 18 | 924 to 1688 | 6 | 3 | [eDB#438](https://github.com/embeddedos-org/eDB/pull/438) |
| eFirmware | Firmware/OTA/flashing; Model management; Board, memory, storage; Boot ROM/root/bootloader; Build/SDK/CI | 17 | 874 to 1470 | 5 | 2 | [eFirmware#27](https://github.com/embeddedos-org/eFirmware/pull/27) |
| eFlow | Durable workflow; Agent/MCP; Context fabric; Build/SDK/CI; Dataflow authoring/validation/host simulation/device codegen | 13 | 831 to 1319 | 4 | 1 | [eFlow#33](https://github.com/embeddedos-org/eFlow/pull/33) |
| eFPGA | Silicon/RTL/IP/analog/PDK; Build/SDK/CI; Simulation/HIL; Accelerator worker; BSP/HAL, Drivers; Interconnect/clock/reset/DMA | 22 | 829 to 1554 | 6 | 3 | [eFPGA#5](https://github.com/embeddedos-org/eFPGA/pull/5) |
| eIPC | eIPC and broker; Trust/key/identity/policy (eSec); Observability; Accelerator worker (eAI); Build/SDK/CI bindings; Events and state; OS/runtime/libs | 16 | 939 to 1655 | 4 | 5 | [eIPC#105](https://github.com/embeddedos-org/eIPC/pull/105) |
| eLLM | Model management (eAI/eFirmware); Accelerator worker (eAI delegates); Agent/MCP (eVera/eFlow); OS/runtime/libs; Context fabric (eDB/eSec/eFlow); Build/SDK/CI (ebuild/.github/EoStudio) | 25 | 881 to 1511 | 4 | 4 | [eLLM#69](https://github.com/embeddedos-org/eLLM/pull/69) |
| embeddedos-org | Specifications/composer; Build/SDK/CI; Operator UX; Portals/documentation/discovery | 19 | 829 to 1809 | 7 | 3 | [embeddedos-org#30](https://github.com/embeddedos-org/embeddedos-org/pull/30) |
| embeddedos-org.github.io | Specifications/composer; Simulation/HIL; Board, memory, storage; Support/retirement; Build/SDK/CI; Other 25 clusters | 25 | 1083 to 1987 | 3 | 3 | [embeddedos-org.github.io#181](https://github.com/embeddedos-org/embeddedos-org.github.io/pull/181) |
| embeddedos-stack | Specifications/composer; Support/retirement; Build/SDK/CI; Board, memory, storage; Simulation/HIL | 19 | 949 to 1512 | 5 | 2 | [embeddedos-stack#75](https://github.com/embeddedos-org/embeddedos-stack/pull/75) |
| eNet | eNet/link/time/discovery; eIPC and broker; Agent/MCP | 13 | 628 to 1141 | 6 | 6 | [eNet#41](https://github.com/embeddedos-org/eNet/pull/41) |
| eNI | Protection/control; Drivers; BSP/HAL; eIPC and broker; Model management; Accelerator worker | 39 | 915 to 1770 | 2 | 5 | [eNI#138](https://github.com/embeddedos-org/eNI/pull/138) |
| eOffice | Enterprise (eSyncBridge-Agents/eOffice); Agent/MCP (eVera/eFlow); Context fabric (eDB/eSec/eFlow); Trust/key/identity/policy (eSec); Events and state / storage (eos-eventd/eDB); Model management (eAI) | 44 | 876 to 1577 | 4 | 7 | [eOffice#151](https://github.com/embeddedos-org/eOffice/pull/151) |
| eos | Interconnect/clock/reset/DMA; Board, memory, storage; BSP/HAL; Drivers; OS/runtime/libs; Protection/control | 49 | 986 to 1810 | 4 | 5 | [eos#659](https://github.com/embeddedos-org/eos/pull/659) |
| eos-aero | Domain packages; Operator UX; Fusion/world model; Model management / Accelerator worker; Protection/control, BSP/HAL, Drivers; Board, memory, storage | 19 | 806 to 1420 | 3 | 4 | [eos-aero#43](https://github.com/embeddedos-org/eos-aero/pull/43) |
| eos-health | Domain packages; Firmware/OTA/flashing; Board, memory, storage; Protection/control; Fusion/world model; Model management | 40 | 967 to 1748 | 4 | 4 | [eos-health#119](https://github.com/embeddedos-org/eos-health/pull/119) |
| EoSim | Simulation/HIL; Build/SDK/CI; Service family F developer infrastructure; Service family L hardware | 32 | 1045 to 1869 | 6 | 4 | [EoSim#194](https://github.com/embeddedos-org/EoSim/pull/194) |
| EoStudio | Build/SDK/CI; Simulation/HIL; Enterprise; Agent/MCP; BSP/HAL; Media/graphics/audio | 37 | 863 to 1647 | 6 | 2 | [EoStudio#155](https://github.com/embeddedos-org/EoStudio/pull/155) |
| ePhysicalAI-PCB-Hardware-Designs | Silicon/RTL/IP/analog/PDK; Interconnect/clock/reset/DMA; Board, memory, storage; Simulation/HIL; Domain packages; Service family L hardware | 26 | 953 to 1653 | 6 | 0 | [ePhysicalAI-PCB-Hardware-Designs#155](https://github.com/embeddedos-org/ePhysicalAI-PCB-Hardware-Designs/pull/155) |
| epu | Silicon/RTL/IP/analog/PDK (epu RTL/IP); Interconnect/clock/reset/DMA; Family L hardware | 19 | 729 to 1224 | 5 | 1 | [epu#6](https://github.com/embeddedos-org/epu/pull/6) |
| eSec | Trust/key/identity/policy; Observability; Context fabric; Agent/MCP; Build/SDK/CI; Service families C security / E observability adapters | 9 | 663 to 1228 | 4 | 2 | [eSec#26](https://github.com/embeddedos-org/eSec/pull/26) |
| eSyncBridge-Agents | Enterprise; Agent/MCP; Durable workflow; Context fabric; Build/SDK/CI; Operator UX | 22 | 909 to 1601 | 4 | 3 | [eSyncBridge-Agents#11](https://github.com/embeddedos-org/eSyncBridge-Agents/pull/11) |
| eVera | Agent/MCP (eVera/eFlow); Durable workflow (eFlow); Context fabric (eDB/eSec/eFlow); Enterprise (eSyncBridge-Agents/eOffice); Model management and accelerator worker (eAI); Operator UX (gateway UI/eApps) | 38 | 898 to 1704 | 6 | 4 | [eVera#188](https://github.com/embeddedos-org/eVera/pull/188) |
| `www.embeddedos.org` | Specifications/composer (embeddedos-stack); Build/SDK/CI; No cluster for portals, docs or discovery | 23 | 789 to 1570 | 1 | 6 | [www.embeddedos.org#167](https://github.com/embeddedos-org/www.embeddedos.org/pull/167) |

## What tracing every repository showed about the design

| Finding | Evidence (repository tables) | Tracked by |
| --- | --- | --- |
| Capability register entries are allocated to nothing. Before this pass only 2 of the 292 register IDs (H11 and V1029, both in EI31) appeared in the backlog, and register owner columns disagree with the catalog and diagrams in several places. | Register rows in every set; a search of the backlog for the 292 register IDs | EI36 |
| The flow matrix does not cover engineering-plane, application and companion-device flows, and "local IPC" names no binding. | DATA-FLOW flow-matrix sections of EoSim, ebuild, `.github`, eVera, eBrowser, eOffice, eos-health, epu, eFPGA, eIPC | EI37 |
| Repositories and subsystems with no catalog home: portals, documentation and education, optional applications, local LLM serving, the neural interface, hosted surfaces and several engineering subsystems. | Catalog rows of eBooks, eBrowser, eLLM, eNI, `www.embeddedos.org`, embeddedos-org.github.io, embeddedos-org; coverage tables of most sets | EI38 |
| No CI lane runs the forbidden-flow (F28 to F34) negative tests, and the AI worker flows have no acceptance tests. | SECURITY-ARCHITECTURE forbidden-flow sections of eAI, eLLM, eIPC, eApps | EI39 |
| Silicon and fabric work has no lane in the build DAG and no bitstream contract. | EXECUTION-FLOW of epu and eFPGA | EI40 |
| Contracts missing from the index for interfaces the code already produces or consumes. | DATA-FLOW of eSec, eBoot, ebuild, eFirmware, eIPC, eDB, eAI, eSyncBridge-Agents, EoStudio and others | EI29 (acceptance extended) |
| Zones missing for further components. | SECURITY-ARCHITECTURE of eBooks, EoStudio, eFirmware, EoSim, eFPGA, epu | EI30 (owners and acceptance extended) |
| The design contradicts itself on the agent runtime, on local identity and security modules in optional components, on interconnect and register ownership, and on test orchestration. | eVera, eFlow, eSyncBridge-Agents, eos-health, eos-aero, eBrowser, ePhysicalAI-PCB-Hardware-Designs, EoSim | [OD-13 to OD-16](open-decisions.md) |

Smaller corrections made directly in this package on 2026-12-16: the adoption map's
"Backlog items owned" column is now derived from each item's `owner_repo`; EI28, EI30,
EI34, EI35 and EI11a gain owners; EI01, EI15, EI18, EI20, EI21, EI23, EI27, EI29 and
EI32 gain acceptance criteria; EC05, EC10 and EC16 gain a consumer or producer; stage 11
names eDB for data migration; the stale "EC01-EC18" range now reads EC01-EC19.

## Keeping the tables current

When a catalog row, register allocation, flow-matrix row or contract changes, the
owning repository updates its traceability table in the same pull request or opens an
issue under its adoption issue. The template review checklist requires it.

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| The traceability tables live on the pull-request branches until each pull request merges; links to `docs/architecture/README.md` on default branches resolve only after that. | Pull requests listed above | EI17 |
| Status values in the tables were checked by a reviewer on a sample (at least 12 rows per repository), not row by row. | "How the tables were produced" above | untracked |
