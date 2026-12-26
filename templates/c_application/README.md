<!--
SPDX-FileCopyrightText: 2026 Donovan Worrell and Just a Geek LLC

SPDX-License-Identifier: Apache-2.0
Catalyst-File-ID: urn:uuid:d8086d04-4b53-4925-9653-e0cddb29f6d3
-->

# C application template

Template: `c_application`, version 0.2.0

A small, working C23 command-line program that builds two independent ways, with CMake and
with GNU Autotools, as
[AES-BLD-001](https://github.com/dlworrell/AES/blob/main/standards/AES-BLD-001-native-build-toolchain-and-distribution-parity.md)
requires. Its CI calls the AEMS checks for that standard and for AES-SEC-001.

```sh
python3 tools/new_project.py c_application ../my_project \
    --set PROJECT_NAME="My Project" \
    --set PROJECT_SLUG=my_project \
    --set PROJECT_DESCRIPTION="What it does, in one line" \
    --set GITHUB_OWNER=my-account
```

| Value | Meaning | If left out |
|---|---|---|
| `PROJECT_NAME` | The name people read | Required |
| `PROJECT_SLUG` | The name in code and file names: lower-case letters, digits and `_` | Required |
| `PROJECT_DESCRIPTION` | One line of plain text | Required |
| `GITHUB_OWNER` | The GitHub account | Required |
| `REPOSITORY_NAME` | The GitHub repository | The slug |
| `VERSION` | The first version | 0.1.0 |

[`examples/c_application`](../../examples/c_application/) is the result for one set of values. CI
runs every AES-BLD-001 job on it.

The template adds no license, `ADR-0000` or agent files. Choose a license, and take
the others from [`adr`](../adr/README.md) and
[`agent_instructions`](../agent_instructions/README.md).
