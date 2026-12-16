# ADR-202: The product envelope references native project files and does not replace them

## Status

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-15 |
| Deciders | TBD at G0: maintainers of the ratifying repositories |
| Home | `embeddedos-org/.github` `decisions/` |
| Ratifying repositories | ebuild (R); EoStudio (reference) |
| Related | ADR-201, ADR-203, ADR-204; contract EC01 |

Terms are defined in the [glossary](../docs/ecosystem/glossary.md).

## Context

Developers arrive with existing CMake, Make, Meson, Cargo, Kbuild, West, Buildroot,
Yocto or vendor-SDK projects. A replacement build language for all of them would
duplicate native semantics and lose users who want to keep their tools.

Current state, from direct source checks of the named repositories' default branches on
2026-12-15:

- ebuild already uses `build.yaml` and `eos.yaml`, and has its own lock file,
  `ebuild.lock` (`ebuild/packages/lockfile.py`).
- There is **no** `project.yaml` schema in any repository. The eBuild v2 source
  proposes a schema ID `ebuild.product/v1`; the v10.2 example used a different ID
  (`eos.ecosystem-product/v0-draft`), different field names (`native_ref` versus
  `source`) and a different lock file name (`project.lock`). These are not
  reconciled.
- Existing ebuild commands: `build`, `test`, `sim`, `doctor` (with `--json`).
  `doctor --target` would be a new option. `detect`, `import --dry-run/--apply`,
  `plan --json`, `artifacts list` and `release --dry-run` would be new commands.
- EoStudio's `ebuild_backend.py` is the current programmatic consumer of the ebuild
  CLI. A Python SDK is proposed, not implemented.

## Decision

1. `project.yaml` is an **optional** product envelope. It references native project
   files, circuit and mechanical sources, model manifests and stack profile IDs. It
   never redefines compiler flags, pin mappings or hardware checks.
2. `build.yaml` keeps its existing semantics. Contract EC01 is
   "`build.yaml`/`eos.yaml` plus optional `project.yaml`".
3. There is **one** envelope schema ID, **one** field set (one way to name a native
   reference and one way to mark operations as required or optional) and **one**
   project lock file. EB:B03 fixes the final names before any schema is published.
   EB:B03 must not add a third configuration file or a second lock file; until it
   lands, the existing `ebuild.lock` is the only project lock. The source example
   `ebuild.product/v1` is superseded by whatever EB:B03 publishes.
4. Lock direction is fixed: the project lock references the composer `stack.lock` by
   digest; `stack.lock` never references a project lock; the per-release
   `release.json` references both. Mutable tags are discovery aliases only; locks
   hold full commit and artifact identities.
5. Detection is read-only. It never executes project scripts (native configure steps
   can execute code). An overlay is opt-in, previewed as a source diff, and written
   only on explicit `--apply`.
6. Native files stay authoritative. A user can reproduce every build outside ebuild
   from the native commands that ebuild prints.
7. `build.yaml` gains a `schema:` discriminator and warns on unknown keys.
   Authority-critical unknown fields fail closed.
8. New commands are added only after compatibility tests against fixtures exist
   (EB:B04, EB:B05).

## Consequences

Positive:

- Existing projects can adopt ebuild without edits, and leave without lock-in.
- One schema and one lock remove the ambiguity between the eBuild source, the v10.2
  example and current ebuild behaviour.
- Lock direction is acyclic, so plan digests are computable.

Negative:

- EB:B03 must make a naming decision that touches existing users of `ebuild.lock`.
- Read-only detection cannot run native configure steps, so some project facts will
  be reported as unknown and need user selection.

## Ratification

| Repository | Record | Repository-specific consequence |
| --- | --- | --- |
| ebuild | `decisions/RATIFY-ADR-202.md` (R) | EB:B03 schema and lock decision; `detect` and `import` implemented as read-only |
| EoStudio | `decisions/RATIFY-ADR-202.md` (ref) | `ebuild_backend.py` gets a conformance fixture against the ebuild plan/result contract |

## Verification

| Check | Where it runs | Backlog / contract |
| --- | --- | --- |
| `detect` and `import --dry-run` on each fixture project leave the tree byte-identical (`git status --porcelain` empty, no mtime changes) | ebuild `ci.yml` | EB:B04, EC01 |
| Detection runs with a process monitor that fails the test if any project script or native configure step is executed | ebuild `ci.yml` | EB:B04 |
| JSON-schema validation of `build.yaml` fixtures with and without `schema:`; unknown keys produce a warning; unknown authority-critical keys fail | ebuild `ci.yml` | EB:B03, EC01 |
| Lock graph test: a project lock that references a stack lock passes; a stack lock that references a project lock is rejected | ebuild `ci.yml`, embeddedos-stack `ci.yml` | EB:B03, EC08 |
| Printed native commands reproduce the same artifacts outside ebuild on the host fixtures | ebuild `ci.yml` | EB:B05 |
| EoStudio conformance fixture parses ebuild `plan --json` output | EoStudio `ci.yml` | EB:B04, EC05 |

## Supersedes and relations

- Supersedes the eBuild v2 source example schema `ebuild.product/v1` and the v10.2
  draft schema ID `eos.ecosystem-product/v0-draft`, which were never ratified.
- Related: ADR-201 (EP1), ADR-203 (stack lock authority), ADR-204 (journey A).
