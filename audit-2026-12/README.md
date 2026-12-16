# EmbeddedOS (github.com/embeddedos-org): Organization-Level Phase 1 Audit Report

## 1. Scope and method

| Item | Value |
| --- | --- |
| Date | 2026-12-15 |
| Repositories audited / total | 30 / 30. The total is the live count from `gh repo list embeddedos-org`, as reported in the `.github` audit. |
| Mode | Read-only. Auditors used throwaway worktrees and virtualenvs at the audited SHA. Nothing was pushed, flashed, tagged or released. Two side effects were reported. In ebuild, a reused `/tmp` venv now points at a removed worktree. In eOffice, removal of a `/tmp` worktree had not finished when the audit was returned. |
| Local environment | macOS arm64 (Apple Silicon), AppleClang, Python 3.9 / 3.12 / 3.13 / 3.15 depending on the repo, Node v26.12.1. |
| What counted as evidence | One of: a command run locally at the audited SHA with quoted output, a file:line reference, a `gh` API or `gh run list` result, or a CI log excerpt. Anything else is labelled "unverified" or "NOT RUN". |
| What this report is | A summary of the per-repository auditor claims. PASS / FAIL / PARTIAL / NOT RUN / NOT APPLICABLE / NONE are copied exactly as each auditor reported them. |
| Independent check | The maintainers' agent re-checked 14 P0 findings against source at the default branch (git show / git grep at the cited lines, plus a re-run of the embeddedos-org suite: `TOTAL: 328 tests \| 31 failures`). All 14 were confirmed. Other findings were not re-checked. |
| Run variance | The audit was run twice. Most findings agree, but the second run reported some P0/P1 security findings the first did not, and vice versa. Counts below are from the second run; the private security record keeps the union of both runs. |
| What was not run (summary) | Real hardware. Cross-compilers (arm-none-eabi, Xtensa, RISC-V). QEMU and Renode. libFuzzer (Apple clang has none). Headless Chromium and Playwright, because Chromium cannot launch in the session. Docker. PHP. pwsh. Zephyr and nRF5 SDKs. KiCad, Freerouting, iverilog and verilator. Windows and Linux native runs, for which only CI conclusions are available. See section 8. |

## 2. Organization metrics

| Metric | Value |
| --- | --- |
| Repository coverage | 30 / 30 audited. Every default branch is `master` except eos-health, which uses `main`. |
| Architecture docs | **Complete: 0. Partial: 28. Missing: 2** (eos-health has only `docs/architecture/.gitkeep`; eBooks has none). No repo has the full standard `docs/architecture/*` set of 8 files. Mermaid diagrams appear in 6 repos: eos 6, eIPC 6, ebuild 8, eVera 7, eApps 3, eDB 1. ADR-style records exist in eos (`docs/adr` 012–019), eBoot (`docs/adr` 020–022) and eFPGA (`decisions.md`). |
| CI/CD on default branch | Primary CI workflow: **passing 27, failing 2, missing 1**. The 2 failing are embeddedos-stack (artifact quota) and `www.embeddedos.org` (red since 2026-10-31). The missing one is eBooks, which has no workflows. Of the 27 passing, 14 also have another workflow that is failing, has never succeeded, or was disabled after failing: eos, eBoot, eIPC, ebuild, eAI, eNI, eApps, eDB, eBrowser, eOffice, EoSim, EoStudio, embeddedos-org.github.io, embeddedos-org. One green result is masked (embeddedos-org) and one job is a false green (eNI build-arm). |
| Compilation | **Pass 21. Fail 1. Not run 1. N.A. 7.** The fail is `www.embeddedos.org`: the local prerender could not launch Chromium, while CI prerendered 143/143 routes. The not run is eFPGA (no iverilog). N.A.: .github, embeddedos-org, eSec, eNet, eFlow, epu, eBooks. Two PASS results carry caveats: eVera's wheel builds but cannot be imported, and eos-health has no buildable device firmware image. |
| Tests | **Pass 22. Fail 2. Partial 5. Not run 0. None 1.** Fail: embeddedos-org, `www.embeddedos.org`. Partial: eBoot, eApps, embeddedos-org.github.io, eos-health, eFPGA. None: eBooks. |
| Security findings (auditor-flagged sensitive) | **42 total: P0 8, P1 12, P2 16, P3 6, across 24 repos.** One P0 counted here is flagged sensitive but is not a code vulnerability. All defects across all categories: 341 (P0 24, P1 87, P2 143, P3 87). |
| Memory-safety tooling | Applicable repos (compiled C/C++): 11. These are eos, eBoot, eIPC (C SDK), ebuild (vendored C), eAI, eNI, eApps, eBrowser, eLLM, eFirmware, eos-health. **Sanitizers in an active per-PR CI job: 2/11** (eApps, eFirmware). eLLM runs sanitizers only in tag builds. eos, eBoot and eNI have sanitizer jobs only in disabled workflows. **Fuzz harnesses present: 5/11** (eos, eBoot, eIPC, eBrowser, eLLM). Fuzzing that runs and can fail in CI: 1/11 (eBoot, 5 s per target). eBrowser's weekly fuzzing swallows crashes, eIPC runs seed corpora only, and eos and eLLM do not run their harnesses in CI. |
| Portability (verified platforms) | **Hardware: 0 repos with verified hardware evidence.** The eos ESP32 output was pasted text and is marked unverified. Local evidence: macOS arm64 only. eIPC also cross-built Go for Windows and armv7 locally. CI-conclusion evidence only: Linux/macOS/Windows matrices (eos, eBoot, ebuild, eDB, eBrowser, EoSim, EoStudio, eFirmware, eSyncBridge-Agents), ARM Cortex-M4 cross-compile (eBoot, eAI), and QEMU Cortex-M3/M33/ESP32 (eos, not reproduced locally). No real QEMU or Renode boot was observed for EoSim. eNI's ARM CI job builds nothing. |
| Documentation | **62 contradicted README/documentation claims across 26 repos.** Top-level README status sections were often reported as accurate and candid. The contradictions sit mostly in secondary docs: `docs/compliance`, release titles, websites, catalog data and datasheets. |
| Release readiness (assessed maturity) | **RC/Stable 0. Beta 4** (.github, ebuild, embeddedos-org.github.io, `www.embeddedos.org`). **Alpha 14** (eos, eBoot, eIPC, eDB, eBrowser, EoSim, ePhysicalAI-PCB-Hardware-Designs, embeddedos-stack, eLLM, embeddedos-org, eSyncBridge-Agents, eVera, eFirmware, eFlow). **Experimental 12** (eAI, eNI, eApps, eOffice, EoStudio, eos-health, eos-aero, eSec, eNet, epu, eFPGA, eBooks). Release workflows failed on their recent tag runs in 11 repos. 15 repos have a GitHub release titled "Production Ready" or "Production Release". Packages advertised on PyPI are absent for ebuild and EoSim (HTTP 404). |

## 3. Per-repository summary

