# Repository architecture document set: template (EoS v10.2.1)

- Author: EmbeddedOS (EoS) Research Foundation
- Date: 2026-12-15
- Status: **Proposed.** The organisation template for adoption step 2 in the [package README](README.md#how-a-repository-adopts-this-design). Backlog item EI17 uses it for wave 1.

Every repository keeps its architecture in `docs/architecture/`. This template fixes the eight files, the sections in each file and the rules every file follows, so that a reader finds the same thing in the same place in all 33 repositories. The [adoption map](adoption-map.md) says which variant each repository uses (full set, standard set or short variant) and which sections of [architecture.md](architecture.md) seed it.

## Rules for every file

1. **Current state and target state are separate.** Each file has a "Current state" section and a "Target state (v10.2.1)" section. Current state describes only what the default branch contains today, and every load-bearing statement cites a repository path (for example `src/hal/gpio.c` or `CMakeLists.txt`). Target state describes what the organisation design asks of the repository and cites the ADR, contract (EC), backlog item (EB:Bnn or EInn) or open decision (OD-n) it comes from.
2. **No claim without evidence.** Do not write that something is supported, compliant, certified, production ready, tested or released unless the repository holds the evidence (a test, a CI job, a release tag or a document) and the file cites it. Where evidence is missing, say "not verified".
3. **Gaps are explicit.** Each file ends with a "Gaps" table: gap, evidence, the backlog item or issue that tracks it, or "untracked" if none does yet.
4. **Security findings stay private.** SECURITY-ARCHITECTURE describes trust boundaries, assets, controls that exist and controls the design requires. It never describes a weakness, a missing check on a specific code path, an exploit or the location of a defect. Open security findings are tracked through private advisories (EI15); the file says so in one sentence and gives no details.
5. **Mermaid diagrams.** Each file has at least one Mermaid diagram (` ```mermaid ` block). Diagrams show current state unless their caption says "target".
6. **Organisation IDs as defined.** Use ADR-201 to ADR-210, EC01 to EC19, EP0 to EP6, L0 to L10, EB:B01 to EB:B18, EI01 to EI40, OD-1 to OD-16 and the gates G0 to G9 exactly as the [glossary](glossary.md) defines them. Repository-local ADRs keep their local numbers.
7. **The variant sets the minimum; the project sets the depth.** A short variant may make each section a few sentences, but it keeps all eight files and every heading. No variant may be shallower than the repository itself (rule 9).
8. **Trace to the ecosystem design flows.** `README.md` has a "Design-flow traceability" section with one table that lists, for this repository: the [component catalog](baseline/component-catalog.md) clusters it implements; the [capability register](baseline/capability-register.md) entries it owns (register IDs such as A01, HW07, CP03, V1001); the baseline [flow matrix](baseline/flow-matrix.csv) flows it produces, carries or must deny (written "flow F05" so they are not confused with register IDs F01 to F12); the ecosystem diagrams (`diagrams/00` to `diagrams/09`, and `baseline/diagrams/01` to `08`) and the node it appears as; the [end-to-end flow](end-to-end-flow.md) stages; and the contracts (EC). Each row says "implemented", "partial", "not implemented" or "not applicable" and cites a repository path or the reason. Where the design names a responsibility that no repository carries, or a repository that the design does not place, the row says so and the gap is tracked. [design-traceability.md](design-traceability.md) indexes these tables. `DATA-FLOW.md` lists the flow-matrix rows the repository takes part in with their required authority and negative acceptance; `EXECUTION-FLOW.md` shows its place in the build DAG (diagram 05), update and feedback loop (07) and qualification lanes (08) where they apply; `SECURITY-ARCHITECTURE.md` lists the zones it runs in (ADR-207, diagrams 04 and 06) and the forbidden flows (F28 to F34) it must deny, as required controls.
9. **Depth follows the project.** Every top-level subsystem of the repository (source directory, package, library, service, build target, hardware block or document collection) has its own subsection in `COMPONENT-DESIGN.md` with its path, responsibility, public interface, internal structure and dependencies; large subsystems get their own diagram. Every design document and repository-local ADR already in the repository is linked and reconciled: it agrees with the set, is superseded by it, or conflicts with it (a conflict is a gap). `README.md` ends its document index with a coverage table: subsystem, path, where it is described, status.

## Required header in each file

```markdown
# <Repository>: <document title>

- Status: Proposed | Accepted
- Last verified against: <default branch> at <commit SHA>
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)
```

## The eight files

| File | Purpose | Required sections |
| --- | --- | --- |
| `README.md` | Entry point and link-back | Role in the ecosystem (layer L0 to L10 or plane EP0 to EP6, per the adoption map); audited maturity; document index with the subsystem coverage table (rule 9); design-flow traceability (rule 8); organisation ADRs to ratify or reference, with ratification status; contracts produced and consumed (EC IDs); backlog items owned, with their GitHub issues; repository-local ADRs; how to keep the set current |
| `SYSTEM-OVERVIEW.md` | What the repository is and where it sits | Purpose and scope; out of scope; context diagram (neighbours in the ecosystem and outside it); deployment or build targets; current state; target state (v10.2.1); gaps |
| `COMPONENT-DESIGN.md` | The parts and their responsibilities | Component table (name, path, responsibility, owner); public interfaces; component diagram; extension points; current state; target state (v10.2.1); gaps |
| `DATA-FLOW.md` | What data moves where | Data objects and formats (cite EC IDs for cross-repository formats); flow diagram; persistence; provenance and evidence records produced (ADR-205, ADR-208); current state; target state (v10.2.1); gaps |
| `DEPENDENCY-GRAPH.md` | What the repository needs and who needs it | Build and runtime dependencies with pinned versions and where they are pinned; organisation repositories consumed and consuming; dependency diagram; licence notes; current state; target state (v10.2.1); gaps |
| `EXECUTION-FLOW.md` | How it runs | Entry points (CLI, boot, service start, library calls); main sequence diagrams; build, test and release flow through the allowlisted workflows; place in the [end-to-end flow](end-to-end-flow.md) stages; current state; target state (v10.2.1); gaps |
| `ERROR-HANDLING.md` | How it fails | Error model and codes; timeouts and retries; what counts as pass, fail and not run (ADR-208: a timeout or a stub is never a pass); recovery and rollback; logging; current state; target state (v10.2.1); gaps |
| `SECURITY-ARCHITECTURE.md` | Trust and protection | Assets; trust boundaries and zones (ADR-207); identities, keys and signing (ADR-205); supply-chain controls; controls present today (with paths); controls the design requires; the one-sentence private-advisory note (rule 4); current state; target state (v10.2.1); gaps that are not security findings |

## Link-back section in `README.md`

```markdown
## Organisation design

- Package: https://github.com/embeddedos-org/.github/tree/master/docs/ecosystem
- End-to-end flow: https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md
- Adoption issue: <link to the repository's adoption issue>
- Backlog issues: <links>
```

## Review checklist

- All eight files exist, each with the header, every required section and at least one Mermaid diagram.
- Every top-level subsystem has a `COMPONENT-DESIGN.md` subsection, and every existing in-repository design document and local ADR is reconciled (rule 9).
- The design-flow traceability table covers catalog clusters, register entries, flow-matrix flows, diagrams, stages and contracts, and each row cites evidence or a reason (rule 8).
- Every current-state statement cites a path that exists on the default branch at the recorded commit.
- No compliance, certification, production or release claim lacks cited evidence.
- SECURITY-ARCHITECTURE follows rule 4.
- Every gap names its tracking item or issue, or says "untracked" and an issue is opened for it.
