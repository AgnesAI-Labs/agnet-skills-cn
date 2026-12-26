# C++ versions and sources

Grounded on 2026-12-12.

Loaded only when refreshing the skill or checking where a fact came from.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| C++ standard | C++23 (2024 revision) | 2024 | until C++26 publishes | `https://en.cppreference.com/w/cpp/23`; `https://gcc.gnu.org/onlinedocs/gcc/Standards.html` |
| C++26 | working draft; second approval ballot planned | not published | not published | `https://herbsutter.com/2026/11/21/c26-is-done-again-trip-report-november-2026-iso-c-standards-meeting-buzios-brazil`; `https://isocpp.org/std/status` |
| GCC | 16.2 | 2026-08-07 | rolling, no fixed date | `https://gcc.gnu.org/releases.html` |
| Clang | 23.1.7 | 2026-12-02 | rolling, no fixed date | `https://github.com/llvm/llvm-project/releases` |
| MSVC | 14.52 (`19.52`, VS 2026 18.12) | 2026-11-10 | standard support; EOL date not set on the compiler-versions page | `https://learn.microsoft.com/en-us/cpp/overview/compiler-versions?view=msvc-180`; `https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes` |
| CMake | 4.5.1 | 2026-11-19 | rolling, no fixed date | `https://cmake.org/download/`; `https://github.com/Kitware/CMake/releases/tag/v4.5.1` |
| `vcpkg` | 2026-10-16 registry snapshot | 2026-10-16 | rolling | `https://github.com/microsoft/vcpkg/releases.atom` |
| GoogleTest | 1.18.0 | 2026-08-10 | rolling | `https://github.com/google/googletest/releases.atom` |
| FuzzTest | releases 2026-06-29 and 2026-02-19 | 2026-06-29 | rolling | `https://github.com/google/fuzztest/releases.atom` |
| `{fmt}` | 12.2.1 | 2026-11-07 | rolling | `https://github.com/fmtlib/fmt/releases.atom` |
| `spdlog` | 1.17.0 | 2026-01-04 | rolling | `https://github.com/gabime/spdlog/releases.atom` |
| Abseil | LTS August 2026 | 2026-08-18 | snapshots supported at least two years | `https://github.com/abseil/abseil-cpp/releases.atom`; `https://abseil.io/about/releases` |
| Boost | 1.93.0 | 2026-12-11 | three releases a year (unconfirmed on 2026-12-12) | `https://www.boost.org/releases/1.93.0/`; `https://github.com/boostorg/boost/releases.atom` |
| `google/benchmark` | 1.10.0 | 2026-10-14 | rolling | `https://github.com/google/benchmark/releases.atom` |
| Conan (rival, not picked) | 2.35.0 | 2026-11-30 | rolling | `https://github.com/conan-io/conan/releases.atom` |
| Catch2 (rival, not picked) | release feed | not dated | rolling | `https://github.com/catchorg/Catch2/releases.atom` |

Toolsets: MSVC 14.50 is long-term with support to Nov 2028 (its release month, 2025-11, is unconfirmed on 2026-12-12). MSVC 14.51 is standard with support to Feb 2027 (its release month, 2026-05, is unconfirmed on 2026-12-12). MSVC 14.52 (VS 2026 18.12, released 2026-11-10) is the current toolset with standard support; its EOL date is not set on the compiler-versions page.

## Pick checks on 2026-12-12

- Conan 2 is the vendored-copy alternative this skill does not pick.
- The MSVC 14.52 EOL date is not set on the compiler-versions page.

## Sources

- `https://en.cppreference.com/w/cpp/compiler_support`, `https://en.cppreference.com/w/cpp/compiler_support/20`, `https://en.cppreference.com/w/cpp/compiler_support/23`, `https://en.cppreference.com/w/cpp/compiler_support/26`
- `https://en.cppreference.com/w/cpp/feature_test`
- `https://clang.llvm.org/cxx_status.html`, `https://libcxx.llvm.org/Status/Cxx23.html`
- `https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html`
- `https://gcc.gnu.org/gcc-14/changes.html`, `https://gcc.gnu.org/gcc-15/changes.html`, `https://gcc.gnu.org/gcc-16/changes.html`
- `https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html`
- `https://gcc.gnu.org/onlinedocs/libstdc++/manual/using_macros.html`
- `https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines`
- `https://isocpp.org/std/status`
- `https://learn.microsoft.com/en-us/cpp/overview/compiler-versions?view=msvc-180`
- `https://learn.microsoft.com/en-us/cpp/overview/what-s-new-for-visual-cpp-in-visual-studio?view=msvc-180`
- `https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version?view=msvc-180`
- `https://learn.microsoft.com/en-us/cpp/build/reference/compiler-option-warning-level?view=msvc-180`
- `https://learn.microsoft.com/en-us/cpp/build/reference/permissive-standards-conformance?view=msvc-180`
- `https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes`
- `https://learn.microsoft.com/en-us/vcpkg/reference/vcpkg-json`, `https://learn.microsoft.com/en-us/vcpkg/concepts/manifest-mode`
- `https://cmake.org/download/`, `https://cmake.org/cmake/help/latest/release/4.5.html`
- `https://cmake.org/cmake/help/latest/manual/cmake-cxxmodules.7.html`
- `https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html`
- `https://cmake.org/cmake/help/latest/manual/cmake.1.html`, `https://cmake.org/cmake/help/latest/manual/ctest.1.html`
- `https://cmake.org/cmake/help/latest/variable/CMAKE_EXPORT_COMPILE_COMMANDS.html`
- `https://clang.llvm.org/docs/ClangFormat.html`, `https://clang.llvm.org/extra/clang-tidy/`, `https://clang.llvm.org/extra/clang-tidy/checks/list.html`
- `https://clang.llvm.org/docs/AddressSanitizer.html`, `https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html`
- `https://github.com/google/googletest`
- `https://github.com/google/fuzztest/blob/main/doc/quickstart-cmake.md`
- `https://github.com/google/fuzztest/releases.atom`, `https://github.com/google/benchmark/releases.atom`
- `https://github.com/boostorg/boost/releases.atom`, `https://www.boost.org/releases/1.93.0/`
- `https://github.com/emil-e/rapidcheck/releases.atom`
- `https://endoflife.date/api/v1/products/` (MSVC and Visual Studio lifecycle)
