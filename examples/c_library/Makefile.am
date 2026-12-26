ACLOCAL_AMFLAGS = -I m4

AM_CPPFLAGS = -I$(top_srcdir)/include
# c2x is the spelling of C23 that GCC 13 and Clang 18 both accept.
AM_CFLAGS = -std=c2x -Wall -Wextra -Wpedantic -Wconversion \
	-Wsign-conversion -Wshadow
if WARNINGS_AS_ERRORS
AM_CFLAGS += -Werror
endif

lib_LTLIBRARIES = libexample_library.la
libexample_library_la_SOURCES = src/library.c
libexample_library_la_LDFLAGS = -no-undefined

example_libraryincludedir = $(includedir)/example_library
example_libraryinclude_HEADERS = include/example_library/example_library.h

check_PROGRAMS = tests/example_library_test
tests_example_library_test_SOURCES = tests/test_library.c
tests_example_library_test_LDADD = libexample_library.la
TESTS = $(check_PROGRAMS)

pkgconfigdir = $(libdir)/pkgconfig
pkgconfig_DATA = example_library.pc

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
	example_library.pc.in
