# embeddedos-org/.github

Organization-wide configuration repository for the
[EmbeddedOS](https://github.com/embeddedos-org) GitHub organization. It holds
the org profile page, the default community-health files, issue and pull
request templates, reusable CI workflows, and the governance tooling that the
other EmbeddedOS repositories share.

This repository contains **no product source code**. Product changes belong in
the repository that owns the component.

## Status

Active, and maintained alongside the product repositories. The Python
governance tools and their tests in `tests/community/` are working and run in
CI. Some parts are less finished:

- The reusable SBOM, CISA KEV and `server.json` workflows are opt-in. Nothing
  runs them until a repository calls them.
- `tests/functional/`, `tests/performance/` and `tests/simulation/` hold
  placeholder tests. They pass, but they do not exercise any code in this
  repository.
- `docs/wiki/` is a source-controlled Wiki snapshot. It has not been published
  as the repository's GitHub Wiki yet (see [`AGENTS.md`](AGENTS.md)).
- `audit-2026-05/` is a frozen historical audit record, not current policy.

## Where it fits in EmbeddedOS

EmbeddedOS is split into independently versioned repositories. This one sits in
the org and public layer, next to the org landing repository and the public
websites. It supplies the shared community files, CI building blocks and
governance rules. It provides no runtime or build dependency for any product.

## What it provides

### Org profile and community defaults

GitHub uses these files for every repository in the organization that does not
ship its own copy.

| Path | What it is |
| --- | --- |
| [`profile/README.md`](profile/README.md) | Org profile page shown at <https://github.com/embeddedos-org>. |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | Contributor Covenant 2.1. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Short org-wide contribution guide that points to per-repository guides. |
| [`SECURITY.md`](SECURITY.md) | Org-wide vulnerability disclosure policy. |
| [`COMMUNITY.md`](COMMUNITY.md) | Which surface to use: Issues, Discussions, Projects, Wikis, pull requests, security reports. |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) | Bug, feature and documentation issue forms. `config.yml` turns off blank issues and links to the security policy, org Discussions and the repository directory. |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | Default pull request template. |

### Reusable CI building blocks

Other repositories call these. Usage examples are in the header comment of each
file.

