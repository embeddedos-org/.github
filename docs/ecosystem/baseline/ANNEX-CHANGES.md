# Annex change record (EoS v10.2.1)

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).

This file records every change made when the v10.2 baseline annex and the eBuild 2.0 source were republished on 2026-12-15 for EoS v10.2.1 by the EmbeddedOS (EoS) Research Foundation. JSON and CSV files carry no comments, so their changes are recorded here. Everything in the annex remains a proposal; nothing here claims an implementation.

## Rules applied

- Historical repository names were replaced by current names in prose and tables: the former hardware repository names became `ePhysicalAI-PCB-Hardware-Designs`; the composer (eos-stack or eFab) became `embeddedos-stack`; eosllm became eLLM; ePU and eSilicon became `epu` where they mean the processor repository.
- Following proposed org ADR-206 (hardware, silicon and low-level homes), boards go to `ePhysicalAI-PCB-Hardware-Designs`, RTL and processor cores go to `epu`, FPGA fabric goes to `eFPGA`, and HAL work extends `eos` under `hal/include/eos`. Owner cells that clearly meant FPGA fabric or EPU/RTL research were mapped to `eFPGA` or `epu` instead of the hardware repository.
- Stable IDs, entry counts, gates, acceptance text and evidence text were not changed. Dated observations (for example "26 repositories" on 11 December 2026) were kept as evidence, with a dated annex note beside them.
- eFleet (deferred, no repository) and eos-specs (does not exist; contract/schema home is open decision 4 in [open-decisions.md](../open-decisions.md)) were kept as written, because no current repository carries them.
- Mentions of eFab and eosllm that remain are explicit "formerly" notes or mapping rules, not current ownership.
- Security-defect wording was replaced by "tracked privately (EI15)". Only locations are listed below.
- Formatting was normalised so the files pass the org markdownlint configuration (`.markdownlint.json`: default rules, MD013 off): table delimiter rows, blank lines around headings, lists and tables, bare URLs in angle brackets, one H1 per file, escaped arithmetic asterisks. Wording was not changed by these fixes.

## Redactions (locations only)

| File | Location |
| --- | --- |
| EoS_v10_1_Review.md | Critical conflicts table, row M06, Problem and Direction cells |
| EoS_v10_1_Review.md | Critical conflicts table, row M17, Problem and Direction cells |
| EoS_v10_1_Review.md | Critical conflicts table, row M17, priority cell (area qualifier removed; reads "P0") |
| EoS_v10_1_Review.md | Critical conflicts table, row M05, Problem cell (second half) |
| EoS_v10_1_Review.md | Critical conflicts table, row M03, Problem cell (second half) |
| sources/eBuild_v2_source.md | Source register entries [S2] and [S3]: internal document URLs withheld |

No other security-vulnerability detail was found when every annex file was scanned for vulnerability wording and for private audit finding identifiers. Generic security requirements (for example "reject wrong trust root" in the A05 eTLS acceptance criterion of the register) are design requirements, not defect reports, and were kept.

## Historical repository-name occurrences

Counts are occurrences in the source package file versus the published file. "Kept" names are not renamed (see the rules above).

