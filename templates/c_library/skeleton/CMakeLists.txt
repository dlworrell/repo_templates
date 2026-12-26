cmake_minimum_required(VERSION 3.21)
project({{PROJECT_SLUG}} VERSION {{VERSION}} LANGUAGES C)

include(CTest)
include(GNUInstallDirs)

set(CMAKE_C_EXTENSIONS OFF)

option({{PROJECT_SLUG_UPPER}}_WARNINGS_AS_ERRORS "Treat project warnings as errors" ON)
option({{PROJECT_SLUG_UPPER}}_ENABLE_SANITIZERS "Enable AddressSanitizer and UBSan" OFF)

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
      $<$<BOOL:${{{PROJECT_SLUG_UPPER}}_WARNINGS_AS_ERRORS}>:-Werror>
  )
  if({{PROJECT_SLUG_UPPER}}_ENABLE_SANITIZERS)
    target_compile_options(
      ${target}
      PRIVATE
        -fsanitize=address,undefined
        -fno-omit-frame-pointer
    )
    target_link_options(${target} PRIVATE -fsanitize=address,undefined)
  endif()
endfunction()

add_library({{PROJECT_SLUG}} STATIC src/library.c)
add_library({{PROJECT_SLUG}}::{{PROJECT_SLUG}} ALIAS {{PROJECT_SLUG}})
target_include_directories(
  {{PROJECT_SLUG}}
  PUBLIC
    "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>"
    "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>"
)
project_options({{PROJECT_SLUG}})

if(BUILD_TESTING)
  add_executable({{PROJECT_SLUG}}_test tests/test_library.c)
  target_link_libraries({{PROJECT_SLUG}}_test PRIVATE {{PROJECT_SLUG}})
  project_options({{PROJECT_SLUG}}_test)
  add_test(NAME {{PROJECT_SLUG}}_test COMMAND {{PROJECT_SLUG}}_test)
endif()

# The same names configure uses, so both frontends fill in one .pc.in file.
set(prefix "${CMAKE_INSTALL_PREFIX}")
set(exec_prefix "\${prefix}")
set(libdir "\${exec_prefix}/${CMAKE_INSTALL_LIBDIR}")
set(includedir "\${prefix}/${CMAKE_INSTALL_INCLUDEDIR}")
set(PACKAGE_VERSION "${PROJECT_VERSION}")
configure_file({{PROJECT_SLUG}}.pc.in "${CMAKE_CURRENT_BINARY_DIR}/{{PROJECT_SLUG}}.pc" @ONLY)

install(TARGETS {{PROJECT_SLUG}} ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}")
install(
  FILES include/{{PROJECT_SLUG}}/{{PROJECT_SLUG}}.h
  DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}/{{PROJECT_SLUG}}"
)
install(
  FILES "${CMAKE_CURRENT_BINARY_DIR}/{{PROJECT_SLUG}}.pc"
  DESTINATION "${CMAKE_INSTALL_LIBDIR}/pkgconfig"
)