| Path | What it does |
| --- | --- |
| [`.github/workflows/linked-issue-policy.yml`](.github/workflows/linked-issue-policy.yml) | Reusable check: every open pull request must close an issue in the same repository. Only actors listed in `governance/repositories.json` (currently `dependabot[bot]`) are exempt. Callers pin it to a full commit SHA; the caller template is [`templates/workflows/pr-policy.yml`](templates/workflows/pr-policy.yml). |
| [`.github/workflows/reusable-workflow-guard.yml`](.github/workflows/reusable-workflow-guard.yml) | Fails when the caller's `.github/workflows/` contains a file that [`governance/workflows.json`](governance/workflows.json) does not allow. Every repository calls it from its `ci.yml`. |
| [`.github/workflows/reusable-approval-gate.yml`](.github/workflows/reusable-approval-gate.yml) | Holds pull-request CI/CD until the pull request has an approving review from an owner, member, collaborator or a review bot listed under `approval.trusted_bot_reviewers` in [`governance/workflows.json`](governance/workflows.json), with no outstanding "changes requested". Pushes, tags, schedules and manual runs are not gated. Logic: [`scripts/check_pr_approval.py`](scripts/check_pr_approval.py). |
| [`.github/workflows/reusable-sbom.yml`](.github/workflows/reusable-sbom.yml) | Generates CycloneDX and SPDX SBOMs for a path and uploads them as artifacts. Opt-in. |
| [`.github/workflows/reusable-kev-scan.yml`](.github/workflows/reusable-kev-scan.yml) | Fails a build when a component in the caller's SBOM matches an entry in the CISA Known Exploited Vulnerabilities catalog. Matching is conservative, so false positives are possible. Opt-in. |
| [`.github/workflows/reusable-server-json.yml`](.github/workflows/reusable-server-json.yml) | Validates an MCP `server.json` (required fields, and optionally an exact version match). Opt-in. |
| [`.github/actions/install-eosim/`](.github/actions/install-eosim/) | Composite action that installs [EoSim](https://github.com/embeddedos-org/EoSim) from a validated git tag (default `3.0.2`) and fails closed on a missing tag. |

### Checks that run on this repository

| Workflow | What it does |
| --- | --- |
| [`ci.yml`](.github/workflows/ci.yml) | Runs the `tests/community`, `functional`, `performance` and `simulation` suites with pytest, plus a cppcheck pass that never fails the build. When the matching files change it also runs the governance tests, `scripts/check-product-canon.py` (retired product names, wrong product and book counts), markdownlint and an offline lychee link check. Its `workflow-guard` job checks this repository against the workflow allowlist. |
| [`pr-policy.yml`](.github/workflows/pr-policy.yml) | Applies the linked-issue policy to pull requests on this repository. |
| [`scheduled.yml`](.github/workflows/scheduled.yml) | Weekly (Mondays 06:00 UTC) broken-link crawl of <https://embeddedos-org.github.io> and the org profile page. |
| [`release.yml`](.github/workflows/release.yml) | On a `vX.Y.Z` tag, moves the `release` branch to that commit. Its `sync-release-branch` job is the reference copy that product repositories carry in their own `release.yml`; see [`STANDARDS.md`](STANDARDS.md). |

### Workflow allowlist

Each repository may only have these workflow files: `ci.yml`, `pr-policy.yml`,
`codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml` and `docs.yml`.
The list, what each file is for, and the few per-repository exceptions are in
[`governance/workflows.json`](governance/workflows.json). Add a job to one of
these files rather than adding a workflow file; the guard fails CI otherwise.

On pull requests, CI/CD runs only after review. Until a maintainer or a
trusted review bot approves, only the review-stage checks run (the workflow
guard and the linked-issue policy). The approval starts CI/CD, and later
pushes to an approved pull request run it again. A maintainer can run CI by
hand on any branch with "Run workflow".

### Governance tooling

| Path | What it does |
| --- | --- |
| [`governance/repositories.json`](governance/repositories.json) | Authoritative registry of the organization's 26 repositories: visibility, lifecycle, category, default branch. Schema: [`repositories.schema.json`](governance/repositories.schema.json). See [`governance/README.md`](governance/README.md). |
| [`scripts/community_governance.py`](scripts/community_governance.py) | `audit` reads live repository settings and reports differences from the registry. `generate` renders the workflow and Wiki files into a staging directory. It does not change repositories. |
| [`scripts/validate_linked_issue.py`](scripts/validate_linked_issue.py) | The logic behind the linked-issue policy. |
| [`scripts/check-product-canon.py`](scripts/check-product-canon.py) | Canonical product-roster validator (13 products, 14 books). |
| [`scripts/check-llms-drift.py`](scripts/check-llms-drift.py) | Checks that a repository's `llms.txt` / `llms-full.txt` pair is in sync with its source documents. |
| [`wiki-templates/`](wiki-templates/) | Canonical six-page Wiki templates used for rollout. [`docs/wiki/`](docs/wiki/) is the rendered copy for this repository. |

## Running the checks locally

Requires Python 3 with `pytest`, `pyyaml` and `jsonschema` (the packages CI
installs). From the repository root:

```bash
# Governance, linked-issue, install-eosim and canon-validator tests (36 tests)
python3 -m pytest tests/community/ -v

# Canonical product-roster check
python3 scripts/check-product-canon.py

# Every suite CI runs, in one go
python3 run_all_tests.py
```

`run_all_tests.py` also runs the placeholder functional, performance and
simulation suites described under [Status](#status). The performance suite
uses fixed timing thresholds, so its result depends on the machine.

[`AGENTS.md`](AGENTS.md) lists the full validation steps for governance changes,
including a YAML parse of `.github/` and markdownlint.

## Repository layout

```text
.github/            Issue/PR templates, workflows, install-eosim action
profile/            Org profile page (profile/README.md)
governance/         Repository registry and its JSON schema
scripts/            Governance, linked-issue, canon and llms.txt checks
templates/          Caller workflow templates for rollout
wiki-templates/     Canonical Wiki pages
docs/               Org standards and audits; docs/wiki/ Wiki snapshot
tests/              community/ (real tests) and placeholder suites
audit-2026-05/      Frozen 2026-05 audit record (not current policy)
```

## Documentation

- [`STANDARDS.md`](STANDARDS.md): tag scheme, release model, and the frameworks
  each repository may claim. A claim without linked evidence and an enforcing
  workflow is treated as aspirational.
- [`docs/knowledge-base-standard.md`](docs/knowledge-base-standard.md): the
  `llms.txt` / `llms-full.txt` knowledge-base pair and its drift check.
- [`docs/install-eosim-standard.md`](docs/install-eosim-standard.md): why and
  how to install EoSim in CI through the shared action.
- [`docs/reusable-server-json-standard.md`](docs/reusable-server-json-standard.md):
  adopting the shared `server.json` check.
- [`docs/mcp-api-layer-audit.md`](docs/mcp-api-layer-audit.md): a dated audit
  of the MCP and API surfaces across the organization's repositories.
- [`AGENTS.md`](AGENTS.md): change rules for this repository.
- Developer portal: <https://embeddedos-org.github.io>

## Editing the profile

Keep [`profile/README.md`](profile/README.md) short. It is the front door, not a
manual. Anything that takes more than about five minutes to read belongs on the
[developer portal](https://embeddedos-org.github.io) and should be linked from
the profile instead.

## Contributing

Open a pull request against `profile/README.md` for copy, link or badge
changes, or against `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md` or `SECURITY.md`
for org-wide policy changes. Pull requests must close an issue in this
repository (for example `Fixes #123`). For a governance contract change, update
the registry, schema, generator, templates and tests together, as described in
[`AGENTS.md`](AGENTS.md). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the
general rules, and open an issue first for larger restructures.

Report security problems privately as described in [`SECURITY.md`](SECURITY.md),
not in public issues.

## License

MIT. See [`LICENSE`](LICENSE).
Copyright (c) 2025-2026 EmbeddedOS Project — Srikanth Patchava and contributors.
