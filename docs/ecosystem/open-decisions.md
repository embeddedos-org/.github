# Open decisions

Package: EoS v10.2.1 Unified Ecosystem Architecture (adoption edition), 2026-12-15.
Owner: EmbeddedOS (EoS) Research Foundation. Status: **Proposed**.

This file lists decisions that the architecture and the ADRs in
[`decisions/`](../../decisions/README.md) depend on but deliberately do **not**
make. Each entry gives the question, the options, the current evidence, a
recommendation only where a direct source check (2026-12-15) or the Phase 1 audit gives one,
who decides, and which backlog items and ADRs it blocks. Terms are defined in the
[glossary](glossary.md).

Until a named owner exists for a repository (OD-7), "who decides" means the
maintainers of the listed repositories, acting through a reviewed pull request or an
issue in the named repository. Each decision is recorded as an issue in the relevant
repository and, when closed, in an ADR or a ratification record.

## Summary

| ID | Question | Recommendation given? | Blocks |
| --- | --- | --- | --- |
| [OD-1](#od-1-single-organisation-inventory-authority) | Which file is the single organisation inventory? | Yes (audit) | EI01, EI02, ADR-203, ADR-210 |
| [OD-2](#od-2-eai-edge-pin-authority) | Which eai-edge pin is authoritative, v0.1.0 or v3.0.0? | Mechanism only | EI01, EI08, ADR-203 |
| [OD-3](#od-3-web-lab-path) | Which path hosts the Web Lab? | Yes (not `/cad/`) | EB:B10, ADR-204 |
| [OD-4](#od-4-cross-project-contract-and-schema-home) | Where do cross-project contracts and schemas live? | Constraint only | EI02, ADR-203 |
| [OD-5](#od-5-efab-toolkit-relocation) | Where does the legacy efab toolkit go? | Constraint only | EI01, ADR-203, ADR-206 |
| [OD-6](#od-6-first-physical-mcu-gateway-sensor-and-envirosense-board) | Which MCU, gateway, sensor and board does EnviroSense use first? | No | EI08, EI09, EI10, ES05–ES07, G1, ADR-209 |
| [OD-7](#od-7-named-owners-backups-and-release-reviewer) | Who are the owners, backups and release reviewer per repository? | Exit rule only | Every G0 exit, EI12, EI15, all ADR ratifications, ADR-210 |
| [OD-8](#od-8-developer-stack-versus-devkit) | Does `developer-stack` replace the planned `devkit` profile? | No | EI08, EI11a, ADR-203, ADR-204 |
| [OD-9](#od-9-durable-workflow-owner-on-the-gateway) | Does eFlow or a new owner run durable gateway workflows? | No | EI09, EI14, EI19, ADR-207 |
| [OD-10](#od-10-priority-of-the-eosim-hil-evidence-item) | Should EB:B11 (EoSim simulation and HIL evidence) become P0, since P0 item EI08 depends on it? | No | EI08, EB:B11 |
| [OD-11](#od-11-owner-of-the-release-signing-policy) | Does `.github` release rules or eSec own the release-signing policy? | No | EI10, EI27, EB:B13, ADR-205 |
| [OD-12](#od-12-two-portals-or-one) | Does embeddedos-org.github.io stay a separate generated portal or merge into the website? | No | EI11b, EB:B06, EI29, EI30 |
| [OD-13](#od-13-agent-runtime-role-boundary) | Which repository owns the agent runtime, workflow engine, crews, scheduler and connectors? | No | EI20, EI37, EI38, EC14 |
| [OD-14](#od-14-local-apps-identity-and-security-modules-in-domain-packages-and-optional-applications) | May domain packages and optional applications keep their own operator apps, identity and local security modules? | No | EI21, EI30, EI31, EI32 |
| [OD-15](#od-15-owner-of-interconnect-and-register-descriptions) | Does the hardware repository or epu/eFPGA own interconnect and register descriptions? | No | EI34, EI40, EC04 |
| [OD-16](#od-16-owner-of-test-orchestration) | Does EoSim, ebuild or the hardware repository own test orchestration? | No | EI04, EI22, EB:B05 |

## OD-1: Single organisation inventory authority

**Question.** Which file is the one authoritative list of organisation repositories,
from which every other list is generated?

**Options.**

| Option | Notes |
| --- | --- |
| A. `.github` `governance/repositories.json` | Already the governance home. Needs reconciliation to all 33 repositories and an owner field. |
| B. embeddedos-stack `ecosystem.json` (via `discover.mjs`) | Already drives composer tooling. Covers 29 repositories. |

**Evidence.** On 2026-12-15 `gh repo list embeddedos-org` returns 33 repositories
(32 public, 1 private). Three inventories compete and none of them is in
embeddedos-org: the hand-written embeddedos-org README; `.github`
`governance/repositories.json` with 26 entries, the stale name eosllm and no owner
field (GH-02); and embeddedos-stack `ecosystem.json` with 29 entries.

**Recommendation.** The Phase 1 audit recommends option A, after the GH-02 fix
reconciles it to all 33 repositories (rename eosllm to eLLM; add eBooks, eFPGA, epu,
eLLM, eSyncBridge-Agents and the three tooling repositories with a scope flag) and
adds an owner field. The other inventory is then derived or validated against it, and
a `scheduled.yml` job compares it with `gh repo list`.

**Who decides.** Maintainers of `.github` and embeddedos-stack.

**Blocks.** EI01 (repository and stack identity), EI02 (contract index and
namespaced IDs), ADR-203 verification (inventory drift check), ADR-210 (owner field).

## OD-2: eai-edge pin authority

**Question.** Which version of the eai-edge stack is the reference: v0.1.0 or v3.0.0?

**Options.**

| Option | Notes |
| --- | --- |
| A. v0.1.0, as pinned in `manifests/eai-edge.yml` | Matches the published stack catalogue entry. |
| B. v3.0.0, as defaulted in `superproject/eai-edge/CMakeLists.txt` | What the quickstart fetches today. |

**Evidence.** Both tags exist. The CMake comment claims the two pins match; they do
not. No CI job builds the superproject, the structural smoke test is wired only as a
CTest target that nothing collects, and no smoke result is recorded anywhere. eai-edge
combines eNI, eIPC and eAI.

**Recommendation.** The plan gives no preference for a version. It does give the
mechanism: whichever is chosen, the other value is generated from it (for example the
CMake `EFAB_PIN_*` defaults derived from the manifest) and a CI job checks agreement
and builds and smoke-tests the superproject.

**Who decides.** Maintainers of embeddedos-stack, with eAI, eIPC and eNI maintainers.

**Blocks.** EI01, EI08 (reference profile), ADR-203 verification (pin agreement),
contract EC08.

## OD-3: Web Lab path

**Question.** Under which path on `www.embeddedos.org` does the proposed EoStudio Web
Lab live?

**Options.**

| Option | Notes |
| --- | --- |
| A. `/cad/` (eBuild v2 source proposal) | Already in use. |
| B. `/eostudio/lab/` (proposal) | Unused. |
| C. Another unused path | To be named by the www maintainers. |

**Evidence.** `/cad/` already serves static KiCad files for the board catalogue, all
rights reserved, and `tests/unit/eos-boards.test.tsx` requires them. The current
site headers would need changes (content security policy and WASM MIME type) before
a WASM worker build could run there. The Web Lab itself does
not exist, and EoStudio's project creation path currently fails (EOSTUDIO-05). The
www site CI needs repair first (WWW-1).

**Recommendation.** Use a path other than `/cad/`; this edition proposes
`/eostudio/lab/`. The route carries its own content security policy and WASM MIME
type and loads no analytics tag.

**Who decides.** Maintainers of `www.embeddedos.org` and EoStudio.

**Blocks.** EB:B10 (EoStudio PhysicalAI-CAD web launch), contract EC13, ADR-204
(web entry to both journeys).

## OD-4: Cross-project contract and schema home

**Question.** Which repository hosts cross-project contract definitions, shared
schemas and conformance vectors?

**Options.**

| Option | Notes |
| --- | --- |
| A. `embeddedos-stack/schemas` | Exists; already holds `component-v1.md`. No new repository. |
| B. A future specifications repository | Does not exist. `eos-specs` does not exist. Allowed only after the new-repository criteria are met. |

**Evidence.** Partial homes exist: eos `docs/adr`, schemas in
ePhysicalAI-PCB-Hardware-Designs, `eos/schemas` (duplicated in ebuild), eBoot
`configs/*.schema.yaml`, eIPC `protocol/*.go`, eAI `manifest.h` and
`embeddedos-stack/schemas/component-v1.md`. The new-repository criteria are a stable
interface, identified users, an owner and backup, an independent release cadence,
clear rights and funded maintenance.

**Recommendation.** None on the final home. Constraint: no new repository until the
criteria are met. Interim, per ADR-203: eIPC is the authority for runtime framing.
The contract index is published in embeddedos-org/.github docs/ecosystem/contracts/ until open decision OD-4 names a permanent home. Domain schemas stay with their owners in
either option. If a specifications repository is ever created, the org ADR register
moves there by a supersession note.

**Who decides.** Maintainers of embeddedos-stack and `.github`, with the domain
schema owners (ePhysicalAI-PCB-Hardware-Designs, eBoot, eIPC, eAI, eos).

**Blocks.** EI02, the `authority` column of the contract index (notably EC10 and
EC17), ADR-203 clause 4.

## OD-5: efab toolkit relocation

**Question.** Where should the legacy `efab` PCB toolkit (BOM, DRC, Gerber) that
ships in embeddedos-stack live?

**Options.**

| Option | Notes |
| --- | --- |
| A. Stay in embeddedos-stack, labelled advisory | No move; the composer keeps non-composition code. |
| B. Move to ePhysicalAI-PCB-Hardware-Designs | The hardware repository owns CAD engines under ADR-206. |
| C. Retire it | Only if no consumer depends on it. |

**Evidence.** The composer description says it contains no product implementation,
but it ships `efab/{bom,drc,gerber}.py`. The DRC docstring claims checks that three
rules never perform (ES-04). The pin format `efab.embeddedos.org/v1` and the
`EFAB_PIN_*` variables are declared stable and are separate from the toolkit.

**Recommendation.** None on the destination. Constraints from this edition: efab output is
advisory only and never V0–V4 evidence; the stable pin format is kept regardless; the
ES-04 docstring is corrected.

**Who decides.** Maintainers of embeddedos-stack and ePhysicalAI-PCB-Hardware-Designs.

**Blocks.** EI01 (efab placement), ADR-203 clause 6, ADR-206 clause 4.

## OD-6: First physical MCU, gateway, sensor and EnviroSense board

**Question.** Which physical MCU board, gateway, sensor and EnviroSense board does
the reference product use first?

**Options.**

| Option | Notes |
| --- | --- |
| A. Infineon KIT_PSE84_AI or KIT_PSE84_EVAL (source proposal) | No repository supports them; needs a new ModusToolbox adapter and board profile; availability unverified. |
| B. A board with existing EoS support | To be chosen from G0 risk, owner and SDK data. |
| C. EnviroSense board based on an existing hardware product (for example `industrial_sensors` or `civic_sensing`) or a new inventory entry | EnviroSense is not in the hardware inventory today. |

**Evidence.** No repository has KIT_PSE84 support; the closest is an EoSim `psoc6`
model of a different family. Upstream Zephyr support for that part was not checked.
Only the ESP32 scheduler has run on hardware in any EoS repository. The gateway Linux
image recipes were not inspected.

**Recommendation.** None. The source requires that the choice use G0 risk, owner and
SDK data, and that a different vendor board is not chosen merely because it appears in
a catalogue.

**Who decides.** At G0, maintainers of ePhysicalAI-PCB-Hardware-Designs, eos, eBoot,
eFirmware, EoSim and ebuild.

**Blocks.** EI08, EI09, EI10, increments ES05–ES07, gate G1 (board bring-up),
ADR-209 clause 7.

## OD-7: Named owners, backups and release reviewer

**Question.** Who is the primary owner, backup owner and independent release
reviewer for each repository?

**Options.** Per repository: a named primary and backup maintainer, recorded in
CODEOWNERS and in the inventory owner field (OD-1); one person may cover several roles
as long as approval and signing segregation is real.

**Evidence.** 11 of the 30 audited repositories (14 of 33 including org tooling) have
no CODEOWNERS file on their default branch, checked 2026-12-15; they include
embeddedos-stack and eSec. The backlog has no owners or backups (`backup_owner: null` means "TBD at G0").
eos ADR-019 cites an "Architecture Council" that no published governance file
defines.

**Recommendation.** The plan gives an exit rule, not names: G0 exit for a profile
requires at least two CODEOWNERS for each repository in that profile and a release
reviewer who is not the change author. Names are never invented in design documents.

**Who decides.** The EmbeddedOS (EoS) Research Foundation governance with each
repository's current maintainers.

**Blocks.** Every G0 exit; EI12 (maintenance ledger); EI15 (security track needs an
owner per component); deciders of every ADR in the register; ADR-210 clause 5.

## OD-8: developer-stack versus devkit

**Question.** Does the v10.2 `developer-stack` profile replace the planned `devkit`
profile, or does the design use `devkit`?

**Options.**

| Option | Notes |
| --- | --- |
| A. Use the planned `devkit` (v0.4) profile | Already in `roadmap.md` and the www stack data. |
| B. `developer-stack` replaces `devkit` everywhere | Requires edits to `roadmap.md`, `stack-data.ts` and portal pages. |

**Evidence.** The embeddedos-stack roadmap lists six recipes: eai-edge (shipped),
embedded-core, smart-edge, devkit, appsuite and full-system. The v10.2 draft
introduced `developer-stack` (ebuild, EoStudio, EoSim and adapters) without saying
whether it replaces `devkit`.

**Recommendation.** None. Whichever is chosen is used everywhere.

**Who decides.** Maintainers of embeddedos-stack, with ebuild, EoStudio, EoSim,
embeddedos-org.github.io and `www.embeddedos.org`.

**Blocks.** EI08 (profile IDs in the example product file), EI11a (what the
standalone pilot installs), ADR-203, ADR-204.

## OD-9: Durable workflow owner on the gateway

**Question.** Who owns durable workflow execution on the gateway: eFlow, or a new
owner?

**Options.**

| Option | Notes |
| --- | --- |
| A. eFlow extends from host authoring to durable gateway tasks | Keeps one workflow owner. |
| B. A different owner for the gateway workflow unit (for example an eos service) | Keeps eFlow as an authoring and code-generation tool. No new repository unless the new-repository criteria are met. |

**Evidence.** eFlow is v0.1.0 host-only dataflow authoring (schema, validator, host
simulator) with one read-only MCP tool. Durable tasks, target code generation and its
own MCP adapter are planned. Generated device code is a Z0 artifact; gateway durable
workflow is a new capability with no owner. Task storage and outbox in eDB are also
planned, not implemented. The eFlow repository records a standing constraint that
eFlow must not grow its own scheduler or IPC ("no second runtime": `AGENTS.md` and
`docs/review-note-2026-10-07.md`), which matches option B; the capability register
(I14, K09, J10, G11, AO02) assumes option A.

**Recommendation.** None.

**Who decides.** Maintainers of eFlow, eos, eSec and eDB.

**Blocks.** EI09 (runtime events and context), EI14 (agent containment), EI19
(apid to workflow to policy to deviced path), ADR-207 clause 3.

## OD-10: Priority of the EoSim HIL evidence item

**Question.** EI08 (reference EnviroSense profile, P0) depends on EB:B11 (EoSim
simulation and HIL evidence, P1). Should EB:B11 be raised to P0, or should EI08 drop
or narrow that dependency?

**Options.**

| Option | Notes |
| --- | --- |
| A. Raise EB:B11 to P0 | Keeps the dependency; EoSim HIL evidence becomes critical path. |
| B. Narrow EI08 to depend only on the minimum virtual boot result (EI04, EI22) | Keeps full HIL later, as SEQ-01 already proposes. |

**Evidence.** The priority inversion is present in the v10.2 backlog and is carried
unchanged into this edition (backlog items EI08 and EB:B11).

**Recommendation.** None.

**Who decides.** Maintainers of EoSim, ebuild and embeddedos-stack.

**Blocks.** EI08 sequencing; EB:B11 scheduling.

## OD-11: Owner of the release-signing policy

**Question.** ADR-205 decision 1 puts the release signer under `.github` release rules,
while end-to-end flow stage 7 and its authority table named eSec as the owner of the
signing policy. Which repository owns the policy that the release signer follows?

**Options.**

| Option | Notes |
| --- | --- |
| A. `.github` release rules | Matches ADR-205 as drafted and the shared `release.yml` workflows `.github` already hosts. |
| B. eSec | Matches the flow chapter and eSec's security-policy role; eSec would join the ADR-205 ratifiers. |
| C. Split | eSec owns the policy text; `.github` owns the reusable workflow that enforces it. |

**Evidence.** The two statements disagree in this package (ADR-205 decision 1 versus
end-to-end flow stage 7, as drafted on 2026-12-15); the eSec repository architecture
documents recorded the conflict.

**Recommendation.** None.

**Who decides.** Maintainers of `.github`, eSec and embeddedos-stack.

**Blocks.** ADR-205 ratification; EI10; EI27; EB:B13.

## OD-12: Two portals or one

**Question.** architecture.md section 7 and flow stage 1 keep embeddedos-org.github.io
as one of two generated portals. `docs/merge-proposal.md` in that repository proposes
porting its unique content to `www.embeddedos.org` and redirecting or archiving it. Which
does the organisation adopt?

**Options.**

| Option | Notes |
| --- | --- |
| A. Keep two portals | Both are generated from embeddedos-stack and the hardware repository; duplicated content is merged. |
| B. Merge into the website | One portal; embeddedos-org.github.io redirects and is archived after its content moves. |

**Evidence.** The merge proposal is marked PROPOSAL in embeddedos-org.github.io; the
design keeps both portals (architecture.md section 7). The embeddedos-org repository is
also described as pending merge or retirement.

**Recommendation.** None.

**Who decides.** Maintainers of embeddedos-org.github.io, `www.embeddedos.org` and
embeddedos-org.

**Blocks.** EI11b; EB:B06; the portal rows of EI29 and EI30.

## OD-13: Agent runtime role boundary

**Question.** eVera, eFlow and eSyncBridge-Agents each implement parts of an agent
runtime (planner, crews or workflows, scheduler, tools and connectors), and eOffice and
EoStudio carry their own agent layers. The component catalog gives "Agent/MCP" to
eVera/eFlow and "Durable workflow" to eFlow, but no document draws the line between
them. Which repository owns which part?

**Options.**

| Option | Notes |
| --- | --- |
| A. eFlow owns runtime and durable workflow | eVera becomes the assistant surface; eSyncBridge-Agents keeps connectors only; eOffice and EoStudio call eFlow. |
| B. eVera owns the agent runtime | eFlow keeps durable workflow only; eSyncBridge-Agents keeps connectors only. |
| C. Separate runtimes behind EC14 | Each keeps its runtime; EC14 defines the shared context and tool contract and the flow matrix covers each. |

**Evidence.** Repository architecture documents for eVera, eFlow, eSyncBridge-Agents,
eOffice and EoStudio (second pass, 2026-12-16) each describe an agent runtime with its
own scheduler or crew model.

**Recommendation.** None.

**Who decides.** Maintainers of eVera, eFlow, eSyncBridge-Agents and `.github`.

**Blocks.** EI20 agent-code move; the agent-runtime rows of EI37 and EI38; EC14 producers.

## OD-14: Local apps, identity and security modules in domain packages and optional applications

**Question.** eos-health and eos-aero ship their own web, desktop or mobile operator
apps with their own identity; eBrowser and EoStudio keep local TLS, crypto, secret-store,
permission or identity modules; eApps holds Firebase-backed service apps. EI21 and
ADR-207 decision 8 move identity to eSec and storage to eDB for eOffice, but say nothing
about domain packages or other optional applications. Which rule applies?

**Options.**

| Option | Notes |
| --- | --- |
| A. Same rule as eOffice | Identity to eSec, storage to eDB, AI to eAI for every optional application and domain package. |
| B. Allowed outside every profile | Local modules may stay while the component is outside every qualified profile; moving is an admission condition. |
| C. Case by case | Each repository records an ADR; the design lists the approved exceptions. |

**Evidence.** Repository architecture documents for eos-health, eos-aero, eBrowser,
EoStudio and eApps (second pass, 2026-12-16).

**Recommendation.** None.

**Who decides.** Maintainers of eSec, eApps, eos-health, eos-aero and `.github`.

**Blocks.** The domain and application rows of EI21, EI30, EI31 and EI32.

## OD-15: Owner of interconnect and register descriptions

**Question.** The component catalog gives "Interconnect/clock/reset/DMA" (and register
HW05) to ePhysicalAI-PCB-Hardware-Designs with eos, while diagram 09 and the hardware
engineering reference (section 11 annex update) place interconnect, registers and RTL
with epu and eFPGA. Who produces the register and interconnect descriptions that EC04
needs?

**Options.**

| Option | Notes |
| --- | --- |
| A. Hardware repository | Board-level and SoC-level register descriptions live with the board records. |
| B. epu and eFPGA | Silicon and fabric owners describe their own registers and interconnect; the hardware repository consumes them. |
| C. Split by level | On-chip descriptions from epu/eFPGA (or vendor), board-level wiring and IRQ/DMA routing from the hardware repository. |

**Evidence.** baseline/component-catalog.md, diagrams/09-storage-and-silicon.mmd and
baseline/hardware-engineering-reference.md section 11 disagree; recorded by the
ePhysicalAI-PCB-Hardware-Designs architecture documents (second pass, 2026-12-16).

**Recommendation.** None.

**Who decides.** Maintainers of ePhysicalAI-PCB-Hardware-Designs, epu, eFPGA and eos.

**Blocks.** EC04 producers; EI34; EI40.

## OD-16: Owner of test orchestration

**Question.** Register entries F07 and L11 name one owner for test orchestration,
end-to-end flow stage 5 another, and the hardware engineering reference a third. Which
repository orchestrates simulation, HIL and bench test runs and owns their result
records?

**Options.**

| Option | Notes |
| --- | --- |
| A. EoSim | EoSim runs simulation and HIL and emits typed evidence; ebuild only requests runs. |
| B. ebuild | ebuild orchestrates all test tasks through adapters; EoSim is one executor. |
| C. Split by lane | ebuild for build-time tests, EoSim for simulation and HIL, the hardware repository for bench fixtures. |

**Evidence.** baseline/capability-register.md (F07, L11), end-to-end-flow.md stage 5 and
baseline/hardware-engineering-reference.md; recorded by the EoSim architecture documents
(second pass, 2026-12-16).

**Recommendation.** None.

**Who decides.** Maintainers of EoSim, ebuild and ePhysicalAI-PCB-Hardware-Designs.

**Blocks.** EI04 result ownership; EI22; EB:B05.

## Already decided, not open

These were open in v10.2 and are closed for this package.

| Item | Decision | Source |
| --- | --- | --- |
| Composer identity | `embeddedos-stack` (public, default branch `master`; formerly eFab) | `gh repo view`, 2026-12-15 |
| eVera status | Active; the optional local-first agent user interface at L8, under normal profile and security rules | User decision, 2026-12-15 |
| Organisation ADR register home | `embeddedos-org/.github` `decisions/` (proposed with this package; in force when merged) | [decisions/README.md](../../decisions/README.md) |
| eLLM backend for eAI text | eLLM is the planned first implementation, as eAI's own design already states; whether `EAI_LLAMA_CPP` stays as a fallback is recorded in the EC11 adapter item | Direct source check of eAI default branch on 2026-12-15 |
