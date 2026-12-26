<!--
SPDX-FileCopyrightText: 2026 Donovan Worrell and Just a Geek LLC

SPDX-License-Identifier: Apache-2.0
Catalyst-File-ID: urn:uuid:fcbb7602-99a0-4cbd-86dc-7a516371fde3
-->

# Examples

One project made from each C template, with the values in
[`values.json`](values.json). They are generated: change the template, never the
copy.

- [`c_library`](c_library/README.md)
- [`c_application`](c_application/README.md)

After changing a template, write them again from the repository root:

```sh
scripts/update-examples.sh
```

A test fails when an example differs from its template, and CI runs every
AES-BLD-001 job on both.