| File | Name | Before | After |
| --- | --- | --- | --- |
| baseline/EoS_v10_1_Review.md | eCAD | 2 | 0 |
| baseline/EoS_v10_1_Review.md | eFab | 1 | 3 |
| baseline/EoS_v10_1_Review.md | eFleet(kept) | 1 | 2 |
| baseline/EoS_v10_1_Review.md | eos-specs(kept) | 0 | 1 |
| baseline/EoS_v10_Engineering_Specification.md | eCAD-Hardware-Products | 1 | 0 |
| baseline/EoS_v10_Engineering_Specification.md | eCAD | 8 | 0 |
| baseline/EoS_v10_Engineering_Specification.md | eos-stack | 2 | 1 |
| baseline/EoS_v10_Engineering_Specification.md | eFab | 5 | 7 |
| baseline/EoS_v10_Engineering_Specification.md | eosllm | 2 | 2 |
| baseline/EoS_v10_Engineering_Specification.md | eSilicon | 2 | 0 |
| baseline/EoS_v10_Engineering_Specification.md | ePU | 2 | 0 |
| baseline/EoS_v10_Engineering_Specification.md | eFleet(kept) | 4 | 5 |
| baseline/EoS_v10_Engineering_Specification.md | eos-specs(kept) | 3 | 5 |
| baseline/capability-register.json | eCAD | 28 | 0 |
| baseline/capability-register.json | eos-stack | 1 | 0 |
| baseline/capability-register.json | eosllm | 1 | 0 |
| baseline/capability-register.json | eSilicon | 2 | 0 |
| baseline/capability-register.json | eFleet(kept) | 102 | 102 |
| baseline/capability-register.json | eos-specs(kept) | 24 | 24 |
| baseline/capability-register.md | eCAD | 24 | 0 |
| baseline/capability-register.md | eos-stack | 1 | 0 |
| baseline/capability-register.md | eosllm | 1 | 0 |
| baseline/capability-register.md | eSilicon | 2 | 0 |
| baseline/capability-register.md | eFleet(kept) | 71 | 72 |
| baseline/capability-register.md | eos-specs(kept) | 10 | 11 |
| baseline/component-catalog.md | eCAD | 5 | 0 |
| baseline/component-catalog.md | ePU | 1 | 0 |
| baseline/component-catalog.md | eFleet(kept) | 3 | 4 |
| baseline/component-catalog.md | eos-specs(kept) | 0 | 1 |
| baseline/hardware-engineering-reference.md | eCAD-Hardware-Products | 3 | 0 |
| baseline/hardware-engineering-reference.md | eCAD | 15 | 0 |
| baseline/hardware-engineering-reference.md | eFab | 2 | 2 |
| baseline/hardware-engineering-reference.md | eSilicon | 4 | 0 |
| baseline/hardware-engineering-reference.md | ePU | 1 | 0 |
| baseline/hardware-engineering-reference.md | eFleet(kept) | 2 | 3 |
| baseline/hardware-engineering-reference.md | eos-specs(kept) | 4 | 4 |
| baseline/source-reconciliation.md | eos-stack | 2 | 2 |
| baseline/source-reconciliation.md | eFab | 1 | 2 |
| baseline/source-reconciliation.md | eFleet(kept) | 0 | 1 |
| baseline/source-reconciliation.md | eos-specs(kept) | 1 | 2 |
| sources/eBuild_v2_source.md | eFab | 1 | 1 |

Remaining eFab, eos-stack and eosllm occurrences are "formerly", "create no eos-stack", historical-conflict or name-mapping wording. The eBuild source keeps its single eFab mention because it is a source record.

## capability-register.json field changes

All 292 entries and all IDs are kept. Only the `owner` field (and, for source A entries, the mirrored `v10.owner` field) changed. JSON formatting (2-space indent, UTF-8, trailing newline) is preserved.

