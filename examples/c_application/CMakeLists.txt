cmake_minimum_required(VERSION 3.21)
project(example_app VERSION 0.1.0 LANGUAGES C)

include(CTest)
include(GNUInstallDirs)

set(CMAKE_C_EXTENSIONS OFF)

option(EXAMPLE_APP_WARNINGS_AS_ERRORS "Treat project warnings as errors" ON)
option(EXAMPLE_APP_ENABLE_SANITIZERS "Enable AddressSanitizer and UBSan" OFF)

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
      $<$<BOOL:${EXAMPLE_APP_WARNINGS_AS_ERRORS}>:-Werror>
  )
  if(EXAMPLE_APP_ENABLE_SANITIZERS)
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
add_library(example_app_core STATIC src/app.c)
target_include_directories(
  example_app_core
  PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include"
)
target_compile_definitions(
  example_app_core
  PRIVATE PACKAGE_VERSION="${PROJECT_VERSION}"
)
project_options(example_app_core)

add_executable(example_app src/main.c)
target_link_libraries(example_app PRIVATE example_app_core)
project_options(example_app)

if(BUILD_TESTING)
  add_executable(example_app_test tests/test_app.c)
  target_link_libraries(example_app_test PRIVATE example_app_core)
  project_options(example_app_test)
  add_test(NAME example_app_test COMMAND example_app_test)
endif()

install(TARGETS example_app RUNTIME DESTINATION "${CMAKE_INSTALL_BINDIR}")
