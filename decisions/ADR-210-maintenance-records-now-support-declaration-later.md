# ADR-210: Start maintenance records now; declare support later

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/`; composition decision ratified in `embeddedos-stack` |
| Ratifying repositories | embeddedos-stack (R); .github (reference) |
| Related | Baseline ADR-110; ADR-203, ADR-208; contract EC12; open decision 7 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

The v10 baseline proposed a long-term support (LTS) target of five years after
qualified general availability, with sponsored extension up to ten years
(ADR-110). Nothing in the organisation is qualified for support today.

Current state, from the Phase 1 audit (2026-12-15) and direct source checks of the named
repositories' default branches on 2026-12-15:

- No ecosystem stack profile is qualified. The only shipped recipe, eai-edge, has no
  CI build or recorded smoke result.
- ebuild has no signed release and no published package. Several repositories have
  releases titled "Production Ready" without supporting evidence.
- 11 of the 30 audited repositories (14 of 33 including org tooling) have no
  CODEOWNERS file on their default branch, checked 2026-12-15; they include
  embeddedos-stack and eSec. The backlog has no named owners or backups. Named owners are open decision 7.
- No maintenance ledger, support term, funding record or recovery drill exists.

## Decision

1. **Open the ledger at G0.** A maintenance ledger (contract EC12) is opened at G0 for
   each tool, adapter, host and stack profile that is intended for support. It records
   the exact configuration (board revision, BOM, SoC, flash controller and firmware,
   boot, kernel, BSP, drivers, services, runtime, model, schema, policy, tools and
   build hosts), dependency end-of-life dates, rights and supply, security-fix scope,
   primary and backup maintainer, cost, committed funding, replacement path and drill
   results.
2. **Support is declared later.** Support begins only after qualification (ADR-208)
   and explicit, funded approval for an exact scope. Unawarded grants are not committed
   funding. An upstream project's LTS label is not an EoS support promise.
3. **No term is promised yet.** Five years standard and up to ten years sponsored stay
   proposals. Narrower terms per component are allowed. Multi-decade continuity means
   versioned portable contracts, repair, replacement and migration, not uninterrupted
   support for every binary, model or supplier.
4. **Drills before G8.** Before any G8 support approval, a maintainer independent of
   the change passes recurring drills: clean rebuild, recovery from an interrupted
   update, restore to a spare, key rotation while disconnected, alternative board or
   migration, model replacement and export/import, maintainer handoff and an incident
   drill.
5. **Owners first.** The G0 exit for a profile requires at least two CODEOWNERS for
   each repository in that profile and a release reviewer who is not the change author.
   Names are recorded in repository governance files, not in this ADR.
6. The ledger lives in embeddedos-stack next to the stack records it describes.

## Consequences

Positive:

- Support conversations start from recorded facts (owners, cost, end-of-life dates)
  instead of a headline number.
- Users are not promised a term that nobody is funded to deliver.

Negative:

- Ledger upkeep is ongoing work for every candidate profile, before any support is
  declared.
- Some repositories cannot enter the first profile until they have two code owners.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| embeddedos-stack | `decisions/RATIFY-ADR-210.md` (R) | Ledger schema and first entries; CODEOWNERS |
| .github | `decisions/RATIFY-ADR-210.md` (ref) | Owner field in the organisation inventory; release reviewer rule in the approval gate |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| Ledger schema validation; every profile marked "support candidate" has a ledger entry with owner, backup, end-of-life dates and funding status | embeddedos-stack `ci.yml` | EI12, EC12 |
| CODEOWNERS check: each repository in a candidate profile has at least two code owners | `.github` `scheduled.yml` | EI12, EB:B18 |
| Release reviewer check: the approving reviewer of a release pull request is not its author | `.github` reusable approval gate | EB:B13 |
| Drill receipts: each drill in decision 4 produces an EC06 receipt referenced from the ledger before G8 | embeddedos-stack `scheduled.yml` | EI12, EB:B18 |
| Portal check: no page states a support term for a profile without an approved ledger entry | github.io and www `ci.yml` | EI16 |

## Supersedes and relations

- Refines baseline ADR-110: the five-year and ten-year figures remain proposals and
  are not promised.
- Related: ADR-203 (composer hosts the ledger), ADR-208 (qualification evidence),
  open decision 7 (named owners and release reviewer).