| Section | Index | ID | Field | Before | After |
| --- | --- | --- | --- | --- | --- |
| source_a | 32 | C11 | `owner` | eSec; eCAD manufacturing process | eSec; ePhysicalAI-PCB-Hardware-Designs manufacturing process |
| source_a | 32 | C11 | `v10.owner` | eSec; eCAD manufacturing process | eSec; ePhysicalAI-PCB-Hardware-Designs manufacturing process |
| source_a | 119 | K04 | `owner` | eFleet registry; eCAD inventory metadata | eFleet registry; ePhysicalAI-PCB-Hardware-Designs inventory metadata |
| source_a | 119 | K04 | `v10.owner` | eFleet registry; eCAD inventory metadata | eFleet registry; ePhysicalAI-PCB-Hardware-Designs inventory metadata |
| source_a | 132 | L07 | `owner` | eCAD research + eos FPGA adapter | eFPGA research + eos FPGA adapter |
| source_a | 132 | L07 | `v10.owner` | eCAD research + eos FPGA adapter | eFPGA research + eos FPGA adapter |
| source_a | 135 | L10 | `owner` | eCAD manufacturing; eSec enrollment; ebuild | ePhysicalAI-PCB-Hardware-Designs manufacturing; eSec enrollment; ebuild |
| source_a | 135 | L10 | `v10.owner` | eCAD manufacturing; eSec enrollment; ebuild | ePhysicalAI-PCB-Hardware-Designs manufacturing; eSec enrollment; ebuild |
| hardware | 0 | HW01 | `owner` | eCAD | ePhysicalAI-PCB-Hardware-Designs |
| hardware | 2 | HW03 | `owner` | eCAD + eos-specs | ePhysicalAI-PCB-Hardware-Designs + eos-specs |
| hardware | 3 | HW04 | `owner` | eCAD + eos | ePhysicalAI-PCB-Hardware-Designs + eos |
| hardware | 4 | HW05 | `owner` | eCAD + eos | ePhysicalAI-PCB-Hardware-Designs + eos |
| hardware | 6 | HW07 | `owner` | eos/eCAD | eos/ePhysicalAI-PCB-Hardware-Designs |
| hardware | 8 | HW09 | `owner` | eCAD/eos | ePhysicalAI-PCB-Hardware-Designs/eos |
| hardware | 12 | HW13 | `owner` | eos + eCAD | eos + ePhysicalAI-PCB-Hardware-Designs |
| hardware | 15 | HW16 | `owner` | eFirmware/eCAD | eFirmware/ePhysicalAI-PCB-Hardware-Designs |
| hardware | 16 | HW17 | `owner` | eSec/eCAD | eSec/ePhysicalAI-PCB-Hardware-Designs |
| hardware | 20 | HW21 | `owner` | eCAD | ePhysicalAI-PCB-Hardware-Designs |
| hardware | 21 | HW22 | `owner` | eos/eCAD | eos/ePhysicalAI-PCB-Hardware-Designs |
| hardware | 25 | HW26 | `owner` | eCAD research | eFPGA research |
| hardware | 26 | HW27 | `owner` | eCAD research | ePhysicalAI-PCB-Hardware-Designs research |
| hardware | 27 | HW28 | `owner` | conditional eSilicon | conditional epu |
| hardware | 28 | HW29 | `owner` | conditional eSilicon/partner | conditional epu/partner |
| hardware | 29 | HW30 | `owner` | eCAD/EoSim | ePhysicalAI-PCB-Hardware-Designs/EoSim |
| refinements | 14 | V1007 | `owner` | eos/eCAD/eos-specs | eos/ePhysicalAI-PCB-Hardware-Designs/eos-specs |
| refinements | 21 | V1014 | `owner` | eAI/eosllm | eAI/eLLM |
| refinements | 24 | V1017 | `owner` | eos/eCAD/eAI | eos/ePhysicalAI-PCB-Hardware-Designs/eAI |
| refinements | 28 | V1021 | `owner` | eCAD/eos/domain lead | ePhysicalAI-PCB-Hardware-Designs/eos/domain lead |
| refinements | 29 | V1022 | `owner` | eCAD/eSec | ePhysicalAI-PCB-Hardware-Designs/eSec |
| refinements | 33 | V1026 | `owner` | eCAD/eAI research | epu/eAI research |
| refinements | 42 | V1035 | `owner` | eAI/eCAD | eAI/ePhysicalAI-PCB-Hardware-Designs |
| refinements | 43 | V1036 | `owner` | eos-stack/support | embeddedos-stack/support |

Total changed fields: 32.

## Markdown changes by file

### EoS_v10_1_Review.md

| Location | Change |
| --- | --- |
| row M06 | Problem and Direction redacted |
| row M17 | Problem and Direction redacted |
| row M17 | Priority cell redacted to "P0" |
| row M05 | Problem cell partly redacted |
| row M03 | Problem cell partly redacted |
| row M01 | annex note appended to Direction |
| Executive decision, after paragraph 2 | annex note added |
| work order row G1–G2 | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| work order row G9 | eCAD (EPU research) -> epu/eFPGA per ADR-206 |
| Executive decision, annex note | wording softened: audit re-examined items; architecture.md records status |

### EoS_v10_Engineering_Specification.md

