<!--
SPDX-FileCopyrightText: 2026 Donovan Worrell and Just a Geek LLC

SPDX-License-Identifier: Apache-2.0
Catalyst-File-ID: urn:uuid:40c0f98a-13f0-495b-bc87-1d4858c17499
-->

# Project Zero template

Template: `project_zero`, version 0.2.0

Gives a new or existing repository the Project Zero checks: the workflow, the
engine, the helper that publishes verified commits, a command wrapper and the
default readiness profile. [`template.json`](template.json) lists every file.

## Install it

Copy each `source` to its `target` from one commit of this repository, and write
that commit in the pull request. Then, in the new repository:

```sh
bash scripts/project-zero inspect --repository-state new
```

The report goes to `build/project-zero-report/`. The first run normally says
`REMEDIATION REQUIRED` and lists what is missing. Installing the template
certifies nothing.

On GitHub, use Actions > Project Zero > Run workflow. It only reports unless
someone picks a different `mutation_policy`.

## Version pin

The installed files are a fixed copy. They do not update themselves, and nothing
is fetched from this repository when they run. The pin is the pair recorded at
installation: the template version and the source commit.

To update, copy the whole set again from a newer commit in one pull request.
Do not mix versions: the workflow and `tools/project_zero_commit.py` share their
arguments and outputs.

## The verified-commit publisher

`tools/project_zero_commit.py` publishes the fixes that Project Zero proposes. It
stops with an error in these cases. Each has a test in
[`tests/test_project_zero_commit.py`](../../tests/test_project_zero_commit.py):

| Case | Test |
|---|---|
| The base branch moved after the fix was computed | `test_refuses_when_base_moved` |
| The fix branch already holds other work | `test_refuses_divergent_existing_branch` |
| The target is the base or default branch | `test_refuses_default_branch` |
| GitHub does not report the commit as verified, or its ID or parent is wrong | `test_rejects_unsigned_missing_invalid_and_wrong_ancestry` |

The last check can only run after GitHub has made the commit. A commit that fails
it stays on the fix branch, and no pull request is opened for it.

```sh
python3 -m unittest tests.test_project_zero_commit
```
