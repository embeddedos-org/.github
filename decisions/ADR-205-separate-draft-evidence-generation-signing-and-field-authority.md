# ADR-205: Separate drafting, evidence, protected generation, signing, manufacturing and field execution

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/` |
| Ratifying repositories | ePhysicalAI-PCB-Hardware-Designs (R), ebuild (R), .github (R, CI and signing separation), eBoot (R, image-format clause), eFirmware (R, image-format clause); EoStudio, EoSim, eos (reference) |
| Related | Baseline ADR-112; eBoot ADR-020, ADR-021, ADR-022; eos ADR-017; ADR-204, ADR-207, ADR-208; contracts EC03, EC09, EC16 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

Hardware validation needs draft artifacts to exist before it can produce evidence,
while protected generation needs evidence before it may run. If both are treated as
one "authorised" step, the flow becomes circular. The same confusion appears later
between release signing, factory programming and field installation.

Current state, from the Phase 1 audit (2026-12-15) and direct source checks of the
named repositories' default branches on 2026-12-15:

- The hardware contract v1 defines V0 schema, V1 sanity, V2 cross-artifact
  invariants, V3 golden cases and V4 corner and failure cases. Eligibility requires
  complete execution and a PASS for each.
- In ePhysicalAI-PCB-Hardware-Designs, CI runs in evidence mode only and is green with
  0 of 125 products passing (EPHYS-003). Some product datasheets carry unsupported
  regulatory and maturity claims (EPHYS-001).
- ebuild's `HardwareGenerationGate` exists but has **no consumers**. Writers that do
  not call it include `pipeline --hardware`, `analyze`, `generate-project`,
  `generate-boot`, `generate-board`, `build --board`, `sdk` and
  `package-deliverable`. Cache restore of protected output is not denied today.
- All 21 original board designs in `boards/eos` are all-rights-reserved. The
  Foundation holds a revocable licence that does not allow passing them on, so they
  cannot be user-remixable templates. Mirrored boards keep their vendor licences.
- Three programming paths exist: eBoot `tools/eflash.py`, `ebuild flash` and
  `eosim hil flash`. `ebuild flash` is an irreversible entry point without a gate.
  eFirmware's update agent and transports are "Not started".
- eBoot writes firmware image header v2; eFirmware parses only v1, and its README
  claims it owns the format. eBoot already has a handoff design document, a CI drift
  test from header to schema and `tests/vectors/*`.
- ebuild has no signed release, and the audit recommends adding checksums, SBOM and
  signing to eBoot's release path (EBOOT-005).

## Decision

1. **Six distinct authorities.**

   | Activity | Needs authorisation? | Authority |
   | --- | --- | --- |
   | Drafting and preview | No. Output is always labelled unapproved | User workspace (EoStudio, local files) |
   | Evidence production (V0–V4) | No. Runs in the hardware-owned validation workspace | ePhysicalAI-PCB-Hardware-Designs |
   | Protected generation | Yes: a verified V0–V4 bundle for the requested product, plus rights and scope | ebuild `HardwareGenerationGate` |
   | Release signing | Yes: independent release policy and reviewer | Release signer under the release policy (policy owner `.github` release rules or eSec, open decision OD-11); never ebuild itself |
   | Manufacturing and factory programming | Yes: work order, fixture, operator, exact artifact, target identity | Factory role (Z4); eFirmware and eBoot programming contract (EC09) |
   | Field installation and update | Yes: authenticated manifest, compatibility, rollback floor, maintenance mode | Device-side eBoot and eFirmware (Z4) |

2. Drafts and evidence generation need no authorisation. Only protected output
   generation needs a verified V0–V4 bundle. Previews and cache hits never bypass the
   gate: cache restore of protected output is a protected operation.
3. The gate binds canonical repository identity, full commit, contract version,
   schema-set and receipt-schema digests, product bundle and receipt digests,
   product ID and scope. "Approved product" means "the requested ID matches the pinned
   bundle". The gate re-verifies on materialisation and before promotion.
4. Eligibility is the per-product receipt verdict recomputed from pinned bytes.
   Gate-mode exit status is a CI convenience, not an authorisation. Consumers
   recompute eligibility; they do not trust a producer flag.
5. Rights are a hard gate. Remix and export are offered only for designs that EI03
   marks redistributable; others are labelled view-only.
6. **One programming owner.** EI21 names one owner for flashing among eBoot
   `eflash.py`, `ebuild flash` and `eosim hil flash`; the other two become thin
   wrappers. Every programming path reads back the target ID, checks a pinned artifact
   digest and requires operator confirmation.
7. **Image-header and boot-handoff authority (EC16, EC15).** One authority for the
   firmware image header (EC16) and one for the boot-handoff record (EC15) are named
   by the EI05 ADR, decided jointly by eBoot, eos and eFirmware; until then both
   formats are frozen and covered by shared good/bad vectors.
8. Signing and evidence lanes run only in `release.yml`, `scheduled.yml` or `ci.yml`
   under the organisation workflow allowlist and approval gate. Signing identities are
   not available to pull-request CI. No new workflow file is created for signing.
9. No autonomous agent invokes an irreversible operation (programming, fuse, erase,
   signing).

## Consequences

Positive:

- The validation-before-generation cycle is broken without weakening the gate.
- Every protected writer is inventoried and tested for denial.
- One image-header authority, named by the EI05 ADR, and shared vectors remove the
  eBoot/eFirmware version mismatch.

Negative:

- ebuild must add gate calls and denial tests to at least eight entry points.
- Until one product passes in gate mode, no protected generation is possible.
- Two of the three flashing tools lose independent behaviour.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| ePhysicalAI-PCB-Hardware-Designs | `decisions/RATIFY-ADR-205.md` (R) | Drive one product to gate-mode PASS; then make `--mode gate --product <id>` a required CI check; rights labels; producer eligibility fix |
| ebuild | `decisions/RATIFY-ADR-205.md` (R) | EB:B02a gate coverage (issue `embeddedos-org/ebuild#156`), EB:B02b rights |
| .github | `decisions/RATIFY-ADR-205.md` (R) | Release and signing separation in reusable `release.yml` rules |
| eBoot | `docs/adr/RATIFY-ADR-205.md` (R, clause 7) | Keep the current image header frozen with shared good and bad vectors until the EI05 ADR names the authority |
| eFirmware | `decisions/RATIFY-ADR-205.md` (R, clause 7) | Keep the current header frozen with shared vectors until the EI05 ADR names the authority; parse it or reject it with a defined error; correct the README ownership claim |
| EoStudio, EoSim, eos | `decisions/` or `docs/adr/RATIFY-ADR-205.md` (ref) | Previews labelled unapproved; HIL programming via the single owner |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Denial test per entry point (`pipeline --hardware`, `analyze`, `generate-project`, `generate-boot`, `generate-board`, `build --board`, `sdk`, `package-deliverable`, cache restore): with a missing, stale or mismatched bundle, no callback is invoked and the protected directory is unchanged | ebuild `ci.yml` | EB:B02a, EC03 |
| Rights test: a non-redistributable design cannot be exported or remixed | ebuild `ci.yml` | EB:B02b, EI03 |
| Hardware gate job `--mode gate --product <id>` is required on the default branch once one product passes | ePhysicalAI-PCB-Hardware-Designs `ci.yml` | EI03, EI07 |
| Image vectors: shared good and bad vectors for every header version pass in eBoot and eFirmware | eBoot `ci.yml`, eFirmware `ci.yml` | EI05, EC16 |
| Programming test: target-ID mismatch, wrong digest and missing confirmation each abort before any write | owner repository `ci.yml` (EI21 decides which) | EI10, EI21, EC09 |
| Workflow guard: signing steps appear only in `release.yml`, and that job is not triggered by pull requests | `.github` reusable workflow guard | EB:B13 |

## Supersedes and relations

- Refines baseline ADR-112 (independent evidence and release signatures).
- Consistent with eBoot ADR-020 (install path verifies the signature before
  anti-rollback), ADR-021 (recovery INFO record) and ADR-022 (privileged in-band
  stage-1 replacement entry point): these remain eBoot-local decisions that implement
  the field-execution authority in clause 1.
- Related: eos ADR-017 (SBOM policy for release candidates), ADR-207 (boot handoff,
  EC15), ADR-208 (evidence typing).