| Location | Change |
| --- | --- |
| line 4 | organisation name normalised |
| Visual edition alignment note | annex note added (current repository count) |
| stack recipes paragraph | annex note added (composer resolved) |
| ADR-103 row | annex note appended |
| ADR-104 row | composer name updated to embeddedos-stack |
| row L1.H00 | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| row L1.H01 | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| row L1.H02 | eCAD research (ISA/cores) -> epu per ADR-206 |
| row L1.H04 | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| row L1.H05 | eCAD -> ePhysicalAI-PCB-Hardware-Designs; EPU research homes eFPGA/epu per ADR-206 |
| row L1.H06 | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| row L2.H10 | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| hardware tool families paragraph | ePU/eSilicon -> epu |
| §14 intro | annex note added |
| §14 table hardware row | eCAD-Hardware-Products -> ePhysicalAI-PCB-Hardware-Designs; FPGA/EPU split per ADR-206 |
| §14 table eos-specs row | annex note in name cell |
| §14 table composer row | eos-stack -> embeddedos-stack |
| §14 table eFleet row | status updated to deferred |
| §14 table epu row | ePU/eSilicon -> epu; eFPGA row added |
| §14 table www row | formatting: repository name in code span (markdownlint MD034) |
| AI memory paragraph | formatting: escaped asterisks (markdownlint MD037) |
| AI memory paragraph | formatting: escaped asterisks (markdownlint MD037) |

### capability-register.md

| Location | Change |
| --- | --- |
| row C11 | owner cell "eSec; eCAD manufacturing process" -> "eSec; ePhysicalAI-PCB-Hardware-Designs manufacturing process" |
| row K04 | owner cell "eFleet registry; eCAD inventory metadata" -> "eFleet registry; ePhysicalAI-PCB-Hardware-Designs inventory metadata" |
| row L07 | owner cell "eCAD research + eos FPGA adapter" -> "eFPGA research + eos FPGA adapter" |
| row L10 | owner cell "eCAD manufacturing; eSec enrollment; ebuild" -> "ePhysicalAI-PCB-Hardware-Designs manufacturing; eSec enrollment; ebuild" |
| row HW01 | owner cell "eCAD" -> "ePhysicalAI-PCB-Hardware-Designs" |
| row HW03 | owner cell "eCAD + eos-specs" -> "ePhysicalAI-PCB-Hardware-Designs + eos-specs" |
| row HW04 | owner cell "eCAD + eos" -> "ePhysicalAI-PCB-Hardware-Designs + eos" |
| row HW05 | owner cell "eCAD + eos" -> "ePhysicalAI-PCB-Hardware-Designs + eos" |
| row HW07 | owner cell "eos/eCAD" -> "eos/ePhysicalAI-PCB-Hardware-Designs" |
| row HW09 | owner cell "eCAD/eos" -> "ePhysicalAI-PCB-Hardware-Designs/eos" |
| row HW13 | owner cell "eos + eCAD" -> "eos + ePhysicalAI-PCB-Hardware-Designs" |
| row HW16 | owner cell "eFirmware/eCAD" -> "eFirmware/ePhysicalAI-PCB-Hardware-Designs" |
| row HW17 | owner cell "eSec/eCAD" -> "eSec/ePhysicalAI-PCB-Hardware-Designs" |
| row HW21 | owner cell "eCAD" -> "ePhysicalAI-PCB-Hardware-Designs" |
| row HW22 | owner cell "eos/eCAD" -> "eos/ePhysicalAI-PCB-Hardware-Designs" |
| row HW26 | owner cell "eCAD research" -> "eFPGA research" |
| row HW27 | owner cell "eCAD research" -> "ePhysicalAI-PCB-Hardware-Designs research" |
| row HW28 | owner cell "conditional eSilicon" -> "conditional epu" |
| row HW29 | owner cell "conditional eSilicon/partner" -> "conditional epu/partner" |
| row HW30 | owner cell "eCAD/EoSim" -> "ePhysicalAI-PCB-Hardware-Designs/EoSim" |
| row V1007 | owner cell "eos/eCAD/eos-specs" -> "eos/ePhysicalAI-PCB-Hardware-Designs/eos-specs" |
| row V1014 | owner cell "eAI/eosllm" -> "eAI/eLLM" |
| row V1017 | owner cell "eos/eCAD/eAI" -> "eos/ePhysicalAI-PCB-Hardware-Designs/eAI" |
| row V1021 | owner cell "eCAD/eos/domain lead" -> "ePhysicalAI-PCB-Hardware-Designs/eos/domain lead" |
| row V1022 | owner cell "eCAD/eSec" -> "ePhysicalAI-PCB-Hardware-Designs/eSec" |
| row V1026 | owner cell "eCAD/eAI research" -> "epu/eAI research" |
| row V1035 | owner cell "eAI/eCAD" -> "eAI/ePhysicalAI-PCB-Hardware-Designs" |
| row V1036 | owner cell "eos-stack/support" -> "embeddedos-stack/support" |

