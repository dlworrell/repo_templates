<!--
SPDX-FileCopyrightText: 2026 Donovan Worrell and Just a Geek LLC

SPDX-License-Identifier: Apache-2.0
Catalyst-File-ID: urn:uuid:1b144b1b-fb78-44b2-8f60-55739f0c1470
-->

# repo_templates

Canonical repository templates for Just a Geek LLC and the broader Atarix engineering ecosystem.

This repository defines repeatable starting points for new software, documentation, firmware, FPGA, and company repositories. Templates are intended to keep project layout, documentation, CI, licensing, and engineering practices consistent across all future work.

## Purpose

`repo_templates` exists to make new repositories boring, repeatable, and professional from the first commit.

Each template should provide:

- A standard directory structure.
- Baseline documentation.
- GitHub issue and pull request templates.
- CI workflow scaffolding.
- Formatting and static-analysis configuration.
- Build-system boilerplate where appropriate.
- Placeholder tokens for project-specific metadata.

## Initial Template Set

The first production milestone is `repo_templates` v1.0.

Working project templates:

- [`c_library`](templates/c_library/README.md): a C23 static library.
- [`c_application`](templates/c_application/README.md): a C23 command-line
  program.

Both build independently with CMake and with GNU Autotools, under AES-BLD-001.
[`examples/`](examples/README.md) holds one generated copy of each, which CI
builds and tests. Create a project with `tools/new_project.py`; the template
READMEs show the command.

Planned templates:

- `company` — organization, business, and governance repositories.
- `documentation` — documentation-only repositories.

Future templates may include C++, Python, iOS, embedded firmware, FPGA, web services, research projects, and hardware projects.

Available governance scaffolds:

- [`project_scope`](templates/project_scope/README.md): a self-contained scope,
  evidence locations and a read-only root caller under Catylist ADR-0004.
- [`agent_instructions`](templates/agent_instructions/README.md): root and scope
  `CLAUDE.md`, root `AGENTS.md` and minimal `.claude/` routing under Catylist
  ADR-0005, including the ring 0 and agent title-line rules (ADR-0000, ADR-0011).
- [`adr`](templates/adr/README.md): the standard ADR-0000 that adopts the
  Catylist Code of Conduct (ring 0) in each governed repository.
- [`dev_environment`](templates/dev_environment/README.md): `scripts/dev-setup.sh`
  and `.gitmessage`, which check and fix a clone's local Git setup (signing,
  tracking, merge-based pulls) as the AEMS Git workflow prompt describes.

- [`project_zero`](templates/project_zero/README.md): the Project Zero
  workflow, engine and verified-commit publisher.
- [`repository_manifest`](templates/repository_manifest/README.md): a starting
  `aes-manifest.yaml` under AES-003, with the undecided fields marked.

These scaffolds require explicit parameter replacement and project evidence;
their presence does not establish adoption, verification or production readiness.

## Layout

```text
repo_templates/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── shared/
│   ├── licenses/
│   ├── github/
│   ├── docs/
│   └── config/
├── templates/
│   ├── company/
│   ├── c_library/
│   ├── c_application/
│   └── documentation/
├── scripts/
├── tools/
└── examples/
```

## Placeholder Tokens

Templates use double-brace placeholders. `tools/new_project.py` fills in the ones
that the C templates use, and stops if any is left:

```text
{{PROJECT_NAME}}
{{PROJECT_SLUG}}
{{PROJECT_DESCRIPTION}}
{{AUTHOR_NAME}}
{{ORGANIZATION_NAME}}
{{YEAR}}
{{LICENSE}}
{{VERSION}}
{{GITHUB_OWNER}}
{{WEBSITE}}
```

## Daily, Fitment and Release Branches

Repositories that adopt Catylist ADR-0013 work in three branches: topic
branches merge into `dev-daily` (the daily merge scope), AEMS promotes
`dev-daily` into `fitment` where its agents review documentation and tests and
send findings to the authors, and `fitment` is promoted into `main` for
release. They install:

- `rulesets/protect-integration-branches.json`, applied by AEMS, which gives
  `dev-daily` and `fitment` the default-branch rules;
- `shared/github/workflows/ci.yml` as `.github/workflows/ci.yml` (or the same
  branch triggers in the repository's existing CI), with its own test command;
  and
- `shared/github/workflows/release.yml` as `.github/workflows/release.yml`,
  which tests `main` and parks at the `release` environment until the owner
  approves the tag.

Project Zero verifies adoption with the
`.aems/project-zero/profiles/adr-0013/profile.json` profile: it adds high
findings for a missing `dev-daily` or `fitment` branch, CI that does not run on
them, and a release workflow without the `release` approval gate. The default
profile is unchanged, so repositories that have not adopted ADR-0013 still
certify.

## Distributed AES-SEC-001 Controls

Native-code repositories receive the centrally maintained AEMS governance
baseline from:

- `shared/config/.clang-tidy`;
- `shared/config/clang-tidy-aes-sec-001.yml`; and
- `shared/github/workflows/aes-sec-001-governance.yml`.

The two shared Clang-Tidy files and the repository-root policy are intentionally
byte-identical. Generated repositories install either shared configuration as
`.clang-tidy` and copy the shared workflow to
`.github/workflows/aes-sec-001-governance.yml`. The workflow calls the AEMS
reusable control at `@main`, reports review-required primitives as warnings,
and blocks the adopted AES-SEC-001 banned APIs.

The workflow runs on every pull request and on pushes to `main`, `dev-daily`
and `fitment`, the Catylist ADR-0013 branches described above. A repository
that has adopted ADR-0013 gets the check on its integration branches with no
change. A repository that has not can copy the workflow unchanged: a push
trigger for a branch that does not exist never fires, so there is no need to
create `dev-daily` or `fitment` only for this workflow.

## Catylist Conformance

A repository in the Catylist inventory copies
`shared/github/workflows/catylist-conformance.yml` to
`.github/workflows/catylist-conformance.yml`. It calls the AEMS check that
compares the manifest, scopes, rulesets and commit signatures with the
inventory entry. It is report-only, so it never blocks a merge. The AEMS commit
appears twice, and both must be the same when you update it. This repository's
own copy is byte-identical.

## Versioning

Templates are versioned like software. Projects created from a template should record the source template name and version in their project charter or README.

## License

The templates are provided under the license selected for this repository. Individual generated projects may use a different license if specified during creation.

## Releasing

Changes move `dev-daily` → `fitment` → `main`, and a release is published only after the owner approves it. See [docs/RELEASING.md](docs/RELEASING.md).
