# AES-BLD-001 Toolchain Profile

Status: Active
Repository: `{{GITHUB_OWNER}}/{{REPOSITORY_NAME}}`
Standard: [AES-BLD-001](https://github.com/dlworrell/AES/blob/main/standards/AES-BLD-001-native-build-toolchain-and-distribution-parity.md)

`.aems/aes-bld-001.json` is the machine-readable copy that CI reads. Keep the two
in step.

## Language and tools

- Language: C23, without GNU extensions. There is no C++.
- Everyday path: CMake 3.21 or newer, CTest, Ninja and Clang 18, with LLVM's own
  binary tools and LLD. Clang and clang-tidy use the same major version.
- Portability path: Autoconf 2.69, Automake 1.16, GNU Make 4.0 and GCC 13, or
  newer, with GNU binutils.
- Libtool 2.4 and pkg-config 0.29 are in the machine-readable list because the
  AES-BLD-001 check needs the same list everywhere. This application uses neither.
- CI records the exact version of every tool in its evidence.

CMake 3.21 is the first release that knows C23. The Autotools path passes
`-std=c2x`, the spelling both compilers accept.

## Commands

| Step | CMake | Autotools |
|---|---|---|
| Prepare | `cmake --preset aes-clang` | `autoreconf -fvi`, then `../configure` from a separate directory |
| Build | `cmake --build --preset aes-clang` | `make` |
| Test | `ctest --preset aes-clang` | `make check` |
| Install | `cmake --install build/cmake-clang` | `make install`, and `make uninstall` to remove it |
| Source archive | None | `make distcheck` |

Both compilers run on both paths: use the `aes-gcc` preset, or `CC=clang` with
`configure`. The `aes-clang-sanitizers` preset runs the tests with
AddressSanitizer and UndefinedBehaviorSanitizer. The presets need the tools on
`PATH`. Put local changes in `CMakeUserPresets.json`, which Git ignores.

## Options

| Option | CMake | Autotools | Default |
|---|---|---|---|
| Warnings are errors | `{{PROJECT_SLUG_UPPER}}_WARNINGS_AS_ERRORS` | `--enable-warnings-as-errors` | On |

## What is installed

The program `bin/{{PROJECT_SLUG}}`, at the same path from both frontends. CI runs each
installed copy. There are no declared differences.

## Limits

- CI runs on Linux. macOS, Windows and cross-compilation are not tested.
- Once the tools are installed, no step uses the network.

## Waivers

None. Record any in `.aems/aes-bld-001-waivers.json`, with an owner, a reviewer,
the check that takes its place and an expiry date.
