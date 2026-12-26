# C versions and sources

Grounded on 2026-12-22.

Loaded only when refreshing the skill or checking where a fact came from.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| C standard | ISO/IEC 9899:2024 (C23) | 2024 | current revision | `https://www.open-std.org/jtc1/sc22/wg14/` |
| Linux kernel | 7.4 (mainline release; 7.3.10 is the current stable point release) | 2026-12-20 | not end of life on 2026-12-22 | `https://www.kernel.org/` |
| Linux LTS line | 6.18.70 | 2026-12-20 | 2028-12-31 | `https://endoflife.date/linux` |
| GCC | 16.2; 15.3 and 14.4 also supported | 2026-08-07 | GCC 16.2 maintained (unconfirmed on 2026-12-12) | `https://gcc.gnu.org/releases.html` |
| Clang and LLVM | 23.1.8 | 2026-12-15 | current stable, no LTS line (unconfirmed on 2026-12-12) | `https://github.com/llvm/llvm-project/releases` |
| glibc | 2.44 | 2026-07-25 | next release around 2027-02-01 | `https://sourceware.org/glibc/` |
| CMake and CTest | 4.5.2 | 2026-12-18 | current stable | `https://cmake.org/download/`; `https://github.com/Kitware/CMake/releases/tag/v4.5.2` |
| Conan | 2.36.0 | 2026-12-21 | current stable | `https://github.com/conan-io/conan/releases/tag/2.36.0` |
| Unity | 2.7.0 | 2026-07-16 | current stable | `https://github.com/ThrowTheSwitch/Unity/releases/tag/v2.7.0` (tag datetime 2026-07-16T15:01:40Z) |
| AFL++ | 5.03c, latest tagged release on 2026-12-12 | 2026-09-02 | current release | `https://github.com/AFLplusplus/AFLplusplus/releases.atom` |

## Pick checks on 2026-12-12

- AFL++ 5.03c is the latest tagged release. Its release notes say the value profile is "much more efficient and intelligent than the libfuzzer implementation".
- The GitHub-hosted picks (Unity, AFL++, CMake, Conan) are not archived: their repository pages carried no archived banner on 2026-12-12 (`https://github.com/ThrowTheSwitch/Unity`, `https://github.com/AFLplusplus/AFLplusplus`, `https://github.com/Kitware/CMake`, `https://github.com/conan-io/conan`).

## Sources

- `https://www.open-std.org/jtc1/sc22/wg14/`
- `https://gcc.gnu.org/releases.html`, `https://gcc.gnu.org/gcc-15/changes.html`, `https://gcc.gnu.org/gcc-14/changes.html`
- `https://gcc.gnu.org/onlinedocs/gcc/Static-Analyzer-Options.html`
- `https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html`
- `https://github.com/llvm/llvm-project/releases`
- `https://clang.llvm.org/c_status.html`
- `https://clang.llvm.org/docs/ClangFormat.html`
- `https://clang.llvm.org/extra/clang-tidy/`, `https://clang.llvm.org/extra/clang-tidy/checks/list.html`
- `https://clang.llvm.org/docs/AddressSanitizer.html`, `https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html`, `https://llvm.org/docs/LibFuzzer.html`
- `https://sourceware.org/glibc/`, `https://sourceware.org/git/?p=glibc.git;a=blob_plain;f=NEWS;hb=HEAD`
- `https://www.kernel.org/doc/html/latest/dev-tools/sparse.html`
- `https://www.kernel.org/doc/html/latest/dev-tools/checkpatch.html`
- `https://www.kernel.org/doc/html/latest/dev-tools/kunit/run_wrapper.html`
- `https://www.kernel.org/doc/html/latest/dev-tools/kasan.html`
- `https://www.kernel.org/doc/html/latest/process/changes.html`
- `https://www.kernel.org/doc/html/latest/process/programming-language.html`
- `https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/plain/.clang-format`
- `https://cmake.org/download/`, `https://cmake.org/cmake/help/latest/release/4.0.html`
- `https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html`
- `https://cmake.org/cmake/help/latest/manual/ctest.1.html`
- `https://cmake.org/cmake/help/latest/variable/CMAKE_EXPORT_COMPILE_COMMANDS.html`
- `https://docs.conan.io/2/tutorial/versioning/lockfiles.html`
- `https://github.com/ThrowTheSwitch/Unity/releases/tag/v2.7.0`
- `https://github.com/AFLplusplus/AFLplusplus/releases.atom`
- `https://github.com/libcheck/check/releases`
- `https://endoflife.date/linux`