| Repo | Languages | Build | Tests | CI (default branch) | Architecture docs | Assessed maturity | P0/P1/P2/P3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| .github | Python, Actions YAML | NOT APPLICABLE | PASS | green | partial (README/AGENTS; 0 diagrams) | Beta | 0/3/6/2 |
| eos | C11, CMake, Python | PASS | PASS | main green; release failing every tag; nightly/weekly failing, then disabled | partial (docs/architecture.md, ADR-012..019, 6 Mermaid in wiki) | Alpha | 1/4/5/4 |
| eBoot | C11, Python | PASS | PARTIAL | main green; release failing every tag; nightly/weekly disabled | partial (architecture.md, threat model, ADRs; 0 Mermaid) | Alpha | 2/4/7/3 |
| eIPC | Go, C11 | PASS | PASS | main green; release failing every tag | partial (architecture.md, 6 Mermaid) | Alpha | 2/3/4/3 |
| ebuild | Python, C (vendored) | PASS | PASS | main green; release 26/30 failed; nightly/weekly disabled | partial (architecture.md, 8 Mermaid in wiki) | Beta | 1/3/7/5 |
| eAI | C11, Python | PASS | PASS | main green; book-build failing; release failing; nightly/weekly disabled | partial (CODE_STRUCTURE.md; 0 Mermaid) | Experimental | 1/4/7/4 |
| eNI | C11, Python, TS, Rust | PASS | PASS | main green (ARM job false green); release broken; nightly/weekly disabled | partial (ARCHITECTURE.md, partly inaccurate) | Experimental | 2/4/5/3 |
| eApps | C11, Python, Dart, JS | PASS | PARTIAL | main green; Mobile Platform Tests never passed | partial (architecture.md, 3 Mermaid) | Experimental | 1/7/5/1 |
| eDB | Python, TS/React | PASS | PASS | main green; release 10/10 failed | partial (architecture.md, 1 Mermaid) | Alpha | 2/3/3/3 |
| eBrowser | C11, TS | PASS | PASS | main green; release never succeeded | partial (architecture.md; 0 Mermaid) | Alpha | 2/4/6/3 |
| eOffice | TS/React | PASS | PASS | main green; release and desktop builds failing; CodeQL/Scorecard disabled | partial (architecture.md, stale) | Experimental | 1/7/6/1 |
| EoSim | Python | PASS | PASS | main green; release and book-build failing on tags | partial (architecture.md, drifted) | Alpha | 0/5/6/3 |
| EoStudio | Python | PASS | PASS | main green; release/video/book failing; nightly/weekly failing, then disabled | partial (architecture.md describes absent modules) | Experimental | 0/7/5/3 |
| ePhysicalAI-PCB-Hardware-Designs | Python, KiCad data, Verilog | PASS | PASS | green | partial (contract/design docs) | Alpha | 1/3/4/2 |
| embeddedos-stack | Python, JS, Bash | PASS | PASS | CI failing (artifact quota); unified-build 0/283 successful | partial (74-line note) | Alpha | 0/5/6/3 |
| eLLM | C99, TS | PASS | PASS | green | partial (architecture.md, threat model partly inaccurate) | Alpha | 1/4/5/3 |
| embeddedos-org.github.io | HTML/CSS/JS, Python | PASS | PARTIAL | deploy green; health-check failing since 2026-10-12; ci.yml never runs on master | partial (README) | Beta | 0/3/5/3 |
| embeddedos-org | HTML/CSS/JS, Python | NOT APPLICABLE | FAIL | CI green only because masked; health-check intermittently failing | partial (README/AGENTS) | Alpha | 1/2/6/4 |
| `www.embeddedos.org` | TS/React, PHP | FAIL (local Chromium; CI prerender passed) | FAIL | failing on every master push since 2026-10-31 | partial (README/AGENTS, decision log) | Beta | 0/3/5/2 |
| eSyncBridge-Agents | Python, JS, PowerShell | PASS | PASS | green | partial (ARCHITECTURE.md, V2, DESIGN.md) | Alpha | 0/0/7/3 |
| eos-health | C, Python, TS | PASS (host tests + web; no device image) | PARTIAL | green (C host tests only) | missing (.gitkeep only) | Experimental | 3/3/4/3 |
| eos-aero | TS, Python, C++ sketches | PASS | PASS | green | partial (app spec) | Experimental | 0/1/5/2 |
| eVera | Python, JS/TS | PASS (wheel unusable) | PASS | green | partial (architecture.md, 7 Mermaid) | Alpha | 3/4/3/1 |
| eFirmware | C11 | PASS | PASS | green | partial (README) | Alpha | 0/0/6/3 |
| eSec | Markdown, Python | NOT APPLICABLE | PASS | green | partial (README) | Experimental | 0/0/1/3 |
| eNet | Markdown, Python | NOT APPLICABLE | PASS | green | partial (design docs) | Experimental | 0/0/1/4 |
| eFlow | Python | NOT APPLICABLE | PASS | green | partial (dataflow-design.md) | Alpha | 0/0/4/4 |
| epu | Python, JSON | NOT APPLICABLE | PASS | green | partial (docs/architecture/design.md) | Experimental | 0/0/4/3 |
| eFPGA | Python, SystemVerilog | NOT RUN | PARTIAL | green (RTL not exercised) | partial (master-design.md, ADRs, 5 DOT diagrams) | Experimental | 0/1/3/4 |
| eBooks | Markdown, YAML | NOT APPLICABLE | NONE | missing (no workflows) | missing | Experimental | 0/0/2/2 |

## 4. Cross-cutting findings

