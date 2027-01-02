# Source review and decision record

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).
>
> Names kept because no current repository carries them: eFleet is deferred, and eos-specs does not exist (the contract/schema home is open decision 4 in [open-decisions.md](../open-decisions.md)). Register entry counts, IDs and evidence text are unchanged; every edit is listed in [ANNEX-CHANGES.md](ANNEX-CHANGES.md).

11 December 2026 | Proposed design, pending approval. All eleven files were opened from the supplied uploads. The text, DOCX paragraphs and tables, RTF content and JSON requirement records were extracted; overlapping sources are not independent evidence. The long chat archive is a historical transcript plus earlier design artifacts, not a new audit. No external market or performance validation is implied. Source identifiers in v10 map to the exact uploaded names below. Input hashes are recorded in `source-inventory.json`.

| ID | Supplied source | Contribution to v10 | Disposition / sections |
| --- | --- | --- | --- |
| S01 | Base_Competitors.rtf | RTOS, Linux, auto/AAOS/SDV, mobile, microkernel, robotics and commercial reference landscape | Benchmark families and adoption policy; not a proof of product superiority; master 15 and competitor appendix |
| S02 | EoS_v8_Capability_Adoption_Register(2).json | 137 A entries, 63 B entries, 12 cross-project gaps; stable IDs | Retained losslessly as source records plus v10 gate, owner, acceptance and applicability metadata |
| S03 | EoS_v9_Low_Level_Hardware_Silicon_and_Storage_Architecture(1).md | Low-level H00-H11, NAND/NOR, SLC/MLC/TLC/QLC, flashing, HSI, RTL/FPGA/ASIC, manufacturing, 32 HW requirements | Master 3-5; detailed hardware reference annex; HW01-HW32 preserved with new gate crosswalk |
| S04 | EoS_v9_Master_Silicon_to_Cloud_Architecture(1).md | Integrated silicon-to-cloud design combining S03 and S05 | Master 1-18; inherited detailed requirement register, no duplicate count |
| S05 | EoS_v8_Unified_Architecture_and_Service_Adoption_Roadmap(1).md | Ten layers, four domains, 12 families, 200 service rows, trust/lifecycle, daemon and protocol architecture | Master 1-2, 6-17; S02 exact source register and 12 cross requirements; old gates superseded |
| S06 | EoS_Entire_Chat_and_Design_Record_2026-11-15(1).md | Original visible export and v2-v7 design records; local weights, MQTT, compute classes, healthcare/funding, LTS, repository and agentic governance | Master 0-17; AO requirements, no-stub/typed tensor and lifecycle policy, v4 findings need current validation |
| S07 | EoS Complete Design Flows and Architectural Specification Notebook.txt | Consolidated 10-layer, five scaling classes, four domains, boot, permission levels, model memory formulas, MQTT designs A-C, lifecycle, healthcare HC gates, 7 drills, WP0-WP9 | Master 1-13, 16-17; no misattribution of eVera safety; time/units/quality and explicit rights; work-package mapping in roadmap |
| S08 | EoS_Architecture_v8_Redesign-claude.md | Separate planes/zones/units, media and accelerator ABI, one composer/spec authority, allowed/forbidden flows | Master 0-2, 6-7, 9, 14; flow matrix; process-count and down-only corrections |
| S09 | EoS_Physical_AI_Vision_Document.docx | Processor matrix and EPU/CiM proposal (pages 1-2), reference hardware roadmap and product concepts (page 3), strategy (page 4) | Master 3 and 17; EPU as research, no zero-latency or market-demand claims, product concepts gated |
| S10 | EoS_Master_Architecture_Design.md | Twelve layers, world models, sensor fusion, media stack, multi-chipset, intent/Edge Kit, named repo proposals and 10-20 year goal | Master 1, 3, 9, 14, 16-17; all as capabilities, not separate repo requirements; 5/10 year support targets with multi-decade continuity |
| S11 | EoS_Strategic_Redesign_Recommended_Option.docx | Option C tradeoffs, one reference product, dated public maturity notes, G0-G8, build dispatcher, license, research separation, pilot and support | Master 0, 2, 14, 16-18; G0-G8 adopted with G9 expansion; stale status recheck |

## Conflicts resolved (proposed ADRs)

