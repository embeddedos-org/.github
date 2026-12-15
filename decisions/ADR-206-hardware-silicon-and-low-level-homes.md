# ADR-206: Hardware, silicon and low-level homes; no duplicate RTL, HAL, driver or CAD engine repositories

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/` |
| Ratifying repositories | ePhysicalAI-PCB-Hardware-Designs (R), epu (R), eFPGA (R); eos, eBoot, EoSim, embeddedos-stack, eos-health, eos-aero (reference) |
| Related | Baseline ADR-106, ADR-113; eos ADR-013, ADR-015, ADR-016; EFPGA-001; ADR-203, ADR-205; contract EC04; open decision 5 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

Older documents use several names for the hardware repository and propose new
repositories for HAL, drivers and silicon work. The baseline hardware annex (§11)
names repositories and trees that no longer match the organisation.

Current state on 2026-12-15:

- The hardware repository is `ePhysicalAI-PCB-Hardware-Designs` (Alpha). Older names
  redirect to it; the mapping is in [crosswalk.md](../docs/ecosystem/crosswalk.md).
- `epu` (processor cores, Experimental) and `eFPGA` (configurable fabric,
  Experimental) are separate public research repositories. eFPGA keeps a copied
  roadmap table from epu instead of a pinned reference. The only RTL in eFPGA has
  never been simulated (EFPGA-1). eFPGA's local ADR series 001–009 collides with the
  organisation number range.
- The eos HAL is `hal/include/eos/hal.h` (GPIO, UART, SPI, I2C, timer, IRQ, tick) plus
  `hal_extended.h` (ADC through GPU, including watchdog and RTC). Power and crypto are
  separate eos subsystems. There is no raw NAND API. Today's HAL has void writes, a
  boolean `gpio_read` and no SPI or I2C timeout, so the v10 HAL requirements
  (explicit status, output capacity, bounded timeout, context, ownership, reset) are
  **not met**.
- `eos/schemas/board.schema.yaml` is duplicated byte-for-byte in ebuild. eos, EoSim
  and eBoot each keep their own board descriptors.
- embeddedos-stack ships a legacy `efab` PCB toolkit (BOM, DRC, Gerber) whose DRC
  docstring overstates coverage (ES-04).
- RTL in the hardware repository is used as validation fixtures.

## Decision

1. **Hardware home.** `ePhysicalAI-PCB-Hardware-Designs` owns physical board facts,
   ECAD and MCAD engines and generators, V0–V4 validation, BOM, the hardware/software
   interface (HSI) for boards, factory fixtures, geometry and rights. eos, EoSim and
   eBoot board descriptors are **derived** from it and carry its board ID as a
   reference.
2. **Silicon homes.** `epu` owns processor architecture, ISA, cores and processor
   verification. `eFPGA` owns the configurable fabric. eFPGA consumes the epu roadmap
   by pinned reference, not a copied table. RTL in the hardware repository is limited
   to validation fixtures. All three stay research (X1–X4) and are not release
   blockers.
3. **HAL and drivers.** Do not create separate HAL or driver repositories (for
   example eHAL or eDrivers). Extend `eos/hal` and `eos/drivers`, using the current
   `hal/include/eos` layout and the vendor HAL adapter policy in eos ADR-015.
   The v10 HAL requirements are recorded as a **HAL v2 requirement, not met today**,
   with a migration item.
4. **CAD engines.** There is one CAD engine owner (the hardware repository). The efab
   toolkit is advisory only and never V0–V4 evidence; its relocation is open
   decision 5.
5. **Annex override.** Repository names and trees in baseline annex §11 are
   superseded by this ADR. The annex is updated in the same package rather than
   kept as a parallel authority.
6. **eFPGA local numbers.** eFPGA's local decisions are cited as EFPGA-001 to
   EFPGA-009 (see the register numbering rules).

## Consequences

Positive:

- One owner per artifact class: boards, cores, fabric, HAL and CAD engines.
- No new repositories are needed.
- Descriptor drift between eos, EoSim and eBoot becomes detectable.

Negative:

- eos, EoSim and eBoot must add board ID references and derivation checks.
- HAL v2 is a breaking API change and needs a migration plan for existing drivers.
- eFPGA must replace its copied table and rename its local ADR references.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| ePhysicalAI-PCB-Hardware-Designs | `decisions/RATIFY-ADR-206.md` (R) | Board ID scheme for derived descriptors; `kicad-cli` pinned in CI |
| epu | `decisions/RATIFY-ADR-206.md` (R) | Publishes the roadmap in a pinnable form; ADR log and CODEOWNERS |
| eFPGA | `decisions/RATIFY-ADR-206.md` (R) | Pinned epu reference; EFPGA- prefix; RTL simulation in CI |
| eos | `docs/adr/RATIFY-ADR-206.md` (ref) | HAL v2 requirement and migration item; descriptors carry board IDs |
| eBoot, EoSim | `docs/adr/` or `decisions/RATIFY-ADR-206.md` (ref) | Descriptors carry board IDs |
| embeddedos-stack | `decisions/RATIFY-ADR-206.md` (ref) | efab labelled advisory pending open decision 5 |
| eos-health, eos-aero | `decisions/RATIFY-ADR-206.md` (ref) | Register domain hardware in the hardware repository |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Canon check: historical hardware repository names appear only in `crosswalk.md` and `baseline/` | `.github` `docs.yml` (product canon check) | EI02 |
| Inventory check: no repository named eHAL, eDrivers or another CAD engine exists in the chosen inventory | `.github` `scheduled.yml` | EI01 |
| Descriptor derivation: every eos, EoSim and eBoot board descriptor names a board ID that resolves in the hardware repository at a pinned commit | eos, EoSim, eBoot `ci.yml` | EI13, EC04 |
| One schema copy: `board.schema.yaml` exists in one authority; other copies are generated and checked for equality | ebuild `ci.yml` | EI21 |
| eFPGA RTL simulation with iverilog and verilator lint | eFPGA `ci.yml` | EI13 |
| eFPGA roadmap reference resolves to a pinned epu commit | eFPGA `ci.yml` | EI13 |
| HAL v2 conformance tests (status return, timeout, capacity) exist for each migrated HAL group | eos `ci.yml` | EI17 (architecture); HAL v2 migration item (to be added to the backlog at G0) |

## Supersedes and relations

- Refines baseline ADR-106 (preserve eos HAL and drivers) and ADR-113 (research
  promotions are independent).
- Supersedes the repository names and trees in baseline annex §11.
- Consistent with eos ADR-013, ADR-015 and ADR-016.
- Related: ADR-203 (schema ownership), ADR-205 (V0–V4 and protected generation).
