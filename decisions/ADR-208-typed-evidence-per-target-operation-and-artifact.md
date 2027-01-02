# ADR-208: Typed evidence per exact target, operation and artifact

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/` |
| Ratifying repositories | EoSim (R), ebuild (R); embeddedos-stack, .github, ePhysicalAI-PCB-Hardware-Designs, eAI, eos-health, eos-aero (reference) |
| Related | Baseline ADR-112; eos ADR-018; ADR-204, ADR-205, ADR-210; contracts EC02, EC06, EC07; org engineering standard maturity scale |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

"It works" has been used for very different things: a tool exited zero, a simulator
timed out, a validator ran in reporting mode, or a device booted. The organisation
engineering standard says nothing is complete or releasable without documented
architecture, design, dependency and implementation flow, and automated verification
evidence. It defines a maturity scale: Experimental, Alpha, Beta, Release Candidate,
Stable, Production Validated.

Current state, from the Phase 1 audit (2026-12-15, 30 of 33 repositories, run twice
with run-to-run variance in security findings) and direct source checks of the
named repositories' default branches on 2026-12-15:

- EoSim's engine backends for Renode and QEMU treat a timeout as success when reached
  through `eosim test`, and a unit test locks this in. The `eosim run` paths are
  already fixed. No workflow installs QEMU or Renode; emulation is tested only in
  dry-run (EOSIM-03).
- The hardware repository's CI is green with 0 of 125 products passing (EPHYS-003),
  and its static analysis steps use `continue-on-error` (EPHYS-004).
- `ebuild sim` uses a QEMU stand-in; its receipts are not EoSim evidence.
- No smoke result for the eai-edge stack is recorded anywhere.
- Several repositories publish compliance or safety claims that their code does not
  support (for example EBUILD-001, EBOOT-001, EBOOT-002, EIPC-02, EAI-01, EPHYS-001,
  EOSIM-04, EH-01, EH-03), and several releases are titled "Production Ready".
- No audited repository has the complete org architecture document set.
- Artifact storage quotas are exhausted in at least one repository (ES-03), and large
  media files are committed in others.

## Decision

1. **Evidence dimensions.** Evidence is recorded separately for each dimension, for an
   exact target, operation and artifact:
   cataloged or described; implementation or build; host test; simulation; hardware
   boot or test; integrated qualification; supported. A pass in one dimension is never
   borrowed for another, and never across profiles.
2. **Receipt fields (EC06).** Every receipt distinguishes native exit status,
   execution completeness, expected versus unexpected timeout, result (pass, fail,
   blocked, not run, unsupported, cancelled), required versus advisory, observed
   measurements and raw artifact digests, plus fixture, tool versions and environment.
3. **Never pass.** Unexpected timeout, missing tool, unavailable, skipped, stale or
   different bytes, incomplete and inconclusive results are never a pass. A cached
   result is never marked as freshly executed. A successful evidence-mode run is never
   a hardware gate pass.
4. **Maturity mapping (proposed floor).** A component may claim an org maturity level
   only when the listed evidence exists for every operation it declares:

   | Org maturity level | Minimum evidence (proposed) |
   | --- | --- |
   | Experimental | Cataloged or described; architecture set started |
   | Alpha | Build and host tests in required CI jobs; complete architecture set; a working release path |
   | Beta | Alpha plus simulation or hardware test receipts for declared targets; signed release |
   | Release Candidate | Beta plus integrated qualification in at least one profile; negative tests for declared operations |
   | Stable | Release Candidate plus maintenance ledger entry with named owner and backup (ADR-210) |
   | Production Validated | Stable plus recorded field or pilot evidence for the exact configuration and passed recovery drills |

   Per-gate floor (proposed): a component in a G1 profile is at least Alpha and has a
   working release path. Maintainers confirm or adjust these floors when they ratify.
5. **Required jobs are real.** A required job has no `continue-on-error` and no
   `|| true`. Evidence lanes run only in allowlisted workflow files.
6. **Claims follow evidence.** Public claims state target, operation, version, date,
   limitation and status. Compliance or certification wording requires an appropriate
   scope and an independent process; otherwise the text says "not assessed".
7. **Evidence store (EI18).** Each repository names its evidence store, retention and
   owner. Uploads are conditional, retention is bounded and large media are not
   committed to Git.
8. **Counts are not support.** Simulator platform counts, board counts and catalogue
   record counts are never presented as supported targets.

## Consequences

Positive:

- A reader can tell from a receipt exactly what was proven and what was not.
- Maturity labels become checkable instead of self-declared.
- False compliance text is removed by a repeatable check, not by one-off edits.

Negative:

- Several repositories will drop maturity labels or release titles until evidence
  exists.
- EoSim, ebuild and the hardware repository must change test outcomes that currently
  pass.
- The maturity floors need maintainer agreement and may be revised at ratification.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| EoSim | `decisions/RATIFY-ADR-208.md` (R) | Engine-backend timeout fix; invert the timeout-as-success test; real emulator boot job; check the other success sites |
| ebuild | `decisions/RATIFY-ADR-208.md` (R) | `ebuild sim` receipts labelled stand-in; receipt collection per EC06 |
| embeddedos-stack | `decisions/RATIFY-ADR-208.md` (ref) | Release records reference receipts by digest |
| .github | `decisions/RATIFY-ADR-208.md` (ref) | Claim-evidence check in the shared `docs.yml` lane |
| ePhysicalAI-PCB-Hardware-Designs | `decisions/RATIFY-ADR-208.md` (ref) | Remove `continue-on-error`; datasheet claim lint |
| eAI, eos-health, eos-aero | `decisions/RATIFY-ADR-208.md` (ref) | Remove unsupported compliance and readiness claims |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Unit test: an unexpected timeout in either engine backend yields a non-pass receipt | EoSim `ci.yml` | EI04, EC06 |
| Scheduled job installs `qemu-system` and boots one real image, recording a receipt | EoSim `scheduled.yml` | EI04, EI22 |
| Receipt schema validation on every produced receipt | ebuild and EoSim `ci.yml` | EI04, EC06 |
| Claim-evidence check: flags certification, "Production Ready" and compliance wording that is not linked to evidence | `.github` reusable `docs.yml`, called from each repository | EI16 |
| Workflow lint: required jobs contain no `continue-on-error` and no `\|\| true` | `.github` `pr-policy.yml` | EI18 |
| Artifact hygiene: uploads conditional, retention set, no committed file above a size threshold | `.github` `scheduled.yml` | EI18 |
| Architecture set check: all eight `docs/architecture/` files present with Mermaid diagrams | `.github` reusable `docs.yml` | EI17 |
| Maturity label check: a repository's declared maturity matches the evidence floor in this ADR | `.github` `scheduled.yml` | EI16, EI17 |

## Supersedes and relations

- Refines baseline ADR-112 (no silent stubs, independent evidence).
- Related: eos ADR-018 (machine-readable CI results), ADR-205 (V0–V4 eligibility),
  ADR-210 (maintenance ledger used by the Stable level).
