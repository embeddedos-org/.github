# .github: Security architecture

- Status: Proposed
- Last verified against: master at d676dde
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Assets

| Asset | Why it matters | Path |
| --- | --- | --- |
| Workflow allowlist and approval policy | Decides which workflow files every repository may have and whose review starts pull-request CI/CD | `governance/workflows.json` |
| Repository registry | Lists repositories and the exact trusted automation actors exempt from the linked-issue policy | `governance/repositories.json` |
| Reusable workflow and policy code | Runs in the CI of every calling repository | `.github/workflows/`, `scripts/` |
| Caller template | Pins every rolled-out policy caller to a reviewed commit | `templates/workflows/pr-policy.yml` |
| `release` branch pointer | Consumers may track it as "latest released" | `.github/workflows/release.yml`, `STANDARDS.md` |
| Organisation defaults | The disclosure channel and intake forms that every repository without its own copy inherits | `SECURITY.md`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/PULL_REQUEST_TEMPLATE.md` |
| Organisation profile | The public front page of the organisation | `profile/README.md` |

## Trust boundaries and zones (ADR-207)

**Zones.** ADR-207 keeps seven trust zones; the glossary defines zone Z5 as "engineering, CI, simulation and offline signing". This repository runs only in zone Z5: its reusable workflows are the **pull-request CI identity** of the end-to-end flow's cross-stage authority table, which may build and test untrusted contributions after an approving review, and must never access signing keys or release tokens or publish (negative test: flow F31). Within Z5 the design keeps the release reviewer and the release signer as separate authorities (rows "Release review" and "Release signing", flows F24, F25, F31).

**Diagrams 04 and 06.** `diagrams/06-runtime.mmd` draws zones Z0 to Z4 and Z6 on the gateway and device; it has no Z5 node and no `.github` node. `diagrams/04-hardware-authorization.mmd` ends in the node SIGN ("Independent product release policy passes?"); the owner of that release policy is open decision OD-11 (`.github` release rules, eSec, or a split). No code in this repository implements that node today.

```mermaid
flowchart LR
  subgraph Untrusted["Untrusted input"]
    PR["Pull request content and metadata"]
    EXT["External downloads: npm tools, CISA CSV, EoSim tags"]
  end
  subgraph Z5["Zone Z5: CI in each repository (pull-request CI identity)"]
    GUARD["Workflow guard (runs before approval)"]
    LIP["Linked-issue policy (runs before approval)"]
    GATE["Approval gate"]
    CICD["CI/CD jobs (after approval)"]
  end
  subgraph Z5R["Zone Z5, separate authorities (target, not in this repository)"]
    REV["Release reviewer: not the author, not an agent"]
    SIGNER["Release signer under the release policy (OD-11)"]
  end
  subgraph Policy["Policy source: embeddedos-org/.github"]
    WJ["governance/workflows.json"]
    RJ["governance/repositories.json"]
    SCR["scripts/"]
  end
  REVIEW["Trusted reviewer: owner, member, collaborator or listed bot"]
  PR --> GUARD
  PR --> LIP
  PR --> GATE
  REVIEW -->|"approving review"| GATE
  GATE -->|"approved = true"| CICD
  WJ --> GUARD
  WJ --> GATE
  RJ --> LIP
  SCR --> GUARD
  SCR --> GATE
  SCR --> LIP
  EXT --> CICD
  CICD -.->|"flow F24: reviewed candidate and evidence (target)"| REV
  REV -.-> SIGNER
  CICD -.-x|"flow F31: denied"| SIGNER
