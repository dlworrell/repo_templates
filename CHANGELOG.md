# Changelog

All notable changes to `repo_templates` will be documented in this file.

This project follows semantic versioning once the first tagged release is created.

## [Unreleased]

### Changed

- Project Zero remediation pull requests now carry GitHub-verified commits
  created through the GraphQL `createCommitOnBranch` API
  (`tools/project_zero_commit.py`) instead of unsigned local `git commit` /
  `git push`, implementing AES-DEV-001-R005 (Catylist ADR-0006 rule 5). The
  `project_zero` template (now 0.2.0) distributes the helper, and the checkout
  no longer persists credentials.
- `shared/github/workflows/aes-sec-001-governance.yml` now runs on pushes to
  `dev-daily` and `fitment` as well as `main`, following the Catylist ADR-0013
  branch model, and stays byte-identical to this repository's own copy.
  Repositories that copy it get the governance check on those integration
  branches. A repository without them is unaffected, because a push trigger for
  a branch that does not exist never fires, so it need not create the branches
  just for this workflow. See "Daily, Fitment and Release Branches" in
  `README.md` to adopt the branch model.

### Added

- `aes-manifest.yaml`, this repository's own AES-003 manifest.
- `shared/github/workflows/catylist-conformance.yml`, a report-only caller of
  the AEMS check against the Catylist inventory (Catylist issue 23).
- `c_library` and `c_application` 0.2.0: working C23 projects with independent
  CMake and Autotools builds under AES-BLD-001, replacing the README-only stubs
  (#5). `tools/new_project.py` creates a project from either one, `examples/`
  keeps a generated copy of each, and CI runs every AES-BLD-001 job on both.
- `repository_manifest`: a starting `aes-manifest.yaml` (#13).
- Project Zero template guide: installing, the version pin, and what the
  verified-commit publisher refuses (#1, #13).

- Governed project-scope and agent-instruction scaffolds for Catylist #26,
  citing ADR-0004/0005, with read-only CI wiring, visible unconfigured failure
  and ignored personal agent settings.

- Initial repository purpose and roadmap.
- Planned template categories for company, C library, C application, and documentation repositories.
- Versioned repository ruleset definitions in `rulesets/` (`protect-default-branch`, `protect-release-tags`) consumed by AEMS, with `tools/verify_rulesets.py` and tests enforced in `verify.yml`.