| Issue | Conflicting source statements | v10 resolution and reason |
| --- | --- | --- |
| Layers | S05 ten; S10 twelve; S03 detailed hardware; S08 planes | Keep L1-L10 stable, detailed sub-IDs, separate domains/trust/engineering; media/libraries explicit cluster |
| Domains | S07 four operational domains; S08 five planes plus vertical trust; S11 four simplified domains including platform | Four operational domains C/I/O/A over shared platform; trust zones separate from domains; engineering out of runtime |
| Down-only rule | S08 says nothing calls up; S05/S07 require events/results flowing up | Dependency DAG is not runtime flow; default deny by class/endpoint, event/result uplinks allowed |
| Daemon counts | S08 heading 9, body list larger and required core 8 with inconsistent ownership | Baseline 8 top-level named units (supervisor + Mosquitto + 6 proposed EoS units), optional eIPC broker and workers counted from exact manifest; OS services separately; not universal count |
| Spec authority | eos-specs, eos-interfaces, eos-specifications | Verify existing source/private namespace first; select one authority, generated code and docs subordinate. No parallel edits. Actual referenced headers not uploaded as source. Annex update 2026-12-15: none of these repositories exists; the contract/schema home is open decision 4. |
| Composer | eFab, embeddedos-stack, eos-stack | Resolved 2026-12-15: `embeddedos-stack` (formerly eFab, renamed in e6cd0d5) is the single composer; no eos-stack is created; no duplicate stack repository |
| eVera | older S06/S07 maps to safety supervisor; public list maps to agent | Optional agent only; deterministic controller/protection belongs to eos/domain hardware |
| eNI | earlier mapping network; S05/S07 describes neural interface | Specialized biosignal/BCI, not eNet/IPC |
| eAI vs weights/accelerator repos | S10 proposes eos-weights and others; S03/S05 keep delegates in eAI | Keep eAI as runtime and model lifecycle owner, signed artifact store, no duplicate weights source repo |
| EPU | S09 calls it zero-latency and control element, S03/S04 describes research | No zero latency; measure full path and power/accuracy/fault behavior, controller ownership only with qualification, independent protection |
| Native boot | S10 names eBoot official, S11 compares MCUboot | Compare exact target boot and recovery evidence; select eBoot or supported alternative |
| Fallback / model | some historic examples allow direct inference-to-HAL or mock success | Output typed observation/proposal; only controller actuation; fail closed for missing model/backend/invalid artifact |
| Safety assurance | Some sources suggest user-mode drivers, RTOS or seL4 confer safety; others require evidence | Verify actual MPU/MMU/DMA, timing and common cause, intended use; no inherited certification |
| LTS | S10 10-20+ years, professional 10-15; S05 5 and up to 10; S11 exact tuple | 5-year target, sponsored up to 10, 10-20+ continuity/migration goal; none committed until G8 |
| Timelines | S10 declares LTS in months 4-6; S05 G5 9-15; S11 G8 after G7 | G8 after independent maintainability and funded support, not calendar deadline; G5 optional intelligence depends on product scope |
| Health gates | S07 H0-H4 clinical; S03 H0-H4 hardware | Rename clinical HC0-HC4; hardware mapped to G0-G8, X1-X4 research |
| Market | S09 proposed Living Limb/Silent Sentinel first and claims demand; S11 monitor-only hypothesis | Start nonclinical monitor-only equipment pilot. All product concepts retained as hypotheses, domain promotion separate |
| Competitor claims | S01 broad Yes feature table, S05/S11 explicit experimental gaps | Compare measured profile/configuration not repository existence; current public count verified only; regenerate maturity from current commits |
| Data | S07 uses different device/topic paths in example | One topic namespace `eos/v1/{site}/{device}/...`; preserve semantics and publish migration for old topic shape |
| eDB | S11 freezes noncritical repos incl. eDB; S05 uses eDB local store | Minimal durable state adapter required; reuse qualified eDB slice or upstream store, no broad eDB feature expansion until pilot |
| Zero-latency and token claims | S09 EPU and S06 MQTT aspirations | Measure end-to-end latency and token usage with matched comparisons; no claims based on protocol alone |

## Fresh versus historical observations

Fresh selective public pages opened Dec 11: <https://github.com/orgs/embeddedos-org/repositories> (26 listed public repos); <https://github.com/embeddedos-org/eos> (existing core directories). Raw STATUS.md was inaccessible in this check. S11 reports earlier dated status evidence, which must be regenerated from pinned commits before marketing/support claims. No private source, complete branch/CI audit, build or hardware tests. No source code changes, repository creation or procurement. Technical selections and architecture decisions proposed here are not approvals. All 11 sources' content was ingested; this is reconciliation of the architectural requirements, not verbatim reprinting or independent verification of every historical assertion. Source files remain unchanged.
