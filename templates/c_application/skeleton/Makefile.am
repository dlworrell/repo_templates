ACLOCAL_AMFLAGS = -I m4

AM_CPPFLAGS = -I$(top_srcdir)/include
# c2x is the spelling of C23 that GCC 13 and Clang 18 both accept.
AM_CFLAGS = -std=c2x -Wall -Wextra -Wpedantic -Wconversion \
	-Wsign-conversion -Wshadow
if WARNINGS_AS_ERRORS
AM_CFLAGS += -Werror
endif

bin_PROGRAMS = {{PROJECT_SLUG}}
{{PROJECT_SLUG}}_SOURCES = src/main.c src/app.c

check_PROGRAMS = tests/{{PROJECT_SLUG}}_test
tests_{{PROJECT_SLUG}}_test_SOURCES = tests/test_app.c src/app.c
TESTS = $(check_PROGRAMS)

EXTRA_DIST = \
	.aems/aes-bld-001.json \
	.aems/aes-bld-001-waivers.json \
	.clang-tidy \
	.github/workflows/aes-bld-001.yml \
	.github/workflows/aes-sec-001-governance.yml \
	CHANGELOG.md \
	CMakeLists.txt \
	CMakePresets.json \
	README.md \
	aes-manifest.yaml \
	build-aux/.gitkeep \
	docs/engineering/AES-BLD-001-toolchain-profile.md \
	docs/engineering/AES-SEC-001-waivers.md \
	docs/engineering/SECURE-C-CXX.md \
	include/{{PROJECT_SLUG}}/app.h \
	m4/.gitkeep
