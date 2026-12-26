cmake_minimum_required(VERSION 3.21)
project(example_library VERSION 0.1.0 LANGUAGES C)

include(CTest)
include(GNUInstallDirs)

set(CMAKE_C_EXTENSIONS OFF)

option(EXAMPLE_LIBRARY_WARNINGS_AS_ERRORS "Treat project warnings as errors" ON)
option(EXAMPLE_LIBRARY_ENABLE_SANITIZERS "Enable AddressSanitizer and UBSan" OFF)

# Every project-owned target gets the same language, warning and sanitizer rules.
function(project_options target)
  target_compile_features(${target} PUBLIC c_std_23)
  target_compile_options(
    ${target}
    PRIVATE
      -Wall
      -Wextra
      -Wpedantic
      -Wconversion
      -Wsign-conversion
      -Wshadow
      $<$<BOOL:${EXAMPLE_LIBRARY_WARNINGS_AS_ERRORS}>:-Werror>
  )
  if(EXAMPLE_LIBRARY_ENABLE_SANITIZERS)
    target_compile_options(
      ${target}
      PRIVATE
        -fsanitize=address,undefined
        -fno-omit-frame-pointer
    )
    target_link_options(${target} PRIVATE -fsanitize=address,undefined)
  endif()
endfunction()

add_library(example_library STATIC src/library.c)
add_library(example_library::example_library ALIAS example_library)
target_include_directories(
  example_library
  PUBLIC
    "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
    "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>"
)
project_options(example_library)

if(BUILD_TESTING)
  add_executable(example_library_test tests/test_library.c)
  target_link_libraries(example_library_test PRIVATE example_library)
  project_options(example_library_test)
  add_test(NAME example_library_test COMMAND example_library_test)
endif()

# The same names configure uses, so both frontends fill in one .pc.in file.
set(prefix "${CMAKE_INSTALL_PREFIX}")
set(exec_prefix "\${prefix}")
set(libdir "\${exec_prefix}/${CMAKE_INSTALL_LIBDIR}")
set(includedir "\${prefix}/${CMAKE_INSTALL_INCLUDEDIR}")
set(PACKAGE_VERSION "${PROJECT_VERSION}")
configure_file(example_library.pc.in "${CMAKE_CURRENT_BINARY_DIR}/example_library.pc" @ONLY)

install(TARGETS example_library ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}")
install(
  FILES include/example_library/example_library.h
  DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}/example_library"
)
install(
  FILES "${CMAKE_CURRENT_BINARY_DIR}/example_library.pc"
  DESTINATION "${CMAKE_INSTALL_LIBDIR}/pkgconfig"
)
