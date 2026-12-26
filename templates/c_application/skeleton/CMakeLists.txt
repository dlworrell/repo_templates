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

# The program and its tests share this library. It is not installed.
add_library({{PROJECT_SLUG}}_core STATIC src/app.c)
target_include_directories(
  {{PROJECT_SLUG}}_core
  PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include"
)
target_compile_definitions(
  {{PROJECT_SLUG}}_core
  PRIVATE PACKAGE_VERSION="${PROJECT_VERSION}"
)
project_options({{PROJECT_SLUG}}_core)

add_executable({{PROJECT_SLUG}} src/main.c)
target_link_libraries({{PROJECT_SLUG}} PRIVATE {{PROJECT_SLUG}}_core)
project_options({{PROJECT_SLUG}})

if(BUILD_TESTING)
  add_executable({{PROJECT_SLUG}}_test tests/test_app.c)
  target_link_libraries({{PROJECT_SLUG}}_test PRIVATE {{PROJECT_SLUG}}_core)
  project_options({{PROJECT_SLUG}}_test)
  add_test(NAME {{PROJECT_SLUG}}_test COMMAND {{PROJECT_SLUG}}_test)
endif()

install(TARGETS {{PROJECT_SLUG}} RUNTIME DESTINATION "${CMAKE_INSTALL_BINDIR}")