| # | Finding | Repos affected |
| --- | --- | --- |
| 1 | **Duplicated generic standards template** (`eos-ai-scaffold`: QUALITY, TESTING, VERIFY, SECURITY-STANDARDS, MODES, HANDOFF, ORCHESTRATION, `.ai/*.md`). The eBoot audit found QUALITY.md md5-identical across 19 repos. MEMORY.md and TASKS.md are mostly empty templates. | 22: eos, eBoot, eIPC, ebuild, eAI, eNI, eApps, eDB, eBrowser, eOffice, EoSim, EoStudio, ePhysicalAI, embeddedos-stack, eLLM, embeddedos-org.github.io, embeddedos-org, `www.embeddedos.org`, eos-health, eos-aero, eVera, eFirmware (eFirmware lacks SECURITY-STANDARDS.md). Absent in .github, eSyncBridge-Agents, eSec, eNet, eFlow, epu, eFPGA, eBooks. |
| 2 | **Standard `docs/architecture/*` set missing, no ADRs in most repos** | All 30 (0 complete). |
| 3 | **Actions pinned by tag or branch rather than SHA** | Majority tag/branch-pinned: 26 repos. Mostly SHA-pinned: eos, ebuild, eos-health. No workflows: eBooks. `@master` references: install-eosim@master (eBoot, eAI, eApps), reusable server-json@master (EoSim, eLLM, eFlow), approval/guard@master (eFirmware, eFlow). |
| 4 | **Missing lockfiles for shipped or CI dependencies** | Python unlocked: .github, eBoot, ebuild, eAI, eNI, eApps, eDB, EoSim, EoStudio, ePhysicalAI (main requirements), embeddedos-stack, eos-health, eos-aero, eVera, eFlow. npm unlocked or out of sync: eNI, eApps, eBrowser, eOffice (extensions/e2e), eLLM, eVera, eos-health (JS SDK). Cargo: eNI. C dependencies on a moving branch (LVGL): eApps, eBrowser. |
| 5 | **"Production Ready" or "Production Release" release titles contradict the evidence** | 15: eos, eBoot, eIPC, ebuild, eAI, eNI, eApps, eDB, eBrowser, EoStudio, ePhysicalAI, embeddedos-stack, eLLM, embeddedos-org.github.io, embeddedos-org. |
| 6 | **False compliance, certification or safety documents.** Several were copied from eos, with traceability matrices citing `kernel/src/task.c` and other files that do not exist. | eos, eBoot, eIPC, eAI, eNI (copied ISO docs); ebuild (IEC 61508/ISO 26262 "compliant" template); ePhysicalAI and eos-health (medical datasheets); EoSim (ISO labels on trackers). |
| 7 | **Broken release paths and disagreeing version sources** | Release failing on recent tags: eos, eBoot, eIPC, ebuild, eAI, eNI, eDB, eBrowser, eOffice, EoSim, EoStudio. Never released (no tags): eSyncBridge-Agents, eFirmware. Version disagreement: eos, eBoot, eIPC, ebuild, eAI, eNI, eDB, eBrowser, eOffice, EoSim, EoStudio, embeddedos-stack, eLLM, embeddedos-org.github.io, embeddedos-org, ePhysicalAI (tag order goes backwards). |
| 8 | **Scheduled workflows disabled after failing.** Sanitizers and valgrind lived only in these workflows. | nightly/weekly disabled: eos, eBoot, eIPC, ebuild, eAI, eNI, EoStudio. CodeQL/Scorecard disabled for inactivity: eAI, eOffice, EoStudio. |
| 9 | **Checks masked so they cannot fail** (or-true, continue-on-error, suppressed errors) | .github (cppcheck), eos (cppcheck), eNI (build-arm), eBrowser (fuzz/valgrind/cppcheck), embeddedos-stack (ruff/mypy, 58 masked steps), embeddedos-org (tests), embeddedos-org.github.io (lint/Lighthouse), ePhysicalAI (ruff/mypy), eVera (ruff/mypy), eDB (pip-audit/bandit), EoSim (pip-audit), EoStudio (nightly pytest), eOffice and eIPC (Dockerfile builds), eApps (mobile gate), eAI (QEMU workflows skip). |
| 10 | **100% coverage targets that no gate enforces** | .github, eos, eBoot, eIPC, ebuild, eAI, eNI, eApps, eBrowser, eOffice, EoSim, EoStudio, ePhysicalAI, eLLM (measures its own test files), embeddedos-org.github.io, embeddedos-org, eVera (4 conflicting configs). |
| 11 | **Tautological or placeholder tests counted as passing** | .github, eos, eBoot, eIPC, eApps, eBrowser, eOffice, embeddedos-stack, eLLM. |
| 12 | **Static analysis configured but not run, or not blocking** | clang-tidy installed but never invoked: eos, eBoot. No C static analysis in CI: eAI, eIPC (C SDK), eLLM, eFirmware (clang-tidy/cppcheck absent). |
| 13 | **Fuzz harnesses present but not effective in CI** | eos (not run), eBoot (5 s per target), eIPC (seed only), eBrowser (crashes swallowed), eLLM (CI jobs removed). |
| 14 | **EoSim/QEMU workflows that do not build or test the host repo but report green** | eIPC, eAI, eBoot (eosim-sanity without firmware). |
| 15 | **Default branch unprotected / no private vulnerability reporting** (non-sensitive instances only) | eFlow, epu, eFPGA, eBooks. Further instances are covered by sensitive findings in section 5. |
| 16 | **Governance registry drift.** governance/repositories.json has 26 entries against 30 live repos. | Unregistered: eBooks, eFPGA, eLLM, epu, eSyncBridge-Agents. Stale name: eosllm. Lifecycle mismatches: eVera (marked dropped by the canon script but active in the registry), eFlow ("planned" while shipping a prototype), eNet ("active" while docs-only). embeddedos-stack ecosystem.json is a second manifest (29 projects). |
| 17 | **Build outputs and large media committed to git** | eBoot (build_sim), ebuild (_build ELFs), EoSim (coverage.json, out/logs), eApps (dist binaries), eDB (22 MB video), EoStudio (98 MB promo), eos-health (~236 MB tracked, egg-info). |
| 18 | **Code and data duplicated across repos** | ebuild vendors eos/eBoot copies that are 228/244 commits behind, plus layers/ copies of eAI/eNI/eIPC/eOSuite. check_docs.py is copied in eSec and eNet. The epu roadmap is hard-coded again in eFPGA. Three copies of the website content exist (embeddedos-org, embeddedos-org.github.io, `www.embeddedos.org`). |
| 19 | **Shared org artifact-storage quota exhausted** | embeddedos-stack (ci.yml, ecad-simulation, unified-build). |
| 20 | **Approval gate and workflow guard adoption (resolved).** The audits ran at different times. eFirmware #22 (61e8827) and eFlow #29 (1a40d20) merged during the audit. On 2026-12-15 a `git grep` of every default branch found exactly these two repositories calling the reusable gate and guard; the rest are in open consolidation PRs. | eFirmware, eFlow on master; others pending. |

## 5. Prioritized defect inventory

### 5.1 P0 (non-sensitive): 16

