# ADR-201: Engineering planes EP0–EP6 are separate from runtime layers L1–L10

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/` |
| Ratifying repositories | ebuild (R); EoStudio and EoSim (reference) |
| Related | Baseline ADR-102; ADR-202, ADR-204, ADR-208 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

The v10 baseline fixed ten stable runtime layer IDs, L1 (silicon and physical) to
L10 (domain applications), in baseline ADR-102. The eBuild v2 source design adds
seven engineering layers for discovery, planning, execution, backends, verification
and delivery. The v10.2 draft called them EB0–EB6. That prefix collides with the
backlog namespace `EB:Bnn` (for example "EB B01" could mean a plane or a backlog
item).

Current state, from the Phase 1 audit (2026-12-15) and direct source checks of the
named repositories' default branches on 2026-12-15:

- ebuild is rated Beta. It already has `build`, `test`, `sim` and `doctor --json`
  commands. Its `ebuild.plugins` entry-point group is declared but empty, and its
  plugin hooks are called only from tests, so the proposed backend adapter interface
  is new work, not an existing extension point.
- ebuild `docs/architecture.md` describes 18 commands; the CLI has 35.
- The source design's module tree (graph, scheduler, cache and so on) is a target
  logical map. Some modules exist under other names (for example `core/graph.py`,
  `core/scheduler.py`), and `packages/cache.py` is a marker, not a content-addressed
  cache.
- No repository in the audit had the full org architecture document set.

## Decision

1. The engineering plane is divided into seven planes named **EP0 to EP6**. The names
   EB0–EB6 are retired everywhere, including diagrams and YAML.

   | Plane | Responsibility | Owner |
   | --- | --- | --- |
   | EP0 Experience | CLI, Python SDK (proposed), EoStudio desktop and web, CI integration; one plan, result and diagnostic contract | ebuild with EoStudio adapters |
   | EP1 Intent and discovery | Read-only detection, optional overlay, `build.yaml`, optional `project.yaml` (ADR-202) | ebuild |
   | EP2 Planning | Schema resolution, target/board/SDK/tool profile, cross-component compatibility, policy; immutable plan and lock | ebuild |
   | EP3 Execution | Component-level task graph, isolated native process runner, cache, logs, cancellation | ebuild |
   | EP4 Engineering backends | Native CMake/Make/Meson/Cargo/Kbuild/West, Linux and vendor SDKs, CAD, model and RTL adapters | ebuild adapters; domain owners keep their engines |
   | EP5 Verification | Native tests, hardware validation, EoSim and bench hardware-in-the-loop (HIL), CAD/RTL/model checks | EoSim and domain owners; ebuild collects receipts (ADR-208) |
   | EP6 Delivery | Manifest, SBOM, provenance, rights, review and authorised publishing | ebuild prepares candidates; the composer and an independent signer authorise (ADR-203, ADR-205) |

2. Backlog items from the eBuild source are always written `EB:Bnn` (never bare
   `Bnn`, never "EB B01"). Planes are always written `EPn`.
3. Engineering planes are cross-cutting. They are not runtime layers L11 and above,
   and they never appear on a deployed device. No toolchain, IDE or EDA tool is
   required on a target. A stack profile declares ebuild, EoStudio and EoSim as
   engineering dependencies, not runtime dependencies.
4. ebuild remains a modular Python host application. No microservices and no second
   native compiler or build engine are introduced. Native tools keep their own
   dependency solvers and compile graphs; the ebuild task graph models only
   cross-component tasks.
5. The engineering plane may be used without any EoS runtime component (ADR-204).

## Consequences

Positive:

- Plane IDs, runtime layer IDs and backlog IDs can no longer be confused in text,
  YAML or diagrams.
- Native build orchestration is useful to developers who never adopt the EoS runtime.
- Each plane has one owner, which gives ebuild's COMPONENT-DESIGN and EXECUTION-FLOW
  documents a fixed structure.

Negative:

- Every document and diagram that used EB0–EB6 must be edited, including the
  baseline annex where it references the eBuild planes.
- The adapter interface (EP4) is new code, because the existing plugin group is
  empty; this adds work to EB:B05.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| ebuild | `decisions/RATIFY-ADR-201.md` (R) | Map EP0–EP6 to current modules in `docs/architecture/COMPONENT-DESIGN.md`; correct the command count in `docs/architecture.md` |
| EoStudio | `decisions/RATIFY-ADR-201.md` (ref) | EoStudio is an EP0 client; it does not own a second build engine (see EI21) |
| EoSim | `decisions/RATIFY-ADR-201.md` (ref) | EoSim is the EP5 simulation owner |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Text lint: no `EB[0-6]` plane names and no bare `B[0-9][0-9]` or `EB B[0-9]` backlog references in `docs/ecosystem/**` (excluding the historical `baseline/` and `sources/` copies) and `decisions/**`; ADR-201 and `crosswalk.md`, which record the retired names, are allowlisted | `.github` `docs.yml` | EI02, EI16 |
| Backlog schema check: every `id` matches `EB:B[0-9]{2}[ab]?` or `EI[0-9]{2}[ab]?` | `.github` `ci.yml` | EI02 |
| ebuild `docs/architecture/` set exists with all eight files and an EP0–EP6 to module table | ebuild `docs.yml` | EI17 |
| Stack profile check: every ebuild/EoStudio/EoSim entry in a profile is marked as an engineering dependency, not a runtime artifact | embeddedos-stack `ci.yml` | EI08, EC08 |
| The ebuild task graph rejects cycles and duplicate output owners and contains no per-file compile actions | ebuild `ci.yml` unit tests | EB:B07, EC05 |

## Supersedes and relations

- Extends baseline ADR-102 (ten runtime layer IDs). ADR-102 is not superseded.
- Related: ADR-202 (EP1 envelope), ADR-204 (independent tool journey), ADR-208
  (EP5 evidence).
