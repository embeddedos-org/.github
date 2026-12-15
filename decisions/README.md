# EmbeddedOS organisation ADR register

Owner: EmbeddedOS (EoS) Research Foundation. Register date: 2026-12-15.
Package: EoS v10.2.1 Unified Ecosystem Architecture (adoption edition).
Status of this register: **Proposed**. It becomes the organisation's numbering
authority only after the `.github` maintainers merge it and the first ratification
records exist.

Terms such as ADR, EP0–EP6, L1–L10, Z0–Z6, G0–G9, V0–V4, EB:Bnn, EInn and ECnn are
defined in the [glossary](../docs/ecosystem/glossary.md).

## Purpose

An architecture decision record (ADR) states one decision, the context that forced
it, its consequences and how adherence is verified. This register:

- allocates organisation-unique ADR numbers so that two repositories never use the
  same number for different decisions;
- lists every known ADR across the organisation with its status, home repository and
  supersession links;
- holds the text of cross-repository ADRs (ADR-201 to ADR-210 today);
- records which repositories have ratified each cross-repository ADR.

`embeddedos-org/.github` hosts the register because it is already the governance
home (`governance/workflows.json`, `governance/repositories.json`, the product canon
check and the reusable workflow guard). If a shared specifications repository is
ever created under the new-repository criteria (see
[open decision 4](../docs/ecosystem/open-decisions.md#od-4-cross-project-contract-and-schema-home)),
the register moves there by a supersession note in this file. No register move
happens implicitly.

## Numbering rules

1. Numbers are organisation-unique and are written `ADR-NNN` with three digits.
2. Existing numbers are **never renumbered**. The table below records the ranges
   that are already in use.
3. A new ADR number is allocated by a pull request to this register **before** the
   ADR text merges anywhere. The next free number is the one after the highest
   allocated number. On 2026-12-15 that is **ADR-211**.
4. Gaps (ADR-023 to ADR-100 and ADR-115 to ADR-200) are unallocated. They are not
   used without an explicit register pull request that records why.
5. A decision that affects only one repository may still be written in that
   repository, but it takes its number from this register so that it stays unique.
6. Repository-local series that predate this register and collide with the
   organisation range must carry a repository prefix. The eFPGA local series 001 to
   009 (in `eFPGA/docs/architecture/decisions.md`) is cited as **EFPGA-001 to
   EFPGA-009**. Prefixed IDs are local in scope. If an eFPGA decision later affects
   other repositories, it receives an organisation number and the local record
   points to it.
7. Ratification records (see below) do not consume ADR numbers.

### Ranges in use on 2026-12-15

| Range | Home | Notes |
| --- | --- | --- |
| ADR-001 to ADR-011 | eos (unpublished) | Reserved. The eos `docs/adr/README.md` says they exist on a `reconcile/tier-1` branch; that branch is absent from the remote. The eos maintainers either publish them or mark each number "missing" in this register. |
| ADR-012 to ADR-019 | eos `docs/adr/` | Published. ADR-019 already decides on ebuild, so eos has acted as a de facto cross-project home. |
| ADR-020 to ADR-022 | eBoot `docs/adr/` | Published. |
| ADR-101 to ADR-114 | v10 baseline (`docs/ecosystem/baseline/EoS_v10_Engineering_Specification.md`, §0.1) | Baseline decisions that were proposed for ratification and never ratified. Kept as historical numbers; see the crosswalk. |
| ADR-201 to ADR-210 | `.github` `decisions/` (this directory) | v10.2.1 cross-repository decisions. All Proposed. |
| EFPGA-001 to EFPGA-009 | eFPGA `docs/architecture/decisions.md` | Local prefixed series (rule 6). |

## Status vocabulary

| Status | Meaning |
| --- | --- |
| Proposed | Written and allocated, not yet in force. Every listed ratifying repository has not yet merged an accepting record. Implementation work may be planned against it but may not claim conformance. |
| Accepted | Every listed ratifying repository has merged a ratification record that accepts it. The decision governs the affected interfaces. |
| Superseded | A later Accepted ADR replaces it. The row names the successor. An ADR is marked Superseded only when its successor becomes Accepted; until then the row says "to be superseded by ADR-NNN on acceptance". |
| Rejected | A ratifying repository rejected it and the authors withdrew it, or the maintainers decided against it. The text stays for history. |

Repository-local statuses that use other words (for example "Draft" or "Pending
owner review" in the eFPGA series) are shown in the register as Proposed, with the
local word in the notes.

## Ratification procedure

1. **Allocate.** Open a pull request to `.github` that adds the ADR text under
   `decisions/` with status Proposed and adds its row to the table below. The
   organisation approval gate applies: CI for the pull request runs only after an
   approving review.
2. **Ratify locally.** Each repository named in the ADR's "Ratification" section
   adds a short local record in its own ADR directory:
   - eos and eBoot: `docs/adr/RATIFY-ADR-2NN.md` (they keep `docs/adr`);
   - every other repository: `decisions/RATIFY-ADR-2NN.md`, as the org engineering
     standard requires a `decisions/` directory;
   - composition ADRs (ADR-203, ADR-209, ADR-210) are ratified in
     `embeddedos-stack/decisions/`.
3. **Record content.** A local record contains:
   - the line `Ratifies org ADR-2NN` (or `References org ADR-2NN` for repositories
     listed as "reference only"), with a link to the ADR file at a pinned `.github`
     commit;
   - local status: Accepted or Rejected, the date and the deciders (role names, not
     personal data);
   - repository-specific consequences and the local verification job, written as an
     allowlisted `workflow:job` (for example `ci.yml:docs-claims`);
   - links to the backlog items the repository owns for this ADR.
4. **Update the register.** After the local record merges, a `.github` pull request
   updates the "Ratified by" column. When every required ratifier has accepted, the
   same pull request changes the ADR status to Accepted.
5. **Rejection or amendment.** If a ratifier rejects, the ADR stays Proposed while
   the authors revise it. A material change is a new ADR that supersedes the old one;
   wording fixes may be edited in place with a changelog line.
6. **Deciders.** Until named owners exist
   ([open decision 7](../docs/ecosystem/open-decisions.md#od-7-named-owners-backups-and-release-reviewer)),
   the deciders for each org ADR are "TBD at G0: maintainers of the ratifying
   repositories". eos ADR-019 cites an "Architecture Council"; that body is not
   defined in any published governance file, so this register does not rely on it.

The required CI evidence for a ratified ADR runs only in the allowlisted workflow
files (`ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`,
`release.yml`, `docs.yml`), enforced by the `.github` reusable workflow guard. No ADR
creates a new workflow file.

## Register

"R" means the repository must merge a ratification record. "ref" means the
repository adds a reference record and owns repository-specific consequences, but
its record is not required for acceptance.

### Organisation ADRs from v10.2.1

| Number | Title | Status | Home / ratifying repos | Supersedes / superseded by | Related backlog |
| --- | --- | --- | --- | --- | --- |
| [ADR-201](ADR-201-engineering-planes-separate-from-runtime-layers.md) | Engineering planes EP0–EP6 are separate from runtime layers L1–L10 | Proposed | Home `.github`. R: ebuild. ref: EoStudio, EoSim | Extends ADR-102 (not superseded) | EB:B01, EB:B04, EB:B05, EB:B07, EI17 |
| [ADR-202](ADR-202-product-envelope-references-native-project-files.md) | The product envelope references native project files and does not replace them | Proposed | Home `.github`. R: ebuild. ref: EoStudio | None; source `ebuild.product/v1` example superseded | EB:B03, EB:B04, EB:B05, EI02 |
| [ADR-203](ADR-203-one-composer-one-contract-index-domain-owned-schemas.md) | One composer (embeddedos-stack), one contract index, domain-owned schemas | Proposed | Home `.github`. R: embeddedos-stack, ebuild. ref: eos, eIPC, eApps, embeddedos-org, embeddedos-org.github.io, `www.embeddedos.org` | To supersede ADR-103 and ADR-104 on acceptance | EI01, EI02, EI08, EI18, EI21 |
| [ADR-204](ADR-204-two-entry-journeys-and-three-release-scopes.md) | Two entry journeys and three release scopes | Proposed | Home `.github`. R: ebuild. ref: EoSim, EoStudio, embeddedos-stack, embeddedos-org.github.io, `www.embeddedos.org`, eBooks | Refines ADR-101 | EB:B02a, EB:B04, EB:B07, EB:B10, EB:B13, EB:B14, EI06, EI11a, EI11b |
| [ADR-205](ADR-205-separate-draft-evidence-generation-signing-and-field-authority.md) | Separate drafting, evidence, protected generation, signing, manufacturing and field execution | Proposed | Home `.github`. R: ePhysicalAI-PCB-Hardware-Designs, ebuild, .github, eBoot and eFirmware (image-format clause). ref: EoStudio, EoSim, eos | Refines ADR-112 | EB:B02a, EB:B02b, EB:B13, EI03, EI05, EI07, EI10, EI21 |
| [ADR-206](ADR-206-hardware-silicon-and-low-level-homes.md) | Hardware, silicon and low-level homes; no duplicate RTL, HAL, driver or CAD engine repositories | Proposed | Home `.github`. R: ePhysicalAI-PCB-Hardware-Designs, epu, eFPGA. ref: eos, eBoot, EoSim, embeddedos-stack, eos-health, eos-aero | Refines ADR-106 and ADR-113 | EB:B08, EB:B17, EI03, EI13, EI17, EI21 |
| [ADR-207](ADR-207-runtime-domains-trust-zones-and-local-control-authority.md) | Keep C/I/O/A domains, seven trust zones and local control authority | Proposed | Home `.github`. R: eos, eSec, eBoot (boot-handoff clause). ref: eFirmware, eIPC, eNet, eAI, eLLM, eDB, eFlow, eVera, eNI, eSyncBridge-Agents, eBrowser, eOffice | Incorporates ADR-105, ADR-108, ADR-109, ADR-111 (not superseded) | EI05, EI09, EI14, EI15, EI19, EI20, EI21 |
| [ADR-208](ADR-208-typed-evidence-per-target-operation-and-artifact.md) | Typed evidence per exact target, operation and artifact | Proposed | Home `.github`. R: EoSim, ebuild. ref: embeddedos-stack, .github, ePhysicalAI-PCB-Hardware-Designs, eAI, eos-health, eos-aero | Refines ADR-112 | EI04, EI16, EI18, EI22, EB:B11, EB:B13 |
| [ADR-209](ADR-209-envirosense-first-reference-product.md) | EnviroSense is the first reference product: one physical device plus one gateway | Proposed | Home `.github`; ratified in embeddedos-stack. R: embeddedos-stack. ref: ePhysicalAI-PCB-Hardware-Designs, eos, eBoot, eFirmware, EoSim, ebuild, epu | Refines ADR-101 and ADR-114 | EI08, EI09, EI10, EI22, EB:B05, EB:B08, EB:B09, EB:B13 |
| [ADR-210](ADR-210-maintenance-records-now-support-declaration-later.md) | Start maintenance records now; declare support later | Proposed | Home `.github`; ratified in embeddedos-stack. R: embeddedos-stack. ref: .github | Refines ADR-110 | EI12, EB:B18 |

The boot-handoff and image-header ADR that EI05 requires is not yet allocated. ADR-205
and ADR-207 (clause 7 in each) do not pick the authority: one authority for the
firmware image header (EC16) and one for the boot-handoff record (EC15) are named by
the EI05 ADR, decided jointly by eBoot, eos and eFirmware; until then both formats
are frozen and covered by shared good/bad vectors. eBoot and eFirmware ratify the
image-format clause of ADR-205, and eBoot the boot-handoff clause of ADR-207, because
that clause binds them to the freeze and the shared vectors. The EI05 ADR takes the
next free number when it is drafted.

### Existing repository ADRs

Statuses below are as recorded on each repository's default branch on 2026-12-15.

| Number | Title | Status | Home / ratifying repos | Supersedes / superseded by | Related backlog |
| --- | --- | --- | --- | --- | --- |
| ADR-001 to ADR-011 | Not published | Reserved | eos (branch absent from remote) | Not applicable | Register clean-up at G0 |
| ADR-012 | Cryptographic provider selection | Proposed | eos `docs/adr` | Related: ADR-207 (trust services build on it) | EI19 |
| ADR-013 | Flattened device tree parsing via libfdt | Proposed | eos `docs/adr` | Related: ADR-206 | None |
| ADR-014 | TCP/IP via lwIP | Proposed | eos `docs/adr` | Related: ADR-207 (MQTT prerequisite) | EI09 |
| ADR-015 | Vendor HAL adapter policy | Proposed | eos `docs/adr` | Related: ADR-206 | None |
| ADR-016 | Board and feature description via devicetree and Kconfig | Proposed | eos `docs/adr` | Related: ADR-206 | None |
| ADR-017 | Third-party dependency, vendoring and SBOM policy | Proposed | eos `docs/adr` | Related: ADR-203, ADR-205 | EB:B01, EB:B13 |
| ADR-018 | Test framework and machine-readable CI results | Proposed | eos `docs/adr` | Related: ADR-208 | EI04 |
| ADR-019 | ebuild consumes eos and eBoot as pinned dependencies | Proposed | eos `docs/adr` (decides on ebuild) | Related: ADR-203 (consistent; not superseded) | EB:B01 |
| ADR-020 | Install path verifies the signature before anti-rollback | Proposed | eBoot `docs/adr` | Related: ADR-205 | EI05, EI10 |
| ADR-021 | Recovery INFO record stays unauthenticated and carries a capability byte | Proposed | eBoot `docs/adr` | Related: ADR-205, ADR-207 | EI05 |
| ADR-022 | Privileged in-band stage-1 replacement entry point | Accepted | eBoot `docs/adr` | Related: ADR-205, ADR-207 | EI05, EI10 |
| EFPGA-001 to EFPGA-009 | eFPGA local decisions (profiles, LUT4 baseline, static configuration, pinned integration releases, licence approval and others) | Proposed (local words: "Proposed", "Draft", "Pending owner review") | eFPGA `docs/architecture/decisions.md` | Related: ADR-206 | EI13 |

### v10 baseline ADRs

These were "decisions requiring ratification" in the v10 baseline and were never
ratified, so their status is Proposed. The full mapping is in
[crosswalk.md](../docs/ecosystem/crosswalk.md).

| Number | Title | Status | Home / ratifying repos | Supersedes / superseded by | Related backlog |
| --- | --- | --- | --- | --- | --- |
| ADR-101 | One maintained portable device and gateway reference product; native research in parallel | Proposed | Baseline annex | Refined by ADR-204 and ADR-209 | EI08 |
| ADR-102 | Keep ten stable layer IDs L1–L10 | Proposed | Baseline annex | Extended by ADR-201 | None |
| ADR-103 | Single specifications authority (preferred a new `eos-specs`) | Proposed | Baseline annex | To be superseded by ADR-203 on acceptance; the home itself is open decision 4 | EI02 |
| ADR-104 | Single composer (published name eFab) | Proposed | Baseline annex | To be superseded by ADR-203 on acceptance (names embeddedos-stack) | EI01 |
| ADR-105 | Device controller owns output; policy and protection are separate | Proposed | Baseline annex | Incorporated by ADR-207 | EI09 |
| ADR-106 | Preserve eos HAL/drivers, eNet/eSec ownership, eAI delegates, eFlow workflows | Proposed | Baseline annex | Refined by ADR-206 and ADR-207; workflow owner is open decision 9 | EI19, EI20 |
| ADR-107 | MCU Zephyr candidate, Linux Yocto candidate, one board each; compare boot and update options | Proposed | Baseline annex | Related: ADR-205, ADR-209 | EB:B05, EB:B15 |
| ADR-108 | Separate data, command, result, maintenance, engineering and trust traffic | Proposed | Baseline annex | Incorporated by ADR-207 | EI09 |
| ADR-109 | Local-first; selected MQTT event path, optional MCP and ROS 2/media paths | Proposed | Baseline annex | Incorporated by ADR-207 | EI09, EI14 |
| ADR-110 | Base LTS target five years after qualified GA; sponsored extension | Proposed | Baseline annex | Refined by ADR-210 (target stays a proposal) | EI12, EB:B18 |
| ADR-111 | Media and world-model/sensor-fusion contracts are first-class | Proposed | Baseline annex | Incorporated by ADR-207 | EI09 |
| ADR-112 | No silent stubs, no broad production claims, independent evidence and signatures | Proposed | Baseline annex | Refined by ADR-205 and ADR-208 | EI16 |
| ADR-113 | EPU, FPGA/ASIC and other research items are independent promotions | Proposed | Baseline annex | Refined by ADR-206 | EI13, EB:B17 |
| ADR-114 | Nonclinical equipment monitoring first; domain packages isolated | Proposed | Baseline annex | Refined by ADR-209 | EI08 |

## Related documents

- [Open decisions](../docs/ecosystem/open-decisions.md) that these ADRs reference
  but do not decide.
- [Architecture](../docs/ecosystem/architecture.md) and
  [end-to-end flow](../docs/ecosystem/end-to-end-flow.md).
- [Ecosystem backlog](../docs/ecosystem/backlog/ecosystem-backlog.yaml) and
  [contract index](../docs/ecosystem/contracts/contract-index.csv).
- [Crosswalk](../docs/ecosystem/crosswalk.md) from historical names and baseline IDs.