```

| Boundary | From | To | Control at the boundary |
| --- | --- | --- | --- |
| Contribution to CI/CD | Pull request author | CI/CD jobs of a repository | Approval gate: non-draft pull request, at least one trusted approving review, no outstanding change request (`scripts/check_pr_approval.py`) |
| Caller repository to policy | Calling repository | Policy and scripts in this repository | The guard, the gate and the linked-issue policy check out policy and scripts from `embeddedos-org/.github` at the `policy_ref` the caller passes, without persisted credentials (`.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/linked-issue-policy.yml`) |
| Policy change | Contributor | `governance/`, `.github/workflows/` | CODEOWNERS entries for both paths (`.github/CODEOWNERS`); linked-issue policy and approval-gated CI on this repository (`.github/workflows/pr-policy.yml`, `.github/workflows/ci.yml`). Design requirement: policy changes are reviewed and checked before they reach callers (ADR-205, ADR-210, EB:B13) |
| Public reporting | Reporter | Maintainers | Private channel (email or private security advisory), never a public issue (`SECURITY.md`, `.github/ISSUE_TEMPLATE/config.yml`) |

## Forbidden flows this repository must deny

The baseline [flow matrix](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/flow-matrix.csv) lists seven forbidden flows. Required controls, by flow:

| Flow | Forbidden path | Applies to `.github`? | Required control | Present today |
| --- | --- | --- | --- | --- |
| flow F31 | Z5 coding agent or CI identity to Z5 production signing key | Yes | Pull-request CI identity never holds or reaches a production signing key; self-sign and self-approve attempts are rejected; signing steps only in `release.yml` on tag push (ADR-205 decisions 8 and 9 and verification; EB:B13) | No signing key or signing step in any workflow here (`.github/workflows/`); CI/CD held until a trusted review (`scripts/check_pr_approval.py`). The guard-level placement check and a negative test are target state (EB:B13) |
| flow F28 | Z3 to Z0 output or driver | No | Runtime control; no runtime component here | Not applicable |
| flow F29 | Z3 to Z1 key export or audit deletion | No | Runtime control | Not applicable |
| flow F30 | Z2 ordinary or Z3 to Z4 activation or slot write | No | Runtime control | Not applicable |
| flow F32 | Z6 cloud or fleet to Z0 actuator | No | Runtime control | Not applicable |
| flow F33 | Z3 model worker to arbitrary network or device node | No | Runtime control | Not applicable |
| flow F34 | MQTT topic to Z0 raw actuation | No | Runtime control | Not applicable |

## Identities, keys and signing (ADR-205)

- **Job token.** Workflows use the per-run `github.token`. `ci.yml`, `pr-policy.yml`, `scheduled.yml`, `release.yml`, `reusable-workflow-guard.yml`, `reusable-approval-gate.yml` and `linked-issue-policy.yml` declare `contents: read` at workflow level; the gate and the linked-issue policy add read access to pull requests (and issues for the policy). The `sync-release-branch` job in `release.yml` declares `contents: write` to move the `release` branch. A called workflow cannot hold more permissions than its caller grants (comment in `.github/workflows/ci.yml`, job `approval`).
- **Trusted reviewers.** Repository owners, members and collaborators, plus `approval.trusted_bot_reviewers` (`governance/workflows.json`, `scripts/check_pr_approval.py`).
- **Trusted automation actors.** An exact, case-sensitive list in `governance/repositories.json`; names, labels and branch prefixes never grant an exemption (`governance/README.md`).
- **Signing keys.** This repository holds no signing keys and no workflow in it signs anything (`.github/workflows/`). Under ADR-205 decision 1 the release signer acts under a release policy whose owner is open decision OD-11; it is never ebuild. Those rules are target state.

## Supply-chain controls

Present today:

- The seven-file workflow allowlist, enforced by `scripts/check_workflow_allowlist.py` through `.github/workflows/reusable-workflow-guard.yml` and this repository's `ci.yml` job `workflow-guard`.
- An opt-in SBOM workflow producing CycloneDX and SPDX (`.github/workflows/reusable-sbom.yml`) and an opt-in KEV scan over an SBOM (`.github/workflows/reusable-kev-scan.yml`).
- Eight action references pinned by full commit SHA ([DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md#github-actions)).
- Caller templates pin the linked-issue policy to a reviewed commit (`templates/workflows/pr-policy.yml`, `POLICY_COMMIT_SHA`); `AGENTS.md` requires reusable workflow consumers to pin a full commit SHA.
- The EoSim installer accepts only `vX.Y.Z` tags that exist upstream and checks the installed version (`.github/actions/install-eosim/resolve_eosim_tag.py`, `.github/actions/install-eosim/action.yml`).
- `STANDARDS.md` requires a framework claim to link evidence and an enforcing workflow, or to be labelled aspirational.

## Controls present today

| Control | Path |
| --- | --- |
| Approval gate holds pull-request CI/CD until a trusted approving review | `.github/workflows/reusable-approval-gate.yml`, `scripts/check_pr_approval.py`, `tests/community/test_pr_approval.py` |
| Workflow allowlist guard | `.github/workflows/reusable-workflow-guard.yml`, `scripts/check_workflow_allowlist.py`, `tests/community/test_workflow_allowlist.py` |
| Linked-issue policy with an exact automation allowlist and a SHA-pinned policy reference | `.github/workflows/linked-issue-policy.yml`, `scripts/validate_linked_issue.py`, `tests/community/test_linked_issue.py` |
| Read-only workflow-level token permissions in the seven files listed under identities | `.github/workflows/ci.yml`, `.github/workflows/pr-policy.yml`, `.github/workflows/scheduled.yml`, `.github/workflows/release.yml`, `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/linked-issue-policy.yml` (`permissions:`) |
| Checkouts of policy code without persisted credentials | `.github/workflows/reusable-workflow-guard.yml`, `.github/workflows/reusable-approval-gate.yml`, `.github/workflows/linked-issue-policy.yml` (`persist-credentials: false`) |
| `pull_request` (not `pull_request_target`) for the PR policy | `.github/workflows/pr-policy.yml`, `templates/workflows/pr-policy.yml` |
| Generator writes only inside its output root and never overwrites a divergent file | `scripts/community_governance.py` (`write_staged`), `tests/community/test_governance.py` |
| Code owners for workflows and governance policy | `.github/CODEOWNERS` |
| Private disclosure channel and intake routing | `SECURITY.md`, `.github/ISSUE_TEMPLATE/config.yml` |
| Pull request checklist item: no secrets, credentials, internal hostnames or production data | `.github/PULL_REQUEST_TEMPLATE.md` |
| Rule: no credentials, private vulnerability details or production data in this public repository | `AGENTS.md` |

## Controls the design requires

| Requirement | Source |
| --- | --- |
| Signing and evidence lanes run only in `release.yml`, `scheduled.yml` or `ci.yml` under the allowlist and approval gate; signing identities are never available to pull-request CI; no new workflow file for signing | ADR-205 decision 8, EB:B13 |
| The workflow guard verifies that signing steps appear only in `release.yml` and that this job is not triggered by pull requests | ADR-205 verification, EB:B13 |
| Deny flow F31 with a negative test: a CI or agent identity that attempts to self-sign or self-approve is rejected | Flow matrix flow F31; ADR-205; EB:B13 |
| A reviewed release intake for flow F24: source digest, tests and role separation; unapproved candidates rejected | Flow matrix flow F24; EB:B13, EI27 |
| No autonomous agent invokes an irreversible operation (programming, fuse, erase, signing); pull-request CI, agents and browsers cannot sign or program | ADR-205 decision 9, EI10 |
| Artifact manifest, SBOM and provenance for releases; signature verification; fork pull requests isolated from signing credentials | EB:B13 |
| Actions pinned by full commit SHA and hashed lockfiles; one KEV owner for the reusable KEV scan | EB:B13 |
| The release reviewer is a person who is not the change author and not an agent; at least two code owners per first-profile repository | ADR-210 decision 5 and verification; end-to-end flow cross-stage table; EB:B13, EB:B18, OD-7 |
| A G0 security admission status (admitted or not admitted) is recorded for each candidate profile component, without details in public files | EI15, ADR-205, ADR-207 |
| Required jobs are real (no `continue-on-error`, no `\|\| true`) | ADR-208 decision 5, EI18 |

## Private advisories

Open security findings are tracked through private security advisories (backlog item EI15); this document does not describe them.

## Current state

The repository's security role is policy: who may start CI/CD, which workflow files may exist, which automation is exempt from intake rules, and where vulnerabilities are reported. It runs only in zone Z5, holds no keys and runs no signing. Its own CI uses the controls it publishes.

## Target state (v10.2.1)

`.github` ratifies ADR-205 for CI and signing separation and expresses release and signing separation in reusable `release.yml` rules (ADR-205 ratification table), whichever way OD-11 assigns the policy text. It references ADR-210 and adds the release-reviewer rule to the approval gate. It denies flow F31 with a tested control and gives flow F24 a reviewed intake (EB:B13). It runs the EI15 private-advisory track and records, at G0 exit, an admission status (admitted or not admitted) for each candidate profile component without details (EI15 acceptance criteria).

## Gaps that are not security findings

| ID | Gap | Evidence | Tracked by |
| --- | --- | --- | --- |
| GAP-02 | ADR-205 not yet ratified here | No `decisions/RATIFY-ADR-205.md` at d676dde | [#59](https://github.com/embeddedos-org/.github/issues/59) |
| GAP-14 | Release and signing separation rules for reusable `release.yml` are not yet written | `.github/workflows/release.yml` has only `sync-release-branch` | EB:B13 ([ebuild#563](https://github.com/embeddedos-org/ebuild/issues/563)) |
| GAP-17 | `SECURITY.md` gives a default supported-versions table and response timelines; ADR-210 says support is declared only after qualification and no term is promised yet. No compatibility or LTS policy document exists | `SECURITY.md` ("Supported Versions", "Response SLA"); no LTS policy file in the repository | EB:B18 ([#55](https://github.com/embeddedos-org/.github/issues/55)) |
| GAP-19 | No place in this repository records the EI15 process or the G0 admission status per candidate component | `SECURITY.md` covers reporting only | EI15 ([#56](https://github.com/embeddedos-org/.github/issues/56)) |
| GAP-25 | The flow matrix has no row, required authority or negative acceptance for the approval-gated pull-request CI flow and the policy fetch that this repository implements in zone Z5 | `flow-matrix.csv`; `.github/workflows/reusable-approval-gate.yml` | tracked in [.github#64](https://github.com/embeddedos-org/.github/issues/64) |