### component-catalog.md

| Location | Change |
| --- | --- |
| row Silicon/RTL | eCAD, conditional ePU -> epu/eFPGA/ePhysicalAI-PCB-Hardware-Designs per ADR-206 |
| row Interconnect | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| row Board | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| row Simulation/HIL | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| row Specifications/composer | composer named embeddedos-stack; specs home pointed to open decision 4 |
| row Fleet/cloud | status updated to deferred |
| "Mapping the 12 service families" paragraph | L hardware: eCAD -> ePhysicalAI-PCB-Hardware-Designs/epu/eFPGA per ADR-206 |

### hardware-engineering-reference.md

| Location | Change |
| --- | --- |
| §7 daemon/station table | eCAD -> ePhysicalAI-PCB-Hardware-Designs |
| §11 table, tree and closing paragraph | repository homes updated per ADR-206: boards -> ePhysicalAI-PCB-Hardware-Designs, RTL -> epu, fabric -> eFPGA, HAL -> eos hal/include/eos, composer -> embeddedos-stack, specs home -> open decision 4; eFPGA removed from the "do not create" list because it exists |
| row HW01 | owner cell "eCAD" -> "ePhysicalAI-PCB-Hardware-Designs" |
| row HW03 | owner cell "eCAD + eos-specs" -> "ePhysicalAI-PCB-Hardware-Designs + eos-specs" |
| row HW04 | owner cell "eCAD + eos" -> "ePhysicalAI-PCB-Hardware-Designs + eos" |
| row HW05 | owner cell "eCAD + eos" -> "ePhysicalAI-PCB-Hardware-Designs + eos" |
| row HW07 | owner cell "eos/eCAD" -> "eos/ePhysicalAI-PCB-Hardware-Designs" |
| row HW09 | owner cell "eCAD/eos" -> "ePhysicalAI-PCB-Hardware-Designs/eos" |
| row HW13 | owner cell "eos + eCAD" -> "eos + ePhysicalAI-PCB-Hardware-Designs" |
| row HW16 | owner cell "eFirmware/eCAD" -> "eFirmware/ePhysicalAI-PCB-Hardware-Designs" |
| row HW17 | owner cell "eSec/eCAD" -> "eSec/ePhysicalAI-PCB-Hardware-Designs" |
| row HW21 | owner cell "eCAD" -> "ePhysicalAI-PCB-Hardware-Designs" |
| row HW22 | owner cell "eos/eCAD" -> "eos/ePhysicalAI-PCB-Hardware-Designs" |
| row HW26 | owner cell "eCAD research" -> "eFPGA research" |
| row HW27 | owner cell "eCAD research" -> "ePhysicalAI-PCB-Hardware-Designs research" |
| row HW28 | owner cell "conditional eSilicon" -> "conditional epu" |
| row HW29 | owner cell "conditional eSilicon/partner" -> "conditional epu/partner" |
| row HW30 | owner cell "eCAD/EoSim" -> "ePhysicalAI-PCB-Hardware-Designs/EoSim" |
| line 7 heading | formatting: second H1 demoted to H2 (markdownlint MD025) |

### roadmap.md

