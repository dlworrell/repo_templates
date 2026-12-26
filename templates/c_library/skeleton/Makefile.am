ACLOCAL_AMFLAGS = -I m4

AM_CPPFLAGS = -I$(top_srcdir)/include
# c2x is the spelling of C23 that GCC 13 and Clang 18 both accept.
AM_CFLAGS = -std=c2x -Wall -Wextra -Wpedantic -Wconversion \
	-Wsign-conversion -Wshadow
if WARNINGS_AS_ERRORS
AM_CFLAGS += -Werror
endif

lib_LTLIBRARIES = lib{{PROJECT_SLUG}}.la
lib{{PROJECT_SLUG}}_la_SOURCES = src/library.c
lib{{PROJECT_SLUG}}_la_LDFLAGS = -no-undefined

{{PROJECT_SLUG}}includedir = $(includedir)/{{PROJECT_SLUG}}
{{PROJECT_SLUG}}include_HEADERS = include/{{PROJECT_SLUG}}/{{PROJECT_SLUG}}.h

check_PROGRAMS = tests/{{PROJECT_SLUG}}_test
tests_{{PROJECT_SLUG}}_test_SOURCES = tests/test_library.c
tests_{{PROJECT_SLUG}}_test_LDADD = lib{{PROJECT_SLUG}}.la
TESTS = $(check_PROGRAMS)

pkgconfigdir = $(libdir)/pkgconfig
pkgconfig_DATA = {{PROJECT_SLUG}}.pc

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
	consumer/consumer.c \
	docs/engineering/AES-BLD-001-toolchain-profile.md \
	docs/engineering/AES-SEC-001-waivers.md \
	docs/engineering/SECURE-C-CXX.md \
	m4/.gitkeep \
	{{PROJECT_SLUG}}.pc.in
