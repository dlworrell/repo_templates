# {{PROJECT_NAME}}

{{PROJECT_DESCRIPTION}}

## Use it

```c
#include <{{PROJECT_SLUG}}/{{PROJECT_SLUG}}.h>
```

```sh
cc main.c $(pkg-config --cflags --libs {{PROJECT_SLUG}})
```

## Build and test

With CMake and Clang, the everyday path:

```sh
cmake --preset aes-clang
cmake --build --preset aes-clang
ctest --preset aes-clang
```

The presets `aes-gcc` and `aes-clang-sanitizers` work the same way.

With Autotools and GCC, from a build directory of its own:

```sh
autoreconf -fvi
mkdir -p build/autotools && cd build/autotools
../../configure
make
make check
```

`make distcheck` makes and tests the source archive. Someone who builds from that
archive needs only a C compiler and Make, not Autotools or CMake.

The two paths never call each other. The
[toolchain profile](docs/engineering/AES-BLD-001-toolchain-profile.md) lists the
tools, and says how CI compares the results.

## Before the first release

- Choose a license and add it as `LICENSE`. This project has none yet.
- Replace the function in `src/library.c`, its header, its tests and `consumer/consumer.c`. They are examples.
- When you add a source or test file, list it in `CMakeLists.txt`, `Makefile.am`
  and `.aems/aes-bld-001.json`. CI fails if they disagree.
- Set `repository.role` in `aes-manifest.yaml`.

Created from the `{{TEMPLATE_ID}}` template, version {{TEMPLATE_VERSION}}, in
[repo_templates](https://github.com/dlworrell/repo_templates).
