# ADR-207: Keep C/I/O/A domains, seven trust zones and local control authority

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/` |
| Ratifying repositories | eos (R), eSec (R, policy), eBoot (R, boot-handoff clause); eFirmware, eIPC, eNet, eAI, eLLM, eDB, eFlow, eVera, eNI, eSyncBridge-Agents, eBrowser, eOffice (reference) |
| Related | Baseline ADR-105, ADR-106, ADR-108, ADR-109, ADR-111; eos ADR-012, ADR-014; eBoot ADR-020, ADR-021, ADR-022; ADR-205, ADR-208; contracts EC09, EC10, EC11, EC14, EC15, EC17, EC18; open decision 9 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

The v10 baseline defined four operational domains (C control, I intelligence,
O coordination and data, A assurance and lifecycle), seven trust zones (Z0 device
controller and protection, Z1 trust and audit, Z2 restricted local services,
Z3 inference, agents and third-party code, Z4 maintenance, factory and repair,
Z5 engineering and CI, Z6 site, fleet and cloud administration) and the rule that the
device controller owns its outputs. The v10.2 ownership table described many runtime
roles as if they were implemented.

Current state, from the Phase 1 audit (2026-12-15) and direct source checks of the
named repositories' default branches on 2026-12-15:

- **Z1 has no implementation.** eSec (Experimental) holds design; crypto and security
  code lives in `eos/services/{crypto,security}` with stubbed RSA and ECC. The move to
  eSec is open in eSec issue 5 and has no move criteria yet. eSec has no CODEOWNERS.
- **Networking.** The socket API and MQTT codec live in `eos/net`; eNet holds design
  only. eos issue 268 and eos ADR-014 (lwIP) are prerequisites for MQTT.
- **Workflow.** eFlow is v0.1.0 host-only dataflow authoring (schema, validator, host
  simulator) with one read-only MCP tool. Durable tasks and target code generation
  are planned. Who owns gateway durable workflow is open decision 9.
- **Intelligence.** eAI (Experimental) contains field-protocol, agent, secure-boot,
  update, BCI and LLM-catalogue code that EI20 moves to their owners. Unsupported
  backends return stub success. eLLM is the planned text backend; the
  `eai_*` mapping is not done.
- **Data and apps.** eDB provides multi-model storage and a security audit log;
  events, outbox, tasks and provenance are planned. eOffice runs its own identity,
  storage and AI providers. eBrowser isolation is a requirement and is not
  implemented.
- **Gateway units.** The baseline lists thirteen `eos-*` gateway units without owners.
- **Boot handoff.** eBoot and eos define different boot-parameter records (different
  identifier, checksum and length), both labelled v1. eos declares the reader but does
  not implement it, and no linker script places the shared section. eBoot already
  publishes a stage-1 payload handoff document and vectors; eos CI pins an eBoot
  commit but has no payload-side conformance test.
- **Device evidence.** Only the ESP32 scheduler has run on hardware; everything else
  is stubbed or never executed on a device.
- eVera is active and part of the design as the optional local-first agent user
  interface at L8.
- Open private security findings exist in several components. They are tracked only
  through private advisories (EI15) and are not described here.

## Decision

1. Keep the four domains, the seven trust zones Z0–Z6 and local control authority.
   The controller owns its outputs even when the gateway, network or model is lost.
   Inference, workflow, policy and control are separate responsibilities.
2. **Control path.** Sensor, qualified acquisition, deterministic controller,
   validated output limits and protection, actuator. AI may propose observations or
   mode requests. eFlow and eSec decide whether a request is allowed; the controller
   independently checks mode, sensor state, local bounds, epoch and deadline. There is
   no direct route from an LLM, MCP tool, workflow, MQTT message, model update, cloud
   service or engineering debugger to a HAL or actuator.
3. **Current home versus target owner.** Each runtime role records both. Target
   owners: trust and policy in eSec (Z1), with implementation in eos until eSec move
   criteria are met; networking design in eNet with implementation in `eos/net`
   (lwIP per eos ADR-014); model admission and tensor runtime in eAI; text generation
   in eLLM through an EC11 adapter; host storage, events and provenance in eDB;
   durable workflow per open decision 9; agent user interface in eVera (Z3, optional).
4. **eAI decomposition (EI20).** Field writes move behind the actuator owner; agent
   code to eFlow; secure boot to eBoot; update to eFirmware; BCI to eNI; LLM catalogue
   and runtime to eLLM. eAI keeps model admission and the tensor runtime. Unbuilt
   backends return an error, never stub success. Model load verifies digest and
   signature.
5. **Gateway base units (EI19).** trustd, auditd, deviced, eventd, apid and updated
   each get an owner, a zone and a first design before any gateway profile. Units
   without an organisation repository are marked "owner TBD".
6. **Messaging.** Devices speak MQTT 3.1.1 through `eos/net` as the single client.
   Expiry and correlation travel in the EC10 envelope. No claim of token or cost
   savings is made without a measured comparison.
7. **Image-header and boot-handoff authority (EC16, EC15).** One authority for the
   firmware image header (EC16) and one for the boot-handoff record (EC15) are named
   by the EI05 ADR, decided jointly by eBoot, eos and eFirmware; until then both
   formats are frozen and covered by shared good/bad vectors.
8. **Identity.** No repository-local identity authority (for example in eDB or
   eOffice) is used in an EoS profile; identity is delegated to eSec (EI21).
9. **Admission for every component.** Every component, including eVera, enters a
   profile under the same profile and security rules. A component with open private
   P0 or P1 security findings cannot enter any profile until they are fixed or
   owner-accepted (EI15).
10. Names, containers and process boundaries alone are not isolation evidence.
    Isolation claims need MPU, MMU, IOMMU, ACL or equivalent enforcement plus tests.

## Consequences

Positive:

- The ownership table separates what exists from what is planned.
- The control path has explicit negative tests instead of diagram arrows.
- One boot-handoff authority, named by the EI05 ADR, removes a known integration defect.

Negative:

- Several repositories must move code (eAI, eOffice, eApps) or wait for code to land
  (eSec, eNet), which delays gateway profiles.
- Gateway profiles cannot start until EI19 assigns owners to the base units.
- eVera and other optional components wait on EI15 like any other component.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| eos | `docs/adr/RATIFY-ADR-207.md` (R) | Boot-parameter reader and conformance test; current-location notes for `net/`, `services/{crypto,security,ota,pkg}`, `pkg/`, `systems/`, `layers/ai`; MQTT single client |
| eSec | `decisions/RATIFY-ADR-207.md` (R) | Policy owner; move criteria for eSec issue 5; trustd and auditd design on the eos ADR-012 provider |
| eBoot | `docs/adr/RATIFY-ADR-207.md` (R, clause 7) | Keep the current boot-handoff record frozen with shared good and bad vectors until the EI05 ADR names the authority; linker placement per target |
| eAI | `decisions/RATIFY-ADR-207.md` (ref) | Decomposition and model admission (EI20) |
| eLLM | `decisions/RATIFY-ADR-207.md` (ref) | EC11 adapter; status "planned binding" |
| eDB, eOffice, eBrowser | `decisions/RATIFY-ADR-207.md` (ref) | Identity delegated to eSec; eBrowser isolation labelled a requirement |
| eFlow | `decisions/RATIFY-ADR-207.md` (ref) | Current role narrowed to host authoring; device code generation is a Z0 artifact |
| eVera | `decisions/RATIFY-ADR-207.md` (ref) | Z3 admission criteria in EI14 |
| eFirmware, eIPC, eNet, eNI, eSyncBridge-Agents | `decisions/RATIFY-ADR-207.md` (ref) | Record current home versus target owner for each role |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Negative test: an agent or MCP tool call cannot cause a device command without an eSec decision and a controller check | eFlow and eos `ci.yml` (integration fixture) | EI09, EI14, EC14 |
| Controller rejects a request with a stale epoch, expired lease or out-of-bounds value and keeps its defined local behaviour | eos `ci.yml` | EI09, EC10 |
| eos payload-side boot-handoff conformance test against the pinned eBoot commit and eBoot vectors | eos `ci.yml` | EI05, EC15 |
| eAI returns an error for every unbuilt backend; a model with a wrong digest or signature fails to load | eAI `ci.yml` | EI20, EC11 |
| Profile admission check: every component in a profile carries a security-clearance attestation recorded by a maintainer with advisory access (no finding details in the public record); CI fails if it is missing | embeddedos-stack `ci.yml` | EI15 |
| Every gateway unit in a profile has owner, zone, readiness and restart fields | embeddedos-stack `ci.yml` | EI19, EC08 |
| No repository-local identity provider is enabled in any EoS profile | embeddedos-stack `ci.yml` | EI21 |

## Supersedes and relations

- Incorporates baseline ADR-105 (controller owns output), ADR-108 (traffic
  separation), ADR-109 (local-first messaging) and ADR-111 (media and world-model
  contracts). They are not superseded.
- Refines baseline ADR-106 for eNet, eSec, eAI and eFlow.
- Related: eos ADR-012 (crypto provider), eos ADR-014 (lwIP); eBoot ADR-020, ADR-021
  and ADR-022 for boot and recovery behaviour around the handoff.
- Related: ADR-205 (image format, field installation), ADR-208 (evidence).