| Location | Change |
| --- | --- |
| ## First 30 / 60 / 90 days | marked superseded by architecture.md §12.2 |

### source-reconciliation.md

| Location | Change |
| --- | --- |
| Spec authority row | annex note appended |
| Composer row | resolution updated to embeddedos-stack |

### sources/eBuild_v2_source.md

| Location | Change |
| --- | --- |
| Source register [S2], [S3] | internal document URLs withheld (public-safety) |
| title block | formatting: blank lines, emphasis-as-heading removed; provenance note added |
| 20 numbered section headings | formatting: H1 -> H2 (markdownlint MD025/MD001) |
| repository ownership table | formatting: code span (MD034) |

### Status block

Every Markdown file in this annex received the status block directly under its title. Files that still mention eFleet or eos-specs also received the "names kept" note. The status block states the package's single precedence rule: this edition governs the annex for repository names, counts and superseded plans; for any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is Accepted, and then the ADR governs. Annex notes that cited a review-plan row now cite proposed org ADR-206 instead.

## Files copied unchanged

| File | SHA-256 (identical to source package) |
| --- | --- |
| flow-matrix.csv | `aa665618db1b88b4f3a532ee9418131bcf09a631dd4c350bea594319a7c48e04` |
| source-inventory.json | `37ea81f1de929cd0f30f95d519cd5289406662cec5d6d8b303b8be7e2e151b0f` |
| contracts/media-buffer-draft.json | `0cfac766b871e98413b4238bfce16451b480b17645049d7ef26897e8b22ed12b` |
| contracts/model-bundle-draft.json | `ebf9c2b323f599741ab7ecc5d0c6ec1455cd54404ce2d86fc735c9cf44826bd8` |
| contracts/observation-draft.json | `2ee06a57adca80d8c9c9f6409ce498f337b1ce6f5860993ab05e90622c137829` |
| contracts/profile-draft.json | `e924e2342d16b8bc2cea9902c8d680601104d290f7e882941e8a2e2e01f3a3cf` |
| contracts/release-support-draft.json | `ba6cad5708d197dd5b2aa9190056588e372126bc68fc0f09a939af72e5443f32` |
| contracts/request-result-draft.json | `986cf4ebbb0151f85b1cc58c4e68bdda138f7a38b603b329cc04146ceddc6d46` |
| diagrams/01-system.mmd | `56a9d3d5ffb81afa4e8ba9888a73581e3e5d791b13d961098e9912012c0093f3` |
| diagrams/02-hardware.mmd | `ee662e28862abd260b5a379514194747cac0ff8223d7d0deb2c54a6f56cd2571` |
| diagrams/03-storage.mmd | `5be085fb0c0974ce8aed4ebdaf2499cba86694958e44aeb8f939bc70c2440b5b` |
| diagrams/04-daemon-readiness.mmd | `7f2b02add153627ec84bd08525ebaa77699af6036eadebed02f308df91a7b63f` |
| diagrams/05-update.mmd | `41b42a156d3e9d556e3a16361eedcaa0ef8f313300e63d8293938544f2b1050b` |
| diagrams/06-control-authority.mmd | `ffd4e97a6662b6dbf6677b1e5d58a10e340034baedad6e4d4ec098c03ff1064e` |
| diagrams/07-engineering.mmd | `9256db40afa7e56e65c0a284e8922bb2bce9d31a0abaebefa6ab103f47fb5501` |
| diagrams/08-gates.mmd | `4fcb8d4b88d8aa6bf0592a9321f07a0f1f4969836abd1453c4f757fce036dd4b` |

`source-inventory.json` in this directory is the original v10 input inventory (S01 to S11), kept unchanged. The merged, recomputed inventory is [sources/source-inventory.json](../sources/source-inventory.json).

## Not verified

- Field-by-field agreement between `capability-register.md` and `capability-register.json` was not re-checked beyond the owner cells changed here.
- Mermaid files in `diagrams/` were copied unchanged and were not re-rendered; corrected diagrams live in [../diagrams/](../diagrams/).
- The S01 to S11 input files are not shipped, so their original hashes cannot be re-verified from this package.
