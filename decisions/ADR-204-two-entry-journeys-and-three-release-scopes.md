# ADR-204: Two entry journeys and three release scopes

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/` |
| Ratifying repositories | ebuild (R); EoSim, EoStudio, embeddedos-stack, embeddedos-org.github.io, `www.embeddedos.org`, eBooks (reference) |
| Related | Baseline ADR-101; ADR-201, ADR-202, ADR-205, ADR-208; open decisions 3 and 8 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

Two kinds of user enter the ecosystem. One has an existing native project and wants
better builds, tests and simulation. The other wants to design a new physical
product. The v10.2 draft said the standalone tool lane did not depend on hardware,
but its backlog made the tool release (EI06) depend on EB:B07, which depended on
EB:B02, which depended on hardware rights admission (EI03). The standalone pilot
(EI11) and the product pilot (EB:B14) were also tangled, and the pilot was gated at G1,
which requires a physical board.

Current state, from the Phase 1 audit (2026-12-15):

- ebuild has no published package (PyPI returns 404) and no signed release; 26 of the
  last 30 `release.yml` runs failed (EBUILD-002). The package version (3.0.1) and the
  tags (v1.x) disagree, and a `ci.yml` release job races `release.yml` (EBUILD-003).
- EoSim's release has failed on every tag since v1.3.0 (EOSIM-01).
- The PhysicalAI-CAD workspace and the Web Lab do not exist in any repository.
  EoStudio is an Experimental Tkinter application with a canvas-streaming web
  backend; about 33 of its 43 CLI commands crash (EOSTUDIO-05).
- `www.embeddedos.org/cad/` is already used by static KiCad files that a unit test
  requires (open decision 3).
- The embeddedos-stack roadmap lists six recipes (eai-edge shipped; embedded-core,
  smart-edge, devkit, appsuite and full-system planned). The v10.2 draft proposed a
  `developer-stack` profile that overlaps the planned `devkit` (open decision 8).

## Decision

1. **Journey A, existing project.** Discover, doctor, read-only detect, user choice
   where ambiguous, overlay and plan preview, native build and test, visible native
   commands and logs, then optional simulation, packaging and EoS modules. No source
   edits by default (ADR-202). No account, cloud, model or EoS kernel is required.
2. **Journey B, new physical product.** Reviewed redistributable template or own
   design, local draft, circuit and component checks, hardware-owned validation,
   exact V0–V4 evidence, protected generation, native builds, simulation and optional
   physical assembly and HIL, then a coherent product release (ADR-205). A preview may
   stay a local, clearly unapproved draft when blocked.
3. A user may stop at any point: native build, local CAD preview, isolated firmware, a
   qualified component or a complete stack.
4. **Three release scopes.**

   | Scope | Required checks | Must not require |
   | --- | --- | --- |
   | Independent tool or component | Component contract, native fixture, security and tests, exact supported hosts and operations, signed release | Any EoS product, PCB, enclosure, model or gateway |
   | Physical design or reference kit | Hardware eligibility, rights, approved protected generation, physical design and assembly checks | Agents, LLMs, clinical scope, fleet or custom silicon |
   | Integrated runtime stack | Coherent profile and locks, boot, control, storage, network and model where required, device identity, update and recovery, evidence and signature | Every OS in the catalogue or every optional service |

5. **The independent tool lane has no hardware dependency.** EB:B02 is split:
   - EB:B02a "HardwareGenerationGate core coverage" depends only on EB:B01;
   - EB:B02b "Hardware-scope admission and rights" depends on EB:B02a and EI03.

   EB:B07 depends on EB:B02a, and EI06 (independent build-tool release) depends on
   EB:B07. Therefore EI06 never waits for hardware rights admission.
6. **Pilots are split.** EI11a "Standalone developer pilot" depends on EI06 and runs in
   the early lane. EI11b "Reference-product pilot publishing" belongs to G6. EB:B14
   depends on EI11a. No pilot is gated on G1.
7. Web journeys use a path other than `/cad/`; the exact path is open decision 3.
   Profile naming for the developer environment is open decision 8.

## Consequences

Positive:

- ebuild and EoSim can ship useful signed releases before any hardware decision.
- The standalone pilot can start after the EI06 release candidate rather than after
  physical bring-up.
- Each release scope states what it must not force on users.

Negative:

- Two more backlog items (EB:B02a/b, EI11a/b) to track.
- The independent lane still depends on repairing the ebuild and EoSim release
  pipelines first.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| ebuild | `decisions/RATIFY-ADR-204.md` (R) | Owns EB:B02a, EB:B07, EI06; one tag-triggered release |
| EoSim | `decisions/RATIFY-ADR-204.md` (ref) | Green release path (EOSIM-01) for the independent lane |
| EoStudio | `decisions/RATIFY-ADR-204.md` (ref) | Working project open/export path before any Web Lab work (EB:B10) |
| embeddedos-stack | `decisions/RATIFY-ADR-204.md` (ref) | Profile list follows the release scopes; open decision 8 |
| embeddedos-org.github.io, `www.embeddedos.org` | `decisions/RATIFY-ADR-204.md` (ref) | Portals show the journey and scope of each release |
| eBooks | `decisions/RATIFY-ADR-204.md` (ref) | Co-owns EI11a/EI11b content only if the books move into eBooks |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Backlog dependency check: the transitive `depends_on` closure of EI06 and EI11a contains no EI03, EB:B02b, EB:B08, EB:B09 or EB:B10 | `.github` `ci.yml` on the backlog file | EI06, EI11a, EB:B02a |
| EI06 acceptance: one tag-triggered `release.yml`; tag equals package version; dry-run on an `-rc` tag; publish only from a green run; duplicate `ci.yml` release job removed; checksums, SBOM and provenance attached | ebuild `release.yml` | EI06, EC07 |
| Journey A fixture: import, plan, build and test a CMake host project with no EoS component installed and no network access beyond declared downloads | ebuild `ci.yml` | EB:B04, EB:B05 |
| Journey B denial: a preview request on a non-eligible product produces no protected output | ebuild `ci.yml` | EB:B02a |
| Portal pages label each release with its scope | github.io and www `ci.yml` | EI11b |

## Supersedes and relations

- Refines baseline ADR-101 (independent tools may ship separately).
- Related: ADR-202 (journey A envelope), ADR-205 (journey B authority), ADR-208
  (evidence for each scope).
