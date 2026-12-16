# ADR-209: EnviroSense is the first reference product: one physical device plus one gateway

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/`; composition decision ratified in `embeddedos-stack` |
| Ratifying repositories | embeddedos-stack (R); ePhysicalAI-PCB-Hardware-Designs, eos, eBoot, eFirmware, EoSim, ebuild, epu (reference; epu is not a blocker) |
| Related | Baseline ADR-101, ADR-107, ADR-114; ADR-203, ADR-204, ADR-205, ADR-207, ADR-208; open decisions 6 and 8 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

The ecosystem needs one product that exercises the whole flow, from idea through
engineering, hardware, build, verification, release, deployment, operation and
feedback. The v10 baseline chose nonclinical equipment monitoring first (ADR-114) and
one maintained device plus gateway reference (ADR-101). The eBuild v2 source proposed
a low-voltage bench environmental monitor. The v10.2 draft named its increments
F01–F07, which collide with baseline flow IDs F01–F34 and register IDs F01–F12.

Current state, from direct source checks of the named repositories' default branches on
2026-12-15 and the Phase 1 audit:

- EnviroSense is **not** in the hardware inventory. Existing products such as
  `industrial_sensors` or `civic_sensing` could serve as a base. No board is named.
- No repository supports the Infineon KIT_PSE84 kits proposed by the source. The
  closest items are an EoSim `psoc6` model (a different family) and parser substrings.
  Adopting PSE84 would need a new ModusToolbox adapter and a board profile. Kit
  availability is unverified. The physical selection is open decision 6.
- The virtual MCU chain assumed by the old F02 increment is broken end to end: the
  West dispatch is untested, `ebuild sim` uses a QEMU stand-in, there is no
  ebuild-to-EoSim path, and EoSim emulators run only in dry-run in CI (EOSIM-03).
- Only the ESP32 scheduler has run on hardware in any EoS repository.
- eFlow's existing example flow fits a sensor-to-event pipeline.
- The v10.2 example product YAML used a "TBD" gateway backend and profile names that
  do not match the stack profile list.

## Decision

1. EnviroSense is the first reference product: a low-voltage, nonclinical bench
   environmental monitor (temperature or another simple documented sensor) with a
   device controller, local status and telemetry, an optional gateway and a printable
   enclosure. No clinical diagnosis, flight or high-energy actuation.
2. It uses an existing approved board and supported sensor first. Custom board
   fabrication is not a prerequisite for import, build or runtime increments.
3. The increments are renamed **ES01 to ES07**:

   | Increment | Cross-repository integration | Exit | Backlog |
   | --- | --- | --- | --- |
   | ES01 Host C | ebuild to native build | Clean build, header change and no-op, missing-tool diagnosis, source unchanged | EB:B01, EB:B04, EB:B05 |
   | ES02 Virtual external MCU | ebuild to West to EoSim | Real pinned build and virtual boot; unexpected timeout is non-pass; no code migration | EB:B05, EI22 |
   | ES03 Draft and validated circuit | EoStudio to hardware to ebuild gate | Source facts, pin-net parity, V0–V4 eligibility for protected outputs; denied path leaves no output | EB:B02a, EB:B02b, EB:B08, EI03, EI07 |
   | ES04 Physical geometry | Hardware MCAD to EoStudio and ebuild | Real PCB STEP, printed enclosure fit and measurement, rights | EB:B09 |
   | ES05 Physical device | eos target adapter, boot and firmware, EoSim bench | Calibrated sensor, physical boot, offline local behaviour, authorised programming and recovery | EI08 |
   | ES06 Gateway and optional smart monitor | eNet/MQTT, eDB, eSec, optional eAI | Local events, authenticated access, outbox and restart, offline; real model result only for the AI profile | EI08, EI09, EI19, EI20 (AI profile only) |
   | ES07 Release and recovery | ebuild, embeddedos-stack, independent signer | Provenance and exact manifest, required evidence, failed and unauthorised update, authorised restoration | EB:B13, EI10 |

4. EI22 (virtual MCU chain: real `west build` CI job, ebuild-to-EoSim connector,
   EoSim real QEMU or Renode boot job) replaces the assumption that the old F02 chain
   already works. The stand-in machine is named in EI22.
5. A small virtual Zephyr fixture is engineering proof only; it is not evidence for a
   physical board. Any build running the native EoS kernel instead of Zephyr is a
   separate native-experimental profile and is not evidence for the portable path.
   Native EoS and epu work run in parallel as research, not as blockers.
6. The example product file (`contracts/envirosense-product.example.yaml`) is a draft:
   unresolved mandatory fields are `null`, never "TBD", and block the relevant plan or
   promotion. Gateway and controller backends stay `null` until G0.
7. The first physical MCU, gateway, sensor and EnviroSense board are **not** decided
   here; see open decision 6.

## Consequences

Positive:

- One product exercises every stage of the end-to-end flow with low physical risk.
- Increment IDs no longer collide with baseline IDs.
- The broken virtual chain becomes explicit work (EI22) instead of a hidden assumption.

Negative:

- Physical increments (ES05–ES07) cannot start until open decision 6 is closed.
- A hardware inventory entry for EnviroSense must be created or derived first.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| embeddedos-stack | `decisions/RATIFY-ADR-209.md` (R) | EnviroSense profiles (`virtual-device`, `physical-device`, gateway) as recipes in the composer |
| ePhysicalAI-PCB-Hardware-Designs | `decisions/RATIFY-ADR-209.md` (ref) | EnviroSense inventory entry, new or based on an existing product |
| eos, eBoot, eFirmware | `docs/adr/` or `decisions/RATIFY-ADR-209.md` (ref) | Target adapter, boot and programming for the selected board |
| EoSim, ebuild | `decisions/RATIFY-ADR-209.md` (ref) | EI22 virtual chain |
| epu | `decisions/RATIFY-ADR-209.md` (ref) | Research only; not on the critical path |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Each increment's exit criteria are automated acceptance tests that produce EC06 receipts | Owner repositories' `ci.yml` or `scheduled.yml` | ES01–ES07 items above |
| `west build` of the EnviroSense virtual target, then an EoSim boot that produces a non-dry-run receipt | ebuild `ci.yml`, EoSim `scheduled.yml` | EI22, EC06 |
| Example product YAML validates against the EC01 schema; it contains no "TBD" strings; unresolved mandatory fields are `null` and block plan | ebuild `ci.yml` | EB:B03, EC01 |
| Every backlog item with `increment` set to an ES ID appears in the table above, and vice versa | `.github` `ci.yml` on the backlog | EI02 |
| Demonstrations display the current evidence dimension and limitations | Portal generator check | EI11b |

## Supersedes and relations

- Refines baseline ADR-101 (device plus gateway reference) and ADR-114 (nonclinical
  first). Related to ADR-107 (Zephyr and Yocto candidates).
- Replaces the v10.2 draft increment names F01–F07 with ES01–ES07.
- Related: ADR-203 (composer), ADR-205 (protected generation), ADR-207 (runtime),
  ADR-208 (evidence).
