<!--
SPDX-FileCopyrightText: 2026 Donovan Worrell and Just a Geek LLC

SPDX-License-Identifier: Apache-2.0
Catalyst-File-ID: urn:uuid:046cd4f4-3ff9-4708-beac-768eeda4c154
-->

# Repository manifest

`aes-manifest.yaml` is the starting manifest for a governed repository, under
AES-003. Copy it to the root of a new repository and replace the `{{...}}`
values.

The C templates carry their own `aes-manifest.yaml`, which adds AES-BLD-001 and
AES-SEC-001 and is filled in by `tools/new_project.py`. A change here doesn't
reach them by itself. A test fails until they have every line of this one.

It claims nothing that a new repository has not earned: the Project Zero state
is `UNINITIALIZED` and nothing is certified.

| Left open | Who settles it |
|---|---|
| `repository.role` | The owner, when the purpose is decided |
| `repository.class`, `governance.inventory_revision` | Catylist, when the repository is in its [inventory](https://github.com/dlworrell/Catylist/blob/main/inventory/repositories.json) |
| `standards.applicable` beyond the three listed | The owner. A repository with C or C++ adds AES-BLD-001 and AES-SEC-001 |

The keys follow AES-003 0.4.0. The keys it shares with earlier versions are
unchanged.
