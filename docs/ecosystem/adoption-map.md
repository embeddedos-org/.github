# EoS v10.2.1 adoption map (all 33 repositories)

- Author: EmbeddedOS (EoS) Research Foundation
- Date: 2026-12-15
- Status: **Proposed.** Each row is a proposal for the repository's maintainers. Nothing in this table is ratified, and no row claims that an action has been done.

This map tells each repository what it ratifies, which architecture documents it adds, which backlog items it owns and which adoption actions this edition asks of it. The five adoption steps are in the [package README](README.md#how-a-repository-adopts-this-design). Terms are defined in [glossary.md](glossary.md).

## Sources for each column

| Column | Source |
| --- | --- |
| Audited maturity | Phase 1 audit of 2026-12-15 ([audit-2026-12/README.md](../../audit-2026-12/README.md)), 30 of 33 repositories, organisation maturity scale. The audit ran twice and reports run-to-run variance in security findings. |
| ADRs | The register in [decisions/README.md](../../decisions/README.md). "R" means the repository must merge a ratification record for the ADR to become Accepted; a clause in brackets limits the ratification to that clause. "ref" means the repository adds a reference record and owns its local consequences. |
| Architecture documents | Organisation engineering standard and [architecture-template.md](architecture-template.md). Every repository needs `docs/architecture/` with README, SYSTEM-OVERVIEW, COMPONENT-DESIGN, DATA-FLOW, DEPENDENCY-GRAPH, EXECUTION-FLOW, ERROR-HANDLING and SECURITY-ARCHITECTURE (each with Mermaid diagrams), plus an ADR directory. |
| Backlog items owned | Every item in [backlog/ecosystem-backlog.yaml](backlog/ecosystem-backlog.yaml) whose `owner_repo` names the repository. Many items are shared; the backlog lists all owners of each item. |
| Key adoption actions | Direct source checks of each repository's default branch on 2026-12-15 and the public Phase 1 audit report, restricted to public, non-sensitive facts. Audit IDs are only those printed in the public audit report. |

Architecture document variants used below:

| Variant | Meaning |
| --- | --- |
| Full set | All eight files, seeded where noted from named sections of [architecture.md](architecture.md). |
| Standard set | All eight files, written from the repository's own code and scaled to its size. |
| Short variant | All eight files kept brief, because the repository has little or no code yet; each file states scope, status and the decisions that govern it. |

Security rule for every row: Components with open private security findings (tracked via private advisories, EI15) cannot enter a profile until those findings are fixed or owner-accepted; the Phase 1 audit report lists counts per repository. No row in this table marks individual repositories.

## Adoption table

| Repository | Role | Audited maturity | ADRs: ratify (R) / reference (ref) | Architecture documents | Backlog items owned | Key adoption actions |
| --- | --- | --- | --- | --- | --- | --- |
| ebuild | Engineering control plane (EP0-EP6) | Beta | R: 201, 202, 203, 204, 205, 208; ref: 209 | Full set; [architecture.md §3](architecture.md#3-engineering-plane-ebuild-and-eostudio) seeds COMPONENT-DESIGN and EXECUTION-FLOW; correct `docs/architecture.md`, which says 18 commands while the CLI has 35 (EI17) | EB:B01, EB:B02a, EB:B02b, EB:B03, EB:B04, EB:B05, EB:B06, EB:B07, EB:B08, EB:B09, EB:B11, EB:B12, EB:B13, EB:B14, EB:B15, EB:B16, EB:B17, EI03, EI04, EI06, EI07, EI08, EI11a, EI16, EI17, EI21, EI22 | Release, gate, pinning and claim actions, listed per item below the table |
| embeddedos-stack | Composer: component locks, profiles, coherent release records | Alpha | R: 203, 209, 210; ref: 204, 206, 208 | Full set; start an ADR log (none today) (EI17) | EI01, EI02, EI08, EI12, EI17, EI18 | Correct "private" wording (the composer is public); pin authority v0.1.0 or v3.0.0 (open decision 2); superproject configure-and-build job in `ci.yml`; green unified build (ES-02, ES-03); efab toolkit relocation (open decision 5); `ecosystem.json` from 29 to 33 repositories, or derived (open decision 1); CODEOWNERS; artifact quota (EI18) |
| ePhysicalAI-PCB-Hardware-Designs | Hardware facts, ECAD and MCAD engines, V0-V4 validation receipts | Alpha | R: 205, 206; ref: 208, 209 | Full set; [architecture.md §4.1](architecture.md#41-separate-design-validation-generation-and-production) seeds SECURITY-ARCHITECTURE (EI17) | EB:B02b, EB:B08, EB:B09, EI03, EI07, EI10, EI13, EI16, EI17, EI25 | Drive one product to gate-mode PASS (0 of 125 pass today, EPHYS-003); gate CI job; `kicad-cli` in CI; datasheet claim lint (EPHYS-001, EI16); producer eligibility honours `execution_complete`; rights labels per design (EI03); EnviroSense hardware entry (open decision 6) |
| epu | Processor cores and RTL research | Experimental | R: 206; ref: 209 | Short variant; extends the existing `docs/architecture/`; add an ADR log and CODEOWNERS | EB:B17, EI13 | Owns processor cores; keeps a research-only label; not a blocker for EnviroSense |
| eFPGA | FPGA fabric research | Experimental | R: 206 | Short variant; extends the existing `docs/architecture/`; cite local records as EFPGA-001 to EFPGA-009 | EB:B17, EI13, EI21 | Consume the epu roadmap by pin; RTL simulation in CI (EFPGA-1) |
| eos | Runtime, HAL, drivers and current home of net, crypto, security, OTA and package code | Alpha | R: 207; ref: 203, 205, 206, 209 | Full set; [architecture.md §5.2](architecture.md#52-communication-matrix-and-safe-authority) seeds DATA-FLOW; keep `docs/adr` (ADR-012 to ADR-019); publish or mark ADR-001 to ADR-011 missing (EI17) | EB:B12, EI05, EI08, EI09, EI13, EI17, EI19, EI23, EI26 | Accept or revise eos ADR-017 and ADR-019; boot-parameter reader (M02, EC15, EI05); HAL v2 requirement (no backlog ID allocated in this edition); MQTT (eos#268, eos ADR-014) before EI09; persistent filesystem choice; current-location notes for net, crypto, security, OTA and package code; gateway base units (EI19) |
| eBoot | Boot, install, recovery; producer of the boot-handoff record (EC15) and image header (EC16) | Alpha | R: 205 (image-format clause), 207 (boot-handoff clause); ref: 206, 209 | Standard set; keep `docs/adr` (ADR-020 to ADR-022) (EI17) | EI05, EI16, EI17, EI20, EI21, EI23 | Keep the handoff record (EC15) and image header (EC16) frozen with shared good and bad vectors until the EI05 ADR, decided jointly by eBoot, eos and eFirmware, names one authority for each; linker placement for the handoff record; one owner for flashing among `eflash.py`, `ebuild flash` and `eosim hil flash` (EI21); boot vectors referenced from EI05; correct compliance documents (EBOOT-001, EBOOT-002, EI16) |
| eFirmware | Firmware update and image handling | Alpha | R: 205 (image-format clause); ref: 207, 209 | Full set (EI17) | EI05, EI10, EI17, EI19, EI20 | Parse the v2 image header or freeze v1 explicitly (EC16, EI05); first tagged release; correct the README format claim |
| eIPC | Inter-process communication framing (EC10 interim) | Alpha | ref: 203, 207 | Full set | EI09, EI16, EI21 | C SDK parity with the Go implementation (test coverage and interoperability); label `eipc-server` a demo; decide whether the broker, registry, health, policy and audit services stay transport-local or move to eSec or eDB (EI21); EC10 interim framing; correct the compliance claim (EIPC-02, EI16) |
| eNet | Networking design record | Experimental | ref: 207 | Short variant (docs only) | none | Design record; code stays in `eos/net` until the move criteria are met; MQTT prerequisite is eos#268 |
| eSec | Security policy (implementation lives in eos today) | Experimental | R: 207 | Short variant now; full set when code lands (EI17) | EI03, EI09, EI10, EI14, EI17, EI19 | Owner role becomes "eos security maintainers (implementation) plus eSec (policy)"; trust and audit units (EI19); CODEOWNERS; eSec#5 decision |
| eAI | Tensor and model admission (L7) | Experimental | ref: 207, 208 | Full set | EB:B17, EI09, EI13, EI16, EI20, EI26 | Model admission with no stub success for unbuilt backends and digest plus signature on load (EI20); eAI contains field-protocol, agent, secure-boot, update, BCI and LLM-catalogue code that EI20 moves to their owners (EI20); remove the unsupported compliance claim (EAI-01, EI16) |
| eLLM | Text generation (L7), planned binding | Alpha | ref: 207 | Standard set; add CODEOWNERS (none today) | EI20 | Status "planned binding"; EC11 adapter under EI20 |
| eDB | Host storage, event outbox, observations (L6) | Alpha | ref: 207 | Full set | EI09, EI18, EI19 | Provenance, outbox and power-loss work; library mode only; identity delegated to eSec; encryption at rest is not verified |
| eFlow | Dataflow authoring today; durable tasks (target) | Alpha | ref: 207 | Full set | EI14, EI20 | Row narrowed to the current role (v0.1.0 host-only authoring); generated device code is a Z0 artifact; receives agent code from eAI (EI20); gateway durable-workflow owner is open decision 9 |
| eVera | Optional local-first agent user interface (L8); active (decision of 2026-12-15) | Alpha | ref: 207 | Full set | EI14 | Normal profile and security rules apply; enters a profile only through EI14 containment; the `.github` canon check is changed to stop forbidding the name |
| eNI | Neural interface and BCI owner | Experimental | ref: 207 | Standard set | EI20 | Stimulation stays simulated unless separately approved; single BCI owner, receiving the eAI `bci/` code (EI20) |
| eSyncBridge-Agents | Optional external agent and connector bridge | Alpha | ref: 207 | Standard set | EI14 | No tags yet; connector credential scoping not verified; containment under EI14 |
| EoSim | Simulation and HIL integration | Alpha | R: 208; ref: 201, 204, 205, 206, 209 | Full set (EI17) | EB:B11, EB:B12, EB:B16, EI04, EI08, EI16, EI17, EI21, EI22 | Unexpected timeout returns non-pass in both engine backends and the inverted test is fixed (M04, EI04); real QEMU or Renode boot job (EI22); record MCP, REST and HIL surfaces; green release (EOSIM-01); correct the compliance claim (EOSIM-04, EI16) |
| EoStudio | Editing and workspace experience; Web Lab and PhysicalAI-CAD proposed | Experimental | ref: 201, 202, 204, 205 | Full set (EI17) | EB:B10, EI07, EI11a, EI11b, EI17, EI18, EI21, EI25 | CLI smoke test over all commands (EOSTUDIO-05); build dispatcher moves to ebuild adapters (EI21); PhysicalAI-CAD marked proposed (EI07, EB:B10); evidence storage hygiene (EI18) |
| eApps | Domain applications (L10) | Experimental | ref: 203 | Standard set | EI21 | Replace vendored copies with pinned refs; add digest, signature and compatibility fields (EI21) |
| eBrowser | Optional operator browser (L9) | Alpha | ref: 207 | Standard set | EI24 | Isolation is labelled a requirement, not implemented; split the JavaScript subprojects (EI24) |
| eOffice | Optional office applications (L9) | Experimental | ref: 207 | Standard set | EI21 | Identity to eSec, storage to eDB, AI to eAI (EI21) |
| eos-health | Health domain package (L10), research | Experimental | ref: 206, 208 | Standard set (only `.gitkeep` today) | EI16, EI18 | Remove "Production Ready" and regulatory claims (EH-01, EH-03, EI16); register hardware in ePhysicalAI-PCB-Hardware-Designs; OTA through eFirmware and eBoot; CI and media hygiene (EI18) |
| eos-aero | Aerospace domain package (L10), research | Experimental | ref: 206, 208 | Standard set | none | Same as eos-health: remove unsupported claims, register hardware, OTA through eFirmware and eBoot |
| .github | Org governance: ADR register, CI policy, canon check, inventory | Beta | R: 205; ref: 208, 210 | Standard set; holds the canonical standards and the [architecture template](architecture-template.md) | EB:B13, EB:B18, EI01, EI04, EI06, EI10, EI15, EI16, EI18 | Hosts the org ADR register; reconcile `repositories.json` to 33 repositories with an owner field (GH-02, EI01, open decision 1); change the canon check to stop forbidding eVera; claim-evidence check in the shared `docs.yml` lane (EI16); runs the EI15 private-advisory track |
| embeddedos-org.github.io | Public portal | Beta | ref: 203, 204 | Standard set | EB:B06, EI11b | Generate stacks pages from embeddedos-stack; eFab links to `embeddedos-stack/blob/master`; drop copied claims; portal generator owner (open decision 7) |
| `www.embeddedos.org` | Website (private repository) | Beta | ref: 203, 204 | Standard set | EB:B10, EI11b | Web Lab on a path other than `/cad/` (open decision 3); content security policy and WebAssembly rules; no third-party analytics on the lab; restore stack sync; fix CI (WWW-1); named security owner for the site back end |
| eBooks | Books | Experimental | ref: 204 | Short variant | EI11b | Scaffold label; move the books in or drop co-ownership; fix `SUMMARY.md` |
| embeddedos-org | Organisation-level repository | Alpha | ref: 203 | Short variant | EI01 | Not the inventory today (open decision 1); merge or retire the undeployed portal copy; fix failing tests; fix "private" wording |
| eSkill-Pilot, issue-tracker, standup | Org tooling; out of ecosystem scope until scoped | Not audited (README and GitHub metadata only) | none | None until scoped | none | Explicit scope decision; eSkill-Pilot needs a licence decision (no LICENSE file); issue-tracker's `update.yml` is outside the workflow allowlist and needs an exemption or a rename; both dashboards are operations tooling with no status authority |

ebuild key adoption actions, each with its backlog item:

- Reconcile the Python floor and version metadata (EB:B01).
- Pinned-by-default builds and `layers/*` pins (EB:B01).
- Gate inventory across every protected entry point under ebuild#156 (EB:B02a).
- One lock file (EB:B03).
- One green release whose tag equals the package version (EBUILD-002), with workflows moved onto the allowlist (EI06).
- Remove unsupported compliance claims (EBUILD-001) (EI16).

## Notes

- **ADR directories.** eos and eBoot keep `docs/adr/`; every other repository records ratifications in `decisions/`. Composition ADRs (ADR-203, ADR-209 and ADR-210) are ratified in embeddedos-stack. The eFPGA local series is cited as EFPGA-001 to EFPGA-009 so that it does not collide with the organisation range.
- **First wave of architecture documents.** EI17 covers ebuild, ePhysicalAI-PCB-Hardware-Designs, EoSim, EoStudio, embeddedos-stack, eos, eBoot, eFirmware and eSec. The Phase 1 audit found no repository with a complete document set.
- **Repositories without backlog items.** The three tooling repositories own no item in this edition. eBrowser owns EI24; eNet and eos-aero gained items (EI31, EI33) from the repository architecture-document pass of 2026-12-15.
- **Owners.** Named owners and backups per repository, and the release reviewer, are open decision 7. Every `backup_owner` in the backlog is null, meaning "to be decided at G0".
- **Open decisions** that change rows in this table: 1 (inventory authority), 2 (eai-edge pin), 3 (Web Lab path), 4 (contract and schema home), 5 (efab toolkit), 6 (first physical boards), 7 (owners), 8 (`developer-stack` versus `devkit`) and 9 (gateway workflow owner). See [open-decisions.md](open-decisions.md).