| ID | Repo | Sev | Category | Location | Evidence | Fix |
| --- | --- | --- | --- | --- | --- | --- |
| EOS-01 | eos | P0 | false-compliance-claim | docs/compliance/ISO_25000_SQuaRE.md, ISO_20243_OTTPS.md, ISO_15288_lifecycle.md, OSS_compliance.md | Claims SPDX 100% (24/358 C/H files lack it), Go code (0 .go files), "all public APIs tested", "14 hardware targets" | Rewrite as non-normative "not assessed" mapping or delete; add SPDX headers and a REUSE lint |
| EBOOT-001 | eBoot | P0 | false-compliance-claim | docs/PRODUCTION_TESTING_REPORT.md:7,219,322,326; release v1.4.0; promo/*.py | "PRODUCTION READY - 140/140 tests"; that suite is not run by CI; README says Experimental | Delete or rewrite the report; rename the release; fix promo text |
| EBOOT-002 | eBoot | P0 | false-compliance-claim | docs/compliance/*, docs/qms/ | Traceability cites kernel/src/task.c, services/ota/src/ota.c (absent); claims lockfiles, SBOM, SPDX on all files (actual 353/382) | Remove or regenerate from eBoot sources; CI check that cited paths exist |
| EIPC-02 | eIPC | P0 | false-compliance-claim | docs/book/book.md:1369; docs/compliance/* | Claims alignment with ISO 27001/15408, IEC 61508, FIPS 140-3; cites -Wall/-Wextra, lockfiles and reproducible builds that do not exist | Replace with "not assessed"; rewrite compliance docs; rebuild the PDF |
| EBUILD-001 | ebuild | P0 | false-compliance-claim | docs/architecture.md:233; llms-full.txt:235; docs/book/book.md:798; ebuild/packages/profiles.py:106 | Template called "IEC 61508/ISO 26262 compliant"; it is 5 plain files; the roadmap lists assessment as future work | Reword as an unassessed starting point; add a claim-evidence docs check |
| EAI-01 | eAI | P0 | false-compliance-claim | docs/compliance/ISO_25000_SQuaRE.md, ISO_20243_OTTPS.md, traceability_matrix.md | Claims AES/HMAC, secure boot chain, -Wall, lockfiles, SBOM, none of which exist; matrix cites absent files | Replace with a gap analysis or delete; regenerate traceability |
| ENI-002 | eNI | P0 | false-compliance-claim | docs/compliance/*, docs/qms/*, ISO labels in source headers (e.g. common/src/stim_safety.c:3) | Copied from eos; cites absent files; risks marked "Mitigated" by secure boot/OTA that do not exist; "CI on 3 platforms" vs ubuntu only | Delete or rewrite eNI-specific and "not assessed"; remove ISO labels; traceability CI check |
| EAPPS-01 | eApps | P0 | false-security-claim | data/apps.json:1598; apps/echat/echat.c | Storefront advertises end-to-end-encrypted chat, "passing" status and 8 downloads; source is a 36-line placeholder; download assets return 404 | Remove the claim and downloads; validator rejects security claims for unimplemented apps |
| eDB-001 | eDB | P0 | false-security-claim | SECURITY.md:63; docs/architecture.md; docs/site; docs/book; README.md | A documented data-protection claim is not supported by the code (details kept private; the first audit run classed it as a security finding) | Correct the documentation, or implement the feature with tests |
| EB-02 | eBrowser | P0 | false-security-claim | src/security/sandbox/sandbox.c:79-117; CHANGELOG.md:150-165; docs/security-advisory-v2.0.0.md; Chart.yaml:3; CMakeLists.txt:4 | Sandbox APIs report seccomp/namespaces/caps/W^X as active without installing them; CHANGELOG and advisory advertise them; "Most Secure" wording | Stubs return not-implemented; remove "Most Secure"; publish correction notes |
| EOF-01 | eOffice | P0 | false-security-claim | SECURITY.md:27-32; src/pages/HomePage.tsx:57; docs/privacy-invariants.md; docs/offline-first-guarantees.md | Claims browser-only storage, encrypted sharing, E2E encryption and privacy "guarantees"; code uploads plaintext to the server and none of these mechanisms exist | Rewrite to match the code, or mark as proposed |
| EPHYS-001 | ePhysicalAI-PCB-Hardware-Designs | P0 | false-compliance-claim | eosHealth_CAD_Design/HEALTH-KEY-ULTRA, HEALTH-RING, HEALTH-LAB, HEALTH-BAND-Neuro product_datasheet.md | "Production Ready", "FDA-cleared (510(k) pending)", "ISO 13485 certified", "IEC 62304 complete"; inventory says design; validator gives FAIL | Set status to Design; remove the regulatory claims; CI lint tying status to inventory lifecycle |
| ELLM-01 | eLLM | P0 | false-security-claim | SECURITY.md:78; docs/threat_model.md §6-7; .github/workflows/ci.yml | Claims per-PR fuzzing with ASan/UBSan/LSan and more CI jobs; ci.yml has a single "test" job; the jobs were removed in efcaf5a | Restore the jobs or correct the docs |
| EORG-01 | embeddedos-org | P0 | tests-broken | run_all_tests.py; tests/{unit,regression,integration,ui_ux,functional,acceptance} | Local run: 318 tests with 28 failures and 3 errors; functional suite 4 failures | Triage; fix pages or tests; reach green before unmasking CI |
| EH-01 | eos-health | P0 | false-compliance-claim | docs/datasheets/HEALTH-KEY-ULTRA_Datasheet_v1.0.md:117-121 | RoHS/REACH "Compliant", ISO 80601-2-61 and AAMI EC11 "Validated" for a device with no schematic, BOM or prototype | Change to "Not tested / design target"; label numbers as simulation output |
| EH-03 | eos-health | P0 | false-readiness-claim | SIMULATION_AND_COMPLIANCE_REPORT.md:2,121-123; verification/test_corner_cases.py:759; PRODUCT_MATURITY_ROADMAP.md | "PRODUCTION READY (Simulation)" and pillars marked "Complete"; firmware does not build because of missing headers | Use evidence-based maturity levels; remove the print |

### 5.2 P1 (non-sensitive): 75

| ID | Repo | Sev | Category | Location | Evidence | Fix |
| --- | --- | --- | --- | --- | --- | --- |
| GH-02 | .github | P1 | governance correctness | governance/repositories.json; scripts/community_governance.py | 26 registered vs 30 live; 5 missing; eosllm stale; audit reports conformant=true because it never lists org repos | Audit enumerates org repos; update registry; add tests; run on a schedule |
| GH-03 | .github | P1 | test coverage | .coveragerc; codecov.yml; ci.yml | 100% thresholds never enforced; measured 46.70%; check-llms-drift.py has no tests | Run --cov in CI with a realistic floor and ratchet; add tests |
| EOS-02 | eos | P1 | release | release.yml; ci.yml:280-333; tags v3.0.x; CMakeLists.txt:3 | Last 5 tag runs failed at Validate; v3.0.0/v3.0.1 tags have no release; CMake VERSION is 0.5.0 | One version source and one release workflow; dry-run; SBOM and checksums |
| EOS-03 | eos | P1 | misleading maturity claim | release v1.4.0; promo/promo_scene.py:158; promo/generate_audio.py:17 | "Production Ready" vs README Experimental | Edit release title and promo text |
| EOS-04 | eos | P1 | ci | nightly.yml; weekly.yml | Disabled after failing (Apr 2026); these were the only places with sanitizers, valgrind, macOS and Linux cross builds | Fix and re-enable, or fold into scheduled.yml |
| EOS-05 | eos | P1 | test quality | tests/performance; tests/simulation; tests/functional/test_functional_e2e.py; tests/unit/test_unit_core.py | Tautological Python tests run no EoS code but count toward the 80 passing | Delete them or make them drive the built C code |
| EBOOT-003 | eBoot | P1 | undefined behaviour (crypto) | core/ed25519_verify.c:96 | UBSan: left shift of a negative value; 7 tests abort with halt_on_error | Use multiplication or an unsigned shift; add a blocking ASan/UBSan job |
| EBOOT-004 | eBoot | P1 | dynamic analysis disabled | nightly.yml:110-130; weekly.yml:59-82 | Both disabled_manually; no sanitizer or valgrind run anywhere | Move into consolidated CI as blocking jobs |
| EBOOT-005 | eBoot | P1 | broken release path | release.yml:18-37; ci.yml:228-260 | Validate failed for v1.2.0–v1.5.0 and firmware jobs were skipped, yet the releases exist | One gated release path; dry-run tag; checksums, SBOM, cosign |
| EBOOT-006 | eBoot | P1 | supply chain | .github/workflows/*.yml; requirements.txt | 66/93 action refs not SHA-pinned, incl. install-eosim@master in privileged release jobs; Python floor pins only | SHA-pin actions; hashed lock; pin toolchains |
| EIPC-03 | eIPC | P1 | release | release.yml; ci.yml release job | Release failed on every tag v1.3.0–v1.9.0; two publishing workflows; versions 0.2.0 / 1.0.0 / 3.0.0 / v1.9.0 | One workflow; dry-run tag; tag as the single version source |
| EIPC-04 | eIPC | P1 | false feature claim | docs/manifest.json:228-250; release titles | Claims DDS/RTPS, SMP, Cortex-M and C++, none of which are in the code; "Production Ready" title | Regenerate the manifest from code; retitle releases |
| EIPC-05 | eIPC | P1 | test coverage | cmd/eipc-server (0.0%); cmd/eipc-cli (0.0%); core (61.0%) | Server key/TLS/capability wiring untested; total coverage 62.4% | Testable setup function; tests; Go↔C interop test |
| EBUILD-002 | ebuild | P1 | release | release.yml:42-115, 173-220 | 26 failed / 3 cancelled / 1 success of 30 runs; v1.6.0 failed at Windows cibuildwheel; PyPI returns 404 | Single pure-wheel build job; fix trusted publishing; ship an -rc |
| EBUILD-003 | ebuild | P1 | release | pyproject.toml:9; tags; ci.yml:126-145 | Package version 3.0.1 vs tags v1.x; ci.yml release job races release.yml | Check tag equals version; remove the duplicate job |
| EBUILD-004 | ebuild | P1 | ci | nightly.yml; weekly.yml | Failed every run in Apr 2026, then disabled | Fold into a green scheduled.yml or delete |
| EAI-03 | eAI | P1 | release | release.yml:18-27; releases v1.0.0–v1.9.0 | Validate failed on every tag; releases published anyway with misleading titles; v1.9.0 has only an mp4 asset | Edit or retract titles; fix Validate; publish only from a green workflow |
| EAI-04 | eAI | P1 | release | CMakeLists.txt:3; vcpkg.json; conanfile.py; bindings/python/*; CITATION.cff | Five version sources disagree; tag ordering is not monotonic | Single version source; 0.x SemVer policy |
| EAI-05 | eAI | P1 | ci | book-build.yml; nightly.yml; weekly.yml; scorecard.yml; codeql.yml | Book PDF failing since 2026-12-05; nightly/weekly disabled; Scorecard and CodeQL disabled_inactivity | Fix or drop; fold into scheduled and scorecard workflows |
| ENI-003 | eNI | P1 | ci false green | ci.yml:76-90 (build-arm) | Nonexistent toolchain path and wrong option name with errors suppressed; artifact is 163 bytes with no ELF | Use the preset; remove suppression; assert an artifact exists |
| ENI-004 | eNI | P1 | release | release.yml:21 | Calls an ebuild reusable workflow @v1 that does not exist; last success 2026-04-04 | One release path pinned by SHA to an existing workflow |
| ENI-005 | eNI | P1 | ci coverage gap | nightly.yml; weekly.yml | Disabled after failing; they were the only workflows running sanitizers, cppcheck, clang-tidy and lcov | Add ASan/UBSan, static analysis and coverage to ci.yml |
| ENI-006 | eNI | P1 | supply chain | gui/; sdk/nodejs/; bindings/rust/; requirements.txt; ci.yml | No lockfile anywhere; fastapi/uvicorn undeclared; 52/53 actions tag-pinned | Commit lockfiles; pinned dev requirements; SHA-pin |
| EAPPS-03 | eApps | P1 | broken release path | data/apps.json downloads; js/marketplace.js:97-118 | 21/21 sampled download URLs return 404; no release workflow ran in the last 400 master runs | Link check in the validator; generate downloads from real assets |
| EAPPS-04 | eApps | P1 | build/release | port/CMakeLists.txt:52-85; apps/suite/CMakeLists.txt:34-37 | Port needs an eos header and is skipped silently; no eapps_suite executable is built locally or in CI | Decouple from the eos HAL or check out a pinned eos; fail loudly; smoke test |
| EAPPS-05 | eApps | P1 | ci failing | mobile-test.yml | Failed all 38 master runs; the gate still reports success | Fix emulator setup; make the gate depend on the job result |
| EAPPS-06 | eApps | P1 | broken code | desktop-apps/edb | edb.core is imported 21 times but was never committed; tests cannot import | Restore or delete; add a CI job |
| EAPPS-07 | eApps | P1 | supply chain | CMakeLists.txt:52-57; .gitmodules; package manifests | LVGL on a moving branch; orphan submodule entry; 0 lockfiles for ~90 manifests; 261/262 actions tag-pinned | Pin LVGL by SHA; add lockfiles; SHA-pin actions |
| EAPPS-08 | eApps | P1 | false test claims | run_all_tests.py:41; tests/functional; tests/simulation; codecov.yml | Prints "100% COVERAGE ACHIEVED" unconditionally; assertTrue(True) tests; "HIL" tests assert constants | Delete or replace; wire real coverage |
| eDB-004 | eDB | P1 | release | release.yml Validate | 10/10 runs failed; PyPI and Docker never published; versions 3.0.1 / v1.9.0 / 3.0.0 | Fix Validate; reconcile versions; retitle releases |
| eDB-005 | eDB | P1 | supply chain | pyproject.toml; Dockerfile | No Python lock for the wheel or Docker; base image not digest-pinned; 63/64 actions tag-pinned, incl. the id-token publisher | uv.lock; digest pin; SHA-pin |
| EB-03 | eBrowser | P1 | release | release.yml | 36 failed / 1 cancelled / 0 success; tags v2.0.0–v3.0.1 have no release | Fix or replace; single version source |
| EB-04 | eBrowser | P1 | ci gating | fuzz.yml:82; nightly.yml:57-64; release-smoke-test.yml | Fuzz crashes, valgrind, cppcheck and missing artifacts cannot fail their jobs | Remove masking; fail when crash artifacts exist |
| EB-05 | eBrowser | P1 | test coverage | src/network/http.c; src/security/secure_storage.c; src/browser/browser.c | Network response parser and secure storage untested; no fuzzer for parse_response | Unit tests, a fuzzer and a loopback TLS test |
| EB-06 | eBrowser | P1 | dependency pinning | CMakeLists.txt FetchContent; mobile/; web-app/package-lock.json | LVGL on a moving branch; mbedTLS v3.6.0 unhashed and behind on patches; no mobile lock; web lock out of sync | Pin by SHA; update mbedTLS; regenerate lockfiles |
| EOF-04 | eOffice | P1 | build/release | packages/server/tsconfig.json; packages/ebot-client/tsconfig.json; Dockerfile:37-63; release.yml | Server has 165 tsc errors and emits no dist; the Dockerfile masks the failure; release jobs failed | Give the packages their own tsconfig; remove masking; pnpm -r build and docker build in PR CI |
| EOF-05 | eOffice | P1 | data loss | Dockerfile:72; docker-compose.yml; routes/*.ts | Live data is written to ~/.eoffice/data, outside the mounted volume | One configurable data directory, or wire up SQLite |
| EOF-06 | eOffice | P1 | correctness | apps/edocs/src/App.tsx:77-120; server/src/routes/documents.ts | Response-shape mismatch, and client ids never match server ids, so each edit POSTs a new document (found by code reading only) | Use server ids; read `.documents`; debounce; add tests |
| EOF-08 | eOffice | P1 | ci failing | build-desktop.yml:54; release.yml:104; desktop/package.json | Failing since 2026-05-28; uses npm install, not npm ci; Electron ^28 out of support | npm ci; upgrade Electron; fix the matrix |
| EOSIM-01 | EoSim | P1 | release | release.yml:74-116 | Failed on every tag since v1.3.0; v3.0.2 Docker job failed; PyPI returns 404 | Prove end to end via dispatch or an rc tag; Docker build in PR CI |
| EOSIM-02 | EoSim | P1 | ci | book-build.yml:55-61 | grep -c fallback emits two values, giving "Invalid format '0'"; fails on release tags | Make the fallback produce a single value (e.g. `${IMAGES:-0}`) |
| EOSIM-03 | EoSim | P1 | test coverage | workflows; eosim/engine/backend.py | No workflow installs QEMU or Renode; the "Working" launcher is tested only in dry-run | Scheduled emulator job that boots real images |
| EOSIM-04 | EoSim | P1 | misleading claim | eosim/analysis/safety.py:3; security.py:3; docs/analysis-guide.md:51,77 | ISO 26262 / IEC 61508 / ISO 21434 labels on ~49-line list trackers | Rename; add a "certifies nothing" notice |
| EOSIM-05 | EoSim | P1 | supply chain | pyproject.toml; Dockerfile:1,11; workflows | No lock; lower-bound deps; base image by tag; 91/92 action refs not SHA-pinned in workflows with id-token | Hashed lock; digest pin; SHA-pin |
| EOSTUDIO-03 | EoStudio | P1 | correctness | eostudio/core/ai/orchestrator.py:351-367 | run_command executes each command twice (reproduced) | Run once; add a regression test |
| EOSTUDIO-05 | EoStudio | P1 | broken entry point | eostudio/cli/main.py; enhanced_commands.py | About 33 of 43 CLI commands crash with ModuleNotFound/TypeError/AttributeError; only one CLI test exists | CliRunner smoke test over every command; fix or hide broken ones |
| EOSTUDIO-06 | EoStudio | P1 | ci release | release.yml; release-video.yml; book-build.yml | Release failed on the last 10 runs; latest release v1.9.0 vs pyproject 3.1.0 | Fix or retire; lockfile; consistent versions |
| EOSTUDIO-07 | EoStudio | P1 | ci | nightly.yml:30-33; weekly.yml | Nightly masked pytest and still failed on Windows; both disabled; Scorecard and CodeQL disabled | Remove masking; fix Windows; update badges |
| EPHYS-002 | ePhysicalAI-PCB-Hardware-Designs | P1 | release path | GitHub Releases; CHANGELOG.md:364 | "v1.9.0 — All Tests Passing" is Latest; v1.x tags were created after v3.0.1; CHANGELOG has no v1.x entries | Retitle or delete; enforce SemVer order |
| EPHYS-003 | ePhysicalAI-PCB-Hardware-Designs | P1 | critical logic unchecked | ci.yml validation-evidence job | Green with 0/125 products PASS; 6 BOM totals do not match line items; 17 datasheets lack a revision line | Fix the data; blocking V0 gate with a baseline that can only shrink |
| EPHYS-004 | ePhysicalAI-PCB-Hardware-Designs | P1 | static analysis non-blocking | ci.yml ruff/mypy steps | continue-on-error; 200 ruff findings; mypy stops on a module-resolution error, so nothing is type-checked | Add config; fix findings; remove continue-on-error |
| ES-02 | embeddedos-stack | P1 | ci | unified-build.yml | 283 runs: 263 failure, 20 action_required, 0 success | Cut artifact uploads; fix or remove the private-repo and eVera jobs; make per-repo builds report-only |
| ES-03 | embeddedos-stack | P1 | ci | ci.yml:76-80; ecad-simulation.yml | Fails at artifact upload because the storage quota is exhausted | Conditional uploads; lower retention; purge old artifacts |
| ES-04 | embeddedos-stack | P1 | correctness/claims | efab/drc.py:5-7, 96-113, 135-142 | Docstring claims IPC-2221B/7351B checks incl. clearance; 3 rules are never used; a board with clearance violations can pass | Implement or remove the checks; cite the source of each value |
| ES-05 | embeddedos-stack | P1 | release | pyproject.toml; package.json; CHANGELOG.md; tags | Four versions disagree; "Production Ready" title; unpinned build tooling; no checksums | One version source; retitle; add provenance |
| ELLM-02 | eLLM | P1 | false maturity claim | CHANGELOG.md 3.0.x; release v1.4.0; CITATION.cff:5 | "Production Release/Ready" vs header version 0.1.0 and README Experimental | Retitle; tie version to the header; tag check |
| ELLM-03 | eLLM | P1 | test theatre/coverage | tests/unit/test_unit_core.py; tests/functional; ci.yml:86-103; codecov.yml | Python suites mock the engine; the 100% gate measures the test files themselves; no C coverage | Replace with libeosllm tests; llvm-cov gate |
| ELLM-04 | eLLM | P1 | supply chain | browser-extension/ and vscode-extension/ package.json; release-*-extension.yml:35 | No lockfiles; npm install with caret ranges, including a beta | Commit lockfiles; use npm ci |
| ELLM-05 | eLLM | P1 | untested critical logic | src/modality/text/text.c | Forward pass exercised only by tiny synthetic GGUFs; no comparison against a reference | Golden-logits test; decoder-layer unit test |
| GHIO-01 | embeddedos-org.github.io | P1 | ci | health-check.yml | Failed all 10 runs since 2026-10-12; 15 unique 404s | Fix links; skip bot-blocking domains |
| GHIO-02 | embeddedos-org.github.io | P1 | release | ci.yml:3-8, 33, 46-63 | Never runs on master; a tag run would fail on an unknown option; v3.0.x tags have no release | Delete, or fold into the consolidated workflows |
| GHIO-03 | embeddedos-org.github.io | P1 | test coverage | workflows; .coveragerc:13; codecov.yml | 333 Python tests never run in CI; 100% thresholds unenforced | Add a CI job; set a realistic threshold or delete the configs |
| EORG-02 | embeddedos-org | P1 | ci masking | ci.yml | Test failures replaced by an echo and stderr discarded; CI 9/9 green while tests fail locally | Remove masking; install declared dependencies |
| EORG-03 | embeddedos-org | P1 | ci failing | health-check.yml | 4 of 5 recent runs failed; the latest on a GitHub 429 rate limit | Retry with backoff; treat 429 as non-fatal |
| WWW-1 | `www.embeddedos.org` | P1 | ci | ci.yml Security tests; tests/security/security.test.ts:327 | Every master run since 2026-10-31 fails the audit (1 critical, 3 high); later gates have not run since | Override the vulnerable transitive deps; move the audit to its own job |
| WWW-3 | `www.embeddedos.org` | P1 | test coverage | ci.yml php-tests | stripe-intent.test.php is not run in CI | Loop over tests/php/*.test.php; add php -l |
| WWW-4 | `www.embeddedos.org` | P1 | false claim | client/src/pages/Sponsors.tsx:62,70 | "10,000+ certified engineers" and "50,000+ developers monthly"; the roadmap lists these as not done | Remove or reword; add to the claims register; extend the claims policy test |
| EH-04 | eos-health | P1 | untested critical logic | firmware/shared/health-algorithms/*.c; firmware/shared/tests/CMakeLists.txt | Shared ECG/SpO2/BP/glucose C sources are never compiled; 5 include headers that are not in the repo | Commit the headers; host build; Unity tests from the Python vectors |
| EH-05 | eos-health | P1 | ci coverage | firmware-test.yml | About 155 pytest tests and the web app check/test/build are not in CI; local failures go unnoticed | Add Python and web jobs |
| EH-06 | eos-health | P1 | missing lockfiles | Python packages; api/sdks/javascript | Only apps/web is locked; the Python tooling has no requirements file | pyproject plus uv.lock; package-lock.json |
| EVERA-4 | eVera | P1 | broken release path | pyproject.toml scripts/packages | Wheel lacks main.py and config.py; the console script and the import fail | Move them into the package; clean-venv install test in CI |
| EVERA-5 | eVera | P1 | untested critical logic | vera/app.py; network_zones.py; rbac.py | 0% coverage | Add TestClient tests; raise the coverage gate |
| EVERA-6 | eVera | P1 | missing lockfile | requirements.txt; pyproject.toml; vscode-extension/; mobile/; release jobs | All dependencies use >= ranges; installers are built unpinned | uv.lock; npm lockfiles; npm ci |
| EVERA-7 | eVera | P1 | test hygiene | tests_backup/ | 877 test functions that nothing runs | Triage: restore, delete, or file issues |
| EFPGA-1 | eFPGA | P1 | test coverage | validate.yml; Makefile rtl-test | The only RTL in the repo has never been simulated (not in CI, not in the packaging report, not locally) | CI job with iverilog and verilator lint |

### 5.3 Sensitive findings (no detail)

- .github: 1 sensitive security finding (P1)
- eos: 1 sensitive security finding (P3)
- eBoot: 1 sensitive security finding (P2)
- eIPC: 1 sensitive security finding (P0)
- ebuild: 1 sensitive security finding (P3)
- eAI: 3 sensitive security findings (P1 ×1, P2 ×1, P3 ×1)
- eNI: 1 sensitive security finding (P0)
- eApps: 2 sensitive security findings (P1 ×1, P2 ×1)
- eDB: 2 sensitive security findings (P0 ×1, P1 ×1)
- eBrowser: 1 sensitive security finding (P0)
- eOffice: 5 sensitive security findings (P1 ×3, P2 ×2)
- EoSim: 1 sensitive security finding (P2)
- EoStudio: 3 sensitive security findings (P1 ×3)
- embeddedos-stack: 2 sensitive security findings (P1 ×1, P3 ×1)
- eLLM: 2 sensitive security findings (P2 ×2)
- embeddedos-org.github.io: 1 sensitive security finding (P2)
- embeddedos-org: 1 sensitive security finding (P3)
- `www.embeddedos.org`: 2 sensitive security findings (P2 ×2)
- eos-health: 1 sensitive finding (P0). The auditor flagged it sensitive; it is not a code vulnerability.
- eos-aero: 2 sensitive security findings (P1 ×1, P2 ×1)
- eVera: 4 sensitive security findings (P0 ×3, P3 ×1)
- eFirmware: 2 sensitive security findings (P2 ×2)
- eSec: 1 sensitive security finding (P2)
- eNet: 1 sensitive security finding (P2)

## 6. Contradicted README/documentation claims

Where a contradiction is tied to a sensitive finding, the evidence is withheld.

| Repo | Claim | Evidence |
| --- | --- | --- |
| .github | Registry covers the org's 26 repositories | 30 live repos; eBooks, eFPGA, eLLM, epu, eSyncBridge-Agents missing; eosllm redirects to eLLM |
| .github | tests/community has 36 tests | pytest: 63 passed |
| .github | Every repository calls reusable-workflow-guard.yml | Contradicted when audited; 2 of 28 product repos (eFirmware, eFlow) call it on master as of 2026-12-15, see section 4 #20 |
| .github | STANDARDS.md lists .github/dependabot-template.yml | File does not exist |
| eos | Documented CMake presets work (`cmake --preset vbox`) | CMake 4.3.1 rejects the whole presets file (workflow preset with two configure steps) |
| eBoot | docs/compliance: lockfiles, SBOM, SPDX on all files | None present; SPDX 353/382; traceability cites absent files |
| eIPC | book.md:1369 alignment with ISO 27001/15408, IEC 61508, FIPS 140-3 | No FIPS module, safety case or CC evaluation |
| eIPC | ISO_20243: -Wall -Wextra, reproducible builds, lockfiles, 48 h SLA | sdk/c/CMakeLists.txt has no warning flags; none of the rest exist |
| eIPC | manifest.json: DDS/RTPS, SMP, Cortex-M, C/C++ | Not in code; shm is in-process; no Cortex-M target |
| ebuild | Published on PyPI as embeddedos-ebuild | PyPI simple index returns 404 |
| ebuild | pyproject description: supports Buildroot | No matches in code; README says not implemented |
| ebuild | safety-critical template is IEC 61508/ISO 26262 compliant | 5 plain template files; roadmap lists assessment as future |
| eAI | Tool registry with permission checks | Contradicted (linked to a sensitive finding) |
| eAI | docs/compliance: AES/HMAC, secure boot chain, -Wall, lockfiles, SBOM | None present; secure boot is a stub |
| eAI | Releases "Production Ready" (v1.4.0), "All Tests Passing" (v1.9.0) | Validate failed on every tag; README says experimental |
| eNI | Site: Neuralink 1024-channel adapter at 30 kHz with artifact rejection | Provider synthesises data (neuralink.c:95); artifact removal not built |
| eNI | PRODUCT_OVERVIEW: emergency shutdown | No such code outside tests |
| eNI | Auto-calibration with impedance check and artifact rejection | Impedance reported as not measured; artifact code not built |
| eNI | docs/compliance ISO/QMS alignment, "CI on 3 platforms" | Cites files absent from eNI; CI runs on ubuntu only |
| eApps | eWiFi credential vault | Contradicted (linked to a sensitive finding) |
| eApps | edb has working code with its own tests | edb.core never committed; tests cannot import |
| eApps | Catalog: eChat with end-to-end encryption, passing, downloads for 8 platforms | 36-line placeholder; .dmg URL returns 404 |
| eApps | Catalog download links and test_status | 21/21 sampled URLs return 404; test labels hand-set |
| eApps | Releases "Production Release" / "Production Ready" | README says Experimental; functional tests are assertTrue(True) |
| eDB | A documented data-protection feature (SECURITY.md:63) | Not supported by the code; details kept private |
| eBrowser | Privacy browser with tracker blocking and referrer policy | Shell never calls the privacy hooks on fetches (browser.c:1218) |
| eOffice | Server uses SQLite by default | All stores are FileStore; createStore() never called |
| eOffice | SECURITY.md: data stays in the browser, encrypted sharing, no tracking | Documents uploaded to the server in plaintext; no sharing encryption; Sentry integrated (DSN-gated) |
| eOffice | HomePage: end-to-end encryption and compliance tools | No such code |
| eOffice | privacy-invariants and offline-first "guarantees" | No enforcing code; sync is silent and overwrites local data |
| eOffice | License MIT | Root package.json says Apache-2.0 |
| EoSim | Install from PyPI embeddedos-eosim 3.1.0 | PyPI returns 404 |
| EoStudio | Platform Support table: CLI works on all platforms | Most CLI commands crash |
| EoStudio | Plugin "sandboxed execution" | Contradicted (linked to a sensitive finding) |
| EoStudio | "Production Ready" releases; "Production Docker Image" | README says Experimental; release workflow failing |
| ePhysicalAI-PCB-Hardware-Designs | README: nothing is released, manufactured or certified | eosHealth datasheets claim "Production Ready", FDA clearance, ISO 13485, IEC 62304 |
| ePhysicalAI-PCB-Hardware-Designs | Changes since v3.0.1 are listed under Unreleased | v1.0.0–v1.9.0 were published after v3.0.1 |
| embeddedos-stack | ecosystem.json has 27 entries, incl. eosllm | 29 entries; eosllm replaced by eLLM |
| embeddedos-stack | Known gap: 7 Placeholder tests fail | 10 pass (fixed in 94015ef) |
| embeddedos-stack | build-matrix.json drives the CI matrix | Matrix outputs unused; build jobs hard-code repo lists |
| embeddedos-stack | efab maturity Beta | "Production Ready" release; four disagreeing versions |
| eLLM | Per-PR libFuzzer and sanitizers; sanitize/determinism/cross jobs | Jobs removed in efcaf5a; ci.yml has a single job |
| eLLM | "Production Release" / "Production Ready"; "100% test coverage" | Header says 0.1.0; coverage measures Python test files |
| embeddedos-org.github.io | _headers: CSP meta in every page, checked by scripts/check-csp-meta.sh | 2 pages lack the meta; the script does not exist |
| embeddedos-org | 278 tests, 27 failures | Local run: 318 with 28 failures + 3 errors (environment may explain part of the gap) |
| embeddedos-org | Governance tests: 6 run, 2 fail | 6 run, 1 fails |
| `www.embeddedos.org` | CI runs lint, build, security, vitest, SEO, e2e and PHP tests | Halts at Security tests since 2026-10-31; stripe-intent PHP test never run |
| `www.embeddedos.org` | Sponsors: 10,000+ certified engineers, 50,000+ developers monthly | No evidence; roadmap lists as not done |
| eSyncBridge-Agents | About 500 test functions across 26 files | 609 across 32 |
| eSyncBridge-Agents | `uses: …@v0.1.0` | No v0.1.0 tag exists |
| eos-health | Roadmap: firmware and hardware openness "Complete" | Hardware dirs hold only .gitkeep; firmware includes missing headers |
| eos-health | "PRODUCTION READY (Simulation)" | Checks run Python re-implementations; firmware cannot be built |
| eos-health | Datasheet RoHS/REACH compliant; ISO 80601-2-61 and AAMI EC11 validated | No hardware or BOM exists |
| eos-health | EB-1A portfolio statement about the Health Hub app | Contradicted (linked to a sensitive finding) |
| eos-aero | Transit "scales the same proven" architecture | Nothing built or flown |
| eos-aero | Mobile app runnable via `npx expo start` | No package.json in mobile_app |
| eVera | docs/security.md endpoint protection statement | Contradicted (linked to a sensitive finding) |
| eVera | docs/architecture.md trade-approval statement | Contradicted (linked to a sensitive finding) |
| eFirmware | Malformed headers rejected; reserved bytes "must be zero" | efw_image_parse does not check reserved bytes |
| eSec | AGENTS.md: "there are no tests" | 13 unittest tests exist and pass |
| eFlow | MCP server handles malformed JSON-RPC robustly | Deeply nested input raises an uncaught RecursionError and kills the server |
| eFlow | Report through GitHub private advisories | Private vulnerability reporting is disabled |

## 7. Phase 2 recommendation

### 7.1 Shared standards to build in embeddedos-org/.github first

1. **Fix the control plane before more repos depend on it.**
   - Resolve the sensitive P1 in `.github`.
   - Fix GH-02 so `governance/repositories.json` is a trustworthy manifest. That means adding eBooks, eFPGA, eLLM, epu and eSyncBridge-Agents; renaming eosllm to eLLM; deciding eVera's status; and correcting the eFlow and eNet lifecycles. Then make `community_governance.py audit` list the org's repos and fail on any that are unregistered.
   - Reconcile `embeddedos-stack/ecosystem.json` with the registry, or generate one from the other, so there is one manifest.
2. **Reuse what exists.**
   - Keep `STANDARDS.md` as the normative standard. Correct its dependabot-template entry.
   - Keep `governance/workflows.json` as the allowlist.
   - Keep the reusable linked-issue, approval-gate, workflow-guard, SBOM, KEV and server-json workflows.
   - Before rollout, make callers pin by SHA (no `@master`) and SHA-pin the reusable workflows' own actions (GH-05).
   - Resolve the auditor disagreement on current guard and approval adoption (section 4 #20).
3. **Centralise the duplicated template.** Keep one canonical copy of QUALITY, TESTING, VERIFY, SECURITY-STANDARDS, MODES, HANDOFF, ORCHESTRATION and the `.ai/` role files in `.github`, and delete the copies in the 22 repos. Repos keep only repo-specific AGENTS.md, CLAUDE.md, MEMORY.md and TASKS.md. Several of these are currently empty templates and should either be filled in or removed.
4. **Add a claim-evidence policy and check.** The check rejects "Production Ready", "compliant", "certified", "validated" and "cleared" wording, and maturity labels above the registry lifecycle, unless an evidence link is present. It runs on README, docs, datasheets, catalog JSON and release titles. This addresses most of the 16 non-sensitive P0s and the 15 "Production Ready" releases.
5. **Add a `docs/architecture/` template** (the 8 standard files plus `decisions/`, with Mermaid diagrams), and a short variant for docs-only and site repos.

### 7.2 Reusable workflows needed, based on the stacks found

| Workflow | Contents | Consumers (from audit) |
| --- | --- | --- |
| C/CMake | build + ctest matrix; `-Werror` for first-party code; blocking ASan/UBSan job; blocking clang-tidy/cppcheck with a baseline; llvm-cov/gcovr with a ratcheting floor | eos, eBoot, eIPC (C SDK), eAI, eNI, eApps, eBrowser, eFirmware, eos-health, ebuild (C build), eLLM (Make) |
| Scheduled C dynamic analysis | libFuzzer/ClusterFuzzLite with corpora, valgrind, cross builds, optional QEMU boot. Replaces the disabled nightly/weekly jobs. | eos, eBoot, eNI, eAI, eBrowser, eLLM, eIPC, eFirmware |
| Python | install from a hashed lock (uv); blocking ruff and mypy; pytest-cov ratchet; blocking pip-audit; wheel install smoke test in a clean venv | .github, ebuild, eDB, EoSim, EoStudio, ePhysicalAI, embeddedos-stack, eSyncBridge-Agents, eVera, eFlow, epu, eFPGA tooling |
| Node/TS | frozen-lockfile install; tsc across all workspaces; eslint `--max-warnings 0`; vitest coverage; audit gate | eOffice, `www.embeddedos.org`, eDB UI, eBrowser web-app, eos-aero, eos-health web, eApps, embeddedos-org.github.io, embeddedos-org |
| Release | single tag-triggered workflow; check that tag equals version source; workflow_dispatch dry-run; SBOM, checksums, provenance; publish only when green | Every repo with a failing release (11), plus eLLM, eSyncBridge-Agents, eFirmware and embeddedos-stack |
| Docs | markdownlint, link check, the docs checker now copied in eSec/eNet, the claim-evidence check | All repos; required for eSec, eNet, eBooks |

Go (eIPC only) and HDL (eFPGA only) can stay as local jobs. Separately from CI, the shared artifact quota that is breaking embeddedos-stack needs org-level cleanup.

### 7.3 Order of repository work

1. **`.github`**: steps 7.1 (1)–(5) above.
2. **eos, eBoot, eIPC, ebuild**, in that order. The evidence supports this:
   - eos is the source of the copied compliance docs (EOS-01).
   - eBoot has UB in its crypto core and a broken gated release path.
   - eIPC has a sensitive P0.
   - ebuild vendors eos/eBoot copies that are 228/244 commits behind, and its release path to PyPI is broken.
3. **Security track in parallel (not sequential).** The evidence argues against making sensitive findings wait for the sequence above. Sensitive P0s are in eIPC, eNI, eDB, eBrowser, eos-health and eVera (3). Sensitive P1s are in .github, eAI, eApps, eDB, eOffice, EoStudio, embeddedos-stack and eos-aero. These should go through private advisories now.
4. **Next wave: repos with non-sensitive P0 false claims or red CI.** These are eAI, eNI, eApps, eDB, eBrowser, eOffice, ePhysicalAI, eLLM, eos-health, embeddedos-org and `www.embeddedos.org` (master CI red for 6 weeks).
5. **Remaining repos:** EoSim, EoStudio, embeddedos-stack, eSyncBridge-Agents, eos-aero, eVera (non-security items), eFirmware, eFlow, epu, eFPGA, eSec, eNet, embeddedos-org.github.io, eBooks. Also decide whether to merge or retire the three website copies and the docs-only repos.

## 8. Not verified (aggregate)

- **This report itself:** it summarises auditor claims. Apart from the 14 P0 findings re-checked (section 1), commands, counts and CI states were not re-executed.
- **Hardware:** no on-target behaviour for any repo (eos, eBoot, eAI, eNI, eFirmware, eos-health, ePhysicalAI boards, eFPGA). The eos ESP32 serial output is unarchived pasted text.
- **Cross-compilation:** no ARM, Xtensa or RISC-V builds were run locally (eos, eBoot, eAI, eNI, eApps, eFirmware). eLLM AVX2 kernels were not run on the arm64 host. The 15.8 KB / 26.0 KB eos footprint claim is unverified.
- **Emulation:** no QEMU or Renode installed (eos, eBoot, EoSim, ebuild sim). No EoSim emulator boot has been observed anywhere.
- **Fuzzing:** libFuzzer harnesses were not run locally because Apple clang lacks libFuzzer (eos, eBoot, eBrowser, eLLM). Long Go fuzzing was not run (eIPC). LeakSanitizer is unsupported on macOS.
- **Browsers:** Chromium cannot launch in the session. This blocked the full `www.embeddedos.org` build and Playwright suites, plus Playwright for embeddedos-org.github.io, embeddedos-org and eOffice. 225 www vitest failures appear to need prerendered output; their status on current master is unknown.
- **Docker:** no images were built (EoSim, eDB, eOffice, embeddedos-stack, eSyncBridge-Agents, eVera, eos-aero).
- **Other toolchains not available:** PHP (www), pwsh (eSyncBridge-Agents), Zephyr and nRF5 SDKs (eos-health), iverilog and verilator (eFPGA), KiCad, Freerouting, ngspice and the CAD kernel (ePhysicalAI), cppcheck and clang-tidy (eos), Flutter (eApps).
- **Platforms:** Linux and Windows results come from CI conclusions only, and Python matrix legs other than the locally used version are unchecked.
- **Release failure root causes:** logs expired (HTTP 410) for eBoot, eIPC, eAI, eDB, eOffice and EoStudio. Whether any published release assets embed development keys or other unsafe build outputs is unknown.
- **Exploitability:** most security findings were established by code reading; auditors reported dynamic confirmation for a subset only. Details are kept out of this public report.
- **External and live state:** live site headers and deploy branches, Zenodo, and api.eosim.io / docs.eosim.io (DNS failed). The cross-repo numeric claims on the website pages are unverified.
- **Org settings:** org-level rulesets beyond the repo-level API output, the exact scope of the embeddedos-stack token secret, and whether CodeRabbit can unlock CI.
- **Coverage:** not measured in many repos (eos C, eBoot C, eAI C, eBrowser, ePhysicalAI tools, eApps).
- **Domain accuracy:** IPC-2221B rule values, regulatory and protocol content (OCPP, AFIR, CRA), part numbers and prices, the KiCad schematics, and medical-algorithm correctness.
