# .github: Data flow

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Data objects and formats

| Object | Format | Producer | Consumer | Path or origin |
| --- | --- | --- | --- | --- |
| Workflow allowlist policy | JSON (`allowed`, `exceptions`, `approval`) | Maintainers, by pull request | `scripts/check_workflow_allowlist.py`, `scripts/check_pr_approval.py` | `governance/workflows.json` |
| Repository registry | JSON, validated by JSON Schema 2020-12 | Maintainers, by pull request | `scripts/validate_linked_issue.py`, `scripts/community_governance.py` | `governance/repositories.json`, `governance/repositories.schema.json` |
| GitHub event payload | JSON file at `GITHUB_EVENT_PATH` | GitHub Actions | Approval gate and linked-issue logic | Runtime input |
| Pull request reviews | GitHub REST JSON (paginated, 100 per page) | GitHub API | `scripts/check_pr_approval.py` (`fetch_reviews`) | Runtime input |
| Closing issue references | GitHub GraphQL JSON (paginated) | GitHub API | `scripts/validate_linked_issue.py` (`closing_issues`) | Runtime input |
| Live repository settings | GitHub REST JSON | GitHub API | `scripts/community_governance.py audit` | Runtime input |
| Gate decision | `approved=true or false` and `reason=...` lines in `GITHUB_OUTPUT`; summary in `GITHUB_STEP_SUMMARY` | `scripts/check_pr_approval.py` | Caller jobs (`needs.approval.outputs.approved`) | Runtime output |
| Governance audit report | JSON (`organization`, `read_only`, `repository_count`, `conformant`, `repositories`) | `scripts/community_governance.py audit` | Maintainers | Printed; written only with `--output --write` |
| Staged rollout files | Rendered Markdown and YAML | `scripts/community_governance.py generate` | Maintainers, for manual rollout | Staging directory given by `--output` |
| SBOMs | CycloneDX JSON, SPDX JSON | `reusable-sbom.yml` (anchore/sbom-action) | Callers; `reusable-kev-scan.yml` | Workflow artifact, `retention-days: 90` |
| KEV catalog | CSV from cisa.gov | CISA | `reusable-kev-scan.yml` | Downloaded per run |
| `server.json` | JSON (MCP registry metadata) | Calling repository | `reusable-server-json.yml` | Caller's tree |
| Test results artifact | Files under `docs/screenshots/` and `test_results*.txt` | `ci.yml` job `build-and-test` | Maintainers | Workflow artifact `test-results` |

Cross-repository formats: the [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv) names no contract that `.github` produces or consumes. The registry and the workflow allowlist are organisation-internal formats with no EC ID. EC06 (test receipt) applies to the evidence this repository's shared lanes must produce in the target state (EI18).

## Flow diagram

```mermaid
flowchart LR
  MAINT["Maintainer pull request"] -->|"edit"| WJ["governance/workflows.json"]
  MAINT -->|"edit"| RJ["governance/repositories.json"]
  EVT["GitHub event payload"] --> GATE["check_pr_approval.py"]
  API["GitHub REST and GraphQL"] -->|"reviews"| GATE
  WJ -->|"trusted bot reviewers"| GATE
  GATE -->|"approved, reason"| OUT["GITHUB_OUTPUT of caller job"]
  WJ -->|"allowed names, exceptions"| CHK["check_workflow_allowlist.py"]
  CALLER["Caller .github/workflows/"] -->|"file names"| CHK
  EVT --> LIP["validate_linked_issue.py"]
  API -->|"closing issues"| LIP
  RJ -->|"trusted automation actors"| LIP
  RJ --> AUD["community_governance.py audit"]
  API -->|"repo settings"| AUD
  AUD -->|"JSON report"| REPORT["stdout or --output"]
  RJ --> GEN["community_governance.py generate"]
  TPL["templates/ and wiki-templates/"] --> GEN
  GEN -->|"staged files"| STAGE["--output directory"]
```

## Persistence

- Durable state is the Git history of this repository: policy (`governance/`), templates (`templates/`, `wiki-templates/`) and the rendered Wiki snapshot (`docs/wiki/`).
- Workflow artifacts (`reusable-sbom.yml` with 90-day retention; `test-results` from `ci.yml` with the platform default) are the only run outputs that persist outside Git.
- `scripts/community_governance.py` writes nothing unless `--write` is given, and `write_staged` refuses to overwrite a divergent file or to write outside the output root.
- `governance/README.md` records that `project_v2` stays `null` until a token with `read:project` can inventory links; values are never guessed.

## Provenance and evidence records produced

Under ADR-205 and ADR-208 a shared lane should produce typed evidence. Today:

| Record | Produced? | Evidence |
| --- | --- | --- |
| SBOM (CycloneDX, SPDX) for callers | Yes, for repositories that opt in | `.github/workflows/reusable-sbom.yml` |
| Build provenance or signature | No workflow in this repository produces one | `.github/workflows/` contains no provenance or signing step |
| EC06 test receipt | No | No receipt schema or receipt output in this repository |
| Gate decision record | Step summary and job output only | `scripts/check_pr_approval.py` (`write_outputs`) |
| Release record | The step summary of `sync-release-branch` names tag, SHA and repository | `.github/workflows/release.yml` |

## Current state

Data flows are policy-in, decision-out: policy files are read at the ref the caller passes, GitHub API data is read with the job token, and the result is a job status, an output variable or a report. Nothing in this repository writes to another repository. The only write is the `release` branch update in this repository's own `release.yml` (`contents: write` on that job).

## Target state (v10.2.1)

- The interim contract index (`docs/ecosystem/contracts/contract-index.csv`) is published here until OD-4 names a permanent home (ADR-203, OD-4; EC10, EC17 and EC18 name it as their home).
- One inventory authority, with an owner field, from which other inventories are derived (EI01, OD-1, ADR-210).
- Shared lanes record evidence as EC06 receipts in a named evidence store with retention and an owner (EI18, ADR-208 decision 7).
- Release lanes produce checksums, SBOM and provenance through the reusable SBOM workflow, with signing only in `release.yml` (EB:B13, ADR-205 decision 8).

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-03 | The interim contract index is not on master, although EC10, EC17 and EC18 and OD-4 point to it | `docs/ecosystem/contracts/` absent at d676dde | [#43](https://github.com/embeddedos-org/.github/issues/43) |
| GAP-04 | Registry: 26 entries, schema fixed at 26, no owner field, historical name `eosllm` for the repository now called eLLM | `governance/repositories.json`, `governance/repositories.schema.json` | EI01 ([embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66)), OD-1 |
| GAP-13 | No named evidence store, retention policy or owner; no EC06 receipts from shared lanes | `.github/workflows/reusable-sbom.yml` (artifact upload only); no receipt output in `.github/workflows/` | EI18 ([#58](https://github.com/embeddedos-org/.github/issues/58)) |
