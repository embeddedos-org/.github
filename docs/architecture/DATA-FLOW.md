# .github: Data flow

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Data objects and formats

| Object | Format | Producer | Consumer | Path or origin |
| --- | --- | --- | --- | --- |
| Workflow allowlist policy | JSON: `allowed` (file name to purpose), `exceptions` (repository to file to reason), `approval.trusted_bot_reviewers` (list of logins) | Maintainers, by pull request | `scripts/check_workflow_allowlist.py`, `scripts/check_pr_approval.py` | `governance/workflows.json` |
| Repository registry | JSON, validated by JSON Schema 2020-12 (`schema_version` 1; fields in [COMPONENT-DESIGN §4](COMPONENT-DESIGN.md#4-repository-registry)) | Maintainers, by pull request | `scripts/validate_linked_issue.py`, `scripts/community_governance.py` | `governance/repositories.json`, `governance/repositories.schema.json` |
| GitHub event payload | JSON file at `GITHUB_EVENT_PATH` | GitHub Actions | Approval gate and linked-issue logic | Runtime input |
| Pull request reviews | GitHub REST JSON list (`state`, `user.login`, `author_association`, `submitted_at`), 100 per page | GitHub API | `scripts/check_pr_approval.py` (`fetch_reviews`) | Runtime input |
| Closing issue references | GitHub GraphQL `closingIssuesReferences` (`number`, `url`, `repository.id`, `nameWithOwner`), 100 per page | GitHub API | `scripts/validate_linked_issue.py` (`closing_issues`) | Runtime input |
| Live repository settings | GitHub REST `repos/{org}/{name}` (`default_branch`, `visibility`, `archived`, `has_issues`, `has_wiki`, `has_discussions`, `has_projects`) | GitHub API | `scripts/community_governance.py audit` | Runtime input |
| Gate decision | `approved=true` or `false` and `reason=...` lines in `GITHUB_OUTPUT`; Markdown in `GITHUB_STEP_SUMMARY` | `scripts/check_pr_approval.py` (`write_outputs`) | Caller jobs (`needs.approval.outputs.approved`) | Runtime output |
| Governance audit report | JSON (`organization`, `read_only`, `repository_count`, `conformant`, `repositories[].observed`, `repositories[].differences`, `project_v2_inventory`), sorted keys | `scripts/community_governance.py audit` | Maintainers | Printed; written only with `--output --write` |
| Staged rollout files | Rendered Markdown (`<repo>/docs/wiki/*.md`) and YAML (`<repo>/.github/workflows/pr-policy.yml`) | `scripts/community_governance.py generate` | Maintainers, for manual rollout | Staging directory given by `--output` |
| SBOMs | CycloneDX JSON (`sbom.cyclonedx.json`), SPDX JSON (`sbom.spdx.json`) | `reusable-sbom.yml` (`anchore/sbom-action`) | Callers; `reusable-kev-scan.yml` | Workflow artifact, `retention-days: 90` |
| Package list | Text, one name per line (`name` or `name==version`; `#` comments) | Calling repository | `reusable-kev-scan.yml` | Caller's tree |
| KEV catalog | CSV with columns including `cveID` and `product` | CISA | `reusable-kev-scan.yml` | Downloaded per run |
| `server.json` | JSON with `name`, `description`, `version`, `repository` (MCP registry metadata) | Calling repository | `reusable-server-json.yml` | Caller's tree |
| `llms.txt` pair | `llms.txt` index with Markdown links; `llms-full.txt` with a "Sources, in order:" list and `# === <path> ===` sections | Calling repository | `scripts/check-llms-drift.py` | Caller's tree; format in `docs/knowledge-base-standard.md` |
| EoSim tag | `vX.Y.Z` string | Action input | `resolve_eosim_tag.py` | `.github/actions/install-eosim/action.yml` |
| Test results artifact | Files under `docs/screenshots/` and `test_results*.txt` | `ci.yml` job `build-and-test` | Maintainers | Workflow artifact `test-results` |

Cross-repository formats: the [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv) names no contract that `.github` produces or consumes. The registry, the allowlist policy, the reusable-workflow inputs and outputs, the `server.json` check and the `llms.txt` pair are formats that other repositories depend on and have no EC ID (GAP-26). EC06 (test receipt) applies to the evidence this repository's shared lanes must produce in the target state (EI18, EI28).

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
  SRC["Caller source or build output"] --> SBOM["reusable-sbom.yml"]
  SBOM -->|"CycloneDX, SPDX"| KEV["reusable-kev-scan.yml"]
  CISA["CISA KEV CSV"] --> KEV
```

## Flow-matrix rows this repository takes part in

The baseline [flow matrix](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/flow-matrix.csv) has three rows that touch zone Z5. The end-to-end flow cites them for the authorities `.github` carries.

| Flow | Source to destination | Class | Required authority or constraint | Negative acceptance | Role of `.github` | Current mechanism |
| --- | --- | --- | --- | --- | --- | --- |
| flow F24 | Z5 CI to Z5 independent signer | candidate/evidence | Source digest, tests, role separation (reviewed release intake) | Unapproved candidate rejected; no key export | Produce: shared CI lanes and release rules that hand a reviewed candidate to the signer | None: `release.yml` has only `sync-release-branch`; no receipts (GAP-13, GAP-14; EB:B13, EI27) |
| flow F25 | Z5 independent signer to Z6 artifact service | release | Signed manifest and actual artifact digest | Consumer verification failure | Carry, if OD-11 gives the release-signing policy to `.github` release rules | None; policy owner undecided (OD-11) |
| flow F31 | Z5 coding agent or CI identity to Z5 production signing key | forbidden | DENY | Attempt to self-sign or self-approve rejected | Deny: pull-request CI identity never reaches a signing key | No keys or signing steps in `.github/workflows/`; approval gate holds CI/CD until a trusted review (`scripts/check_pr_approval.py`); guard check for signing placement is target state (ADR-205 verification) |

The other forbidden flows (flow F28, F29, F30, F32, F33, F34) and all runtime flows (flow F01 to F23, F26, F27) run between zones Z0 to Z4 and Z6 and are not applicable to this repository.

### Engineering flows without a flow ID

These flows exist in code and in the end-to-end flow prose, but have no flow-matrix row, required authority or negative acceptance (GAP-25):

| Flow (descriptive name) | Source to destination | Authority today | Negative behaviour today | Evidence |
| --- | --- | --- | --- | --- |
| Approval-gated pull-request CI | Untrusted pull request to CI/CD jobs of a repository (zone Z5) | Non-draft pull request, a trusted approving review, no outstanding change request | Draft or unapproved pull request: `approved=false`, CI/CD jobs skipped | `scripts/check_pr_approval.py`; `tests/community/test_pr_approval.py` |
| Policy fetch | Calling repository CI to `embeddedos-org/.github` policy and scripts at `policy_ref` | The `policy_ref` the caller passes | Linked-issue policy: a `policy_ref` that is not a full commit SHA is rejected before checkout. Guard and gate: a malformed policy fails with exit 2 or exit 1 | `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/linked-issue-policy.yml` |
| Linked-issue intake | Pull request metadata to the policy job | Same-repository closing issue, or exact automation actor | No closing issue, or only cross-repository ones: exit 1 | `scripts/validate_linked_issue.py`; `tests/community/test_linked_issue.py` |
| Release pointer | Version tag to `release` branch of the same repository | `contents: write` on the job only | Not triggered by pull requests (tag push only) | `.github/workflows/release.yml` |

## Persistence

- Durable state is the Git history of this repository: policy (`governance/`), templates (`templates/`, `wiki-templates/`) and the rendered Wiki snapshot (`docs/wiki/`).
- Workflow artifacts (`reusable-sbom.yml` with 90-day retention; `test-results` from `ci.yml` with the platform default) are the only run outputs that persist outside Git.
- `scripts/community_governance.py` writes nothing unless `--write` is given, and `write_staged` refuses to overwrite a divergent file or to write outside the output root.
- `governance/README.md` records that `project_v2` stays `null` until a token with `read:project` can inventory links; values are never guessed.
- `docs/screenshots/overall_dashboard.png` is a committed image that the `test-results` artifact also picks up.

## Provenance and evidence records produced

Under ADR-205 and ADR-208 a shared lane should produce typed evidence. Today:

| Record | Produced? | Evidence |
| --- | --- | --- |
| SBOM (CycloneDX, SPDX) for callers | Yes, for repositories that opt in | `.github/workflows/reusable-sbom.yml` |
| KEV match result | Job status and `::error::` lines only | `.github/workflows/reusable-kev-scan.yml` |
| Build provenance or signature | No workflow in this repository produces one | `.github/workflows/` contains no provenance or signing step |
| EC06 test receipt | No | No receipt schema or receipt output in this repository |
| Gate decision record | Step summary and job output only | `scripts/check_pr_approval.py` (`write_outputs`) |
| Governance audit report | JSON, only when a maintainer runs `audit` | `scripts/community_governance.py` |
| Release record | The step summary of `sync-release-branch` names tag, SHA and repository | `.github/workflows/release.yml` |

## Current state

Data flows are policy in, decision out: policy files are read at the ref the caller passes, GitHub API data is read with the job token, and the result is a job status, an output variable or a report. Nothing in this repository writes to another repository. The only write is the `release` branch update in this repository's own `release.yml` (`contents: write` on that job).

## Target state (v10.2.1)

- The interim contract index (`docs/ecosystem/contracts/contract-index.csv`) is published here until OD-4 names a permanent home (ADR-203, OD-4; EC10, EC17, EC18 and EC19 name it as their authority).
- One inventory authority, with an owner field, from which other inventories are derived (EI01, OD-1, ADR-210).
- Shared lanes record evidence as EC06 receipts with the ADR-208 result vocabulary, in a named evidence store with retention and an owner (EI18, EI28, ADR-208 decision 7).
- Release lanes produce checksums, SBOM, provenance and an EC07 component manifest through the reusable workflows, with signing only in `release.yml` (EB:B13, EI27, ADR-205 decision 8), so that flow F24 has a reviewed intake and flow F31 is denied by a tested control.

## Gaps

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-03 | The interim contract index is not on master, although EC10, EC17, EC18, EC19 and OD-4 point to it | `docs/ecosystem/contracts/` absent at d676dde | [#43](https://github.com/embeddedos-org/.github/issues/43) |
| GAP-04 | Registry: 26 entries, schema fixed at 26, no owner field, historical name `eosllm` for the repository now called eLLM | `governance/repositories.json`, `governance/repositories.schema.json` | EI01 ([embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66)), OD-1 |
| GAP-13 | No named evidence store, retention policy or owner; no EC06 receipts from shared lanes | `.github/workflows/reusable-sbom.yml` (artifact upload only); no receipt output in `.github/workflows/` | EI18 ([#58](https://github.com/embeddedos-org/.github/issues/58)) |
| GAP-25 | Engineering flows implemented here (approval-gated pull-request CI, policy fetch, linked-issue intake) have no flow-matrix row, required authority or negative acceptance | Table "Engineering flows without a flow ID"; `flow-matrix.csv` | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-26 | Formats other repositories depend on (allowlist policy, reusable-workflow inputs and outputs, `server.json`, `llms.txt` pair) have no contract row or recorded "no row needed" decision | Data objects table; `contract-index.csv`; EI29 acceptance | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
| GAP-27 | The registry carries no layer or plane, audited maturity or adoption variant, and OD-1 does not define the fields of the inventory authority | `governance/repositories.schema.json`; `open-decisions.md` OD-1 | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
