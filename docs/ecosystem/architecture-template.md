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
6. **Organisation IDs as defined.** Use ADR-201 to ADR-210, EC01 to EC19, EP0 to EP6, L0 to L10, EB:B01 to EB:B18, EI01 to EI35, OD-1 to OD-12 and the gates G0 to G9 exactly as the [glossary](glossary.md) defines them. Repository-local ADRs keep their local numbers.
7. **Size follows the variant.** A short variant may make each section a few sentences, but it keeps all eight files and every heading.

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
| `README.md` | Entry point and link-back | Role in the ecosystem (layer L0 to L10 or plane EP0 to EP6, per the adoption map); audited maturity; document index; organisation ADRs to ratify or reference, with ratification status; contracts produced and consumed (EC IDs); backlog items owned, with their GitHub issues; repository-local ADRs; how to keep the set current |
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
- Every current-state statement cites a path that exists on the default branch at the recorded commit.
- No compliance, certification, production or release claim lacks cited evidence.
- SECURITY-ARCHITECTURE follows rule 4.
- Every gap names its tracking item or issue, or says "untracked" and an issue is opened for it.
