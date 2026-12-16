# ADR-203: One composer (embeddedos-stack), one contract index, domain-owned schemas

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/`; composition decision ratified in `embeddedos-stack` |
| Ratifying repositories | embeddedos-stack (R), ebuild (R); eos, eIPC, eApps, embeddedos-org, embeddedos-org.github.io, `www.embeddedos.org` (reference) |
| Related | Baseline ADR-103, ADR-104; eos ADR-017, ADR-019; ADR-202, ADR-206, ADR-209; open decisions 1, 2, 4, 5 and 8 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

The v10 baseline proposed a single composer under the published name eFab (ADR-104)
and a single specifications authority, preferring a new `eos-specs` repository
(ADR-103). The v10.2 draft treated the composer as an unconfirmed private
repository.

Current state on 2026-12-15:

- The organisation has 33 repositories (32 public, 1 private). The composer is the
  **public** repository `embeddedos-stack`, default branch `master`. It was renamed
  from eFab in commit `e6cd0d5`; `github.com/embeddedos-org/eFab` redirects to it.
  The pin format `efab.embeddedos.org/v1` and the `EFAB_PIN_*` variables are declared
  stable and are kept.
- `eos-specs` does not exist. Partial schema homes exist: eos `docs/adr`, schemas in
  ePhysicalAI-PCB-Hardware-Designs, `eos/schemas` (duplicated byte-for-byte in
  ebuild), eBoot `configs/*.schema.yaml`, eIPC `protocol/*.go`, eAI `manifest.h` and
  `embeddedos-stack/schemas/component-v1.md`.
- embeddedos-stack is rated Alpha in the Phase 1 audit. Its `unified-build.yml` had
  0 successful runs out of 283 (ES-02), and its CI fails at artifact upload because
  the storage quota is exhausted (ES-03). It records "decisions: none".
- The eai-edge pins disagree: `manifests/eai-edge.yml` pins v0.1.0 while
  `superproject/eai-edge/CMakeLists.txt` defaults to v3.0.0. Both tags exist. No CI
  job builds the superproject, and its structural smoke test is collected by nothing.
- Three inventories compete: a hand-written README in embeddedos-org,
  `.github governance/repositories.json` (26 entries, stale name eosllm, no owner
  field; GH-02) and embeddedos-stack `ecosystem.json` (29 entries).
- embeddedos-stack also ships the legacy `efab` PCB BOM/DRC/Gerber toolkit. Its DRC
  docstring overstates coverage (ES-04).
- eos ADR-019 (Proposed) plans for ebuild to consume eos and eBoot as pinned
  dependencies using the eos ADR-017 mechanism. eApps vendors plain copies of other
  components instead of pinned references.

## Decision

1. **Composition authority.** `embeddedos-stack` is the single composer. It selects
   and pins exact component commits and artifact digests in `stack.lock` and the
   per-release `release.json`. It contains no product implementation (target; the
   legacy efab toolkit remains, advisory only, until OD-5). ebuild executes
   builds; it does not choose component versions. No other repository holds a
   competing runtime component pin.
2. **Contract index authority.** There is one cross-project contract index
   (`docs/ecosystem/contracts/contract-index.csv`, EC01–EC19). The contract index is
   published in embeddedos-org/.github docs/ecosystem/contracts/ until open decision
   OD-4 names a permanent home. Each row names exactly one authority, a `current_schema_ref` and a `ref_kind` (`existing`, `draft` or
   `none`). No two authorities sign the same semantic fact.
3. **Domain-owned schemas.** Payload schemas stay with their owners: hardware
   validation V0–V4 in ePhysicalAI-PCB-Hardware-Designs (EC03), boot configuration in
   eBoot (EC09), framing in eIPC (EC10), model manifests in eAI (EC11), component
   manifests in embeddedos-stack (EC07) and stack manifests in embeddedos-stack
   (EC08). Generated bindings are derived, never parallel normative schemas.
4. **Interim homes.** Until open decision 4 is closed, eIPC is the interim authority
   for runtime framing. The contract index is published in embeddedos-org/.github
   docs/ecosystem/contracts/ until open decision OD-4 names a permanent home. No new
   repository is created until the new-repository criteria are met (stable interface,
   identified users, owner and backup, independent cadence, rights, funded
   maintenance).
5. **Composer CI under org policy.** The composer's organisation-wide build runs only
   in allowlisted workflow files (`ci.yml`, `scheduled.yml`, `release.yml`) under the
   `.github` reusable workflow guard and approval gate. Existing workflow files
   outside the allowlist, such as `unified-build.yml`, fold into allowlisted names.
6. **The efab toolkit is advisory.** Its output is never V0–V4 evidence. Where it
   lives is open decision 5.
7. **Pinned consumption.** Consumers use pinned references with digests (and, for
   eApps, signature and compatibility fields), not vendored copies. This is
   consistent with eos ADR-019 and ADR-017.
8. **Decisions this ADR does not make.** The single organisation inventory (open
   decision 1), the eai-edge pin authority (open decision 2), the contract and schema
   home (open decision 4), the efab relocation (open decision 5) and whether
   `developer-stack` replaces `devkit` (open decision 8) are recorded in
   [open-decisions.md](../docs/ecosystem/open-decisions.md).

## Consequences

Positive:

- One place answers "which versions go together", which every release and portal
  page can be generated from.
- Contract ownership is explicit, so a breaking change has one approver.
- No new repository is needed to start.

Negative:

- embeddedos-stack must reach a green pipeline before it can be the authority in
  practice (EI01, EI18).
- Portals and the embeddedos-org index must stop hand-writing compatibility claims.
- eApps and ebuild lose the convenience of vendored copies.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| embeddedos-stack | `decisions/RATIFY-ADR-203.md` (R) | Start an ADR log; fix "private" wording; one pin authority after open decision 2; superproject build and smoke test in `ci.yml`; fold `unified-build.yml` into allowlisted files |
| ebuild | `decisions/RATIFY-ADR-203.md` (R) | Consume composer locks with SHAs and digests; pinned-by-default builds; decide the future of `integration`, `setup` and `repos set-branch` |
| eos | `docs/adr/RATIFY-ADR-203.md` (ref) | Accept or revise ADR-019 and ADR-017 under this ADR |
| eIPC | `decisions/RATIFY-ADR-203.md` (ref) | Interim EC10 framing authority |
| eApps | `decisions/RATIFY-ADR-203.md` (ref) | Replace vendored copies with pinned references (EI21) |
| embeddedos-org, embeddedos-org.github.io, `www.embeddedos.org` | `decisions/RATIFY-ADR-203.md` (ref) | Generate stack and compatibility pages from embeddedos-stack; links point at `embeddedos-stack/blob/master` |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Inventory drift check: the chosen inventory equals `gh repo list embeddedos-org` (33 today) and every entry has an owner field | `.github` `scheduled.yml` | EI01 |
| Pin agreement: the CMake `EFAB_PIN_*` defaults equal the manifest pins, or are generated from them | embeddedos-stack `ci.yml` | EI01, EC08 |
| `superproject/eai-edge` configures, builds and runs a collected smoke test | embeddedos-stack `ci.yml` | EI01, EI08 |
| Contract index lint: every row has one authority, a valid `ref_kind`, a negative test and backlog refs; every `existing` ref resolves at the pinned commit | `.github` `docs.yml` | EI02 |
| Workflow guard: embeddedos-stack contains only allowlisted workflow files | `.github` reusable workflow guard in embeddedos-stack `pr-policy.yml` | EI18 |
| Vendored-copy check: eApps contains no copied component trees; `apps.json` entries carry digest, signature and compatibility fields | eApps `ci.yml` | EI21 |
| Portal generation: github.io stack pages are generated from embeddedos-stack manifests and contain no `eFab/blob/main` links | embeddedos-org.github.io `ci.yml` | EI01 |
| Portal generation: embeddedos-org and `www.embeddedos.org` stack and compatibility pages are generated from embeddedos-stack manifests, and no hand-written pin disagrees with the manifest | embeddedos-org `ci.yml`; `www.embeddedos.org` `ci.yml` | EI01, EC08 |

## Supersedes and relations

- On acceptance, supersedes baseline ADR-104 (composer named eFab) and ADR-103
  (preference for a new `eos-specs`). Until then they stay Proposed with a
  "to be superseded" note in the register.
- Consistent with eos ADR-019 and ADR-017; does not supersede them.
- Related: ADR-202 (lock direction), ADR-206 (hardware schema ownership), ADR-209 and
  ADR-210 (other composition decisions ratified in embeddedos-stack).
