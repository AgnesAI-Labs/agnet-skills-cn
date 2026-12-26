# C++ build, test, and run failures

Grounded on 2026-12-12.

Read this file when a build, test, or run fails and the cause is not yet known. Each row gives the symptom, the cause, the fix, and how to confirm.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| A `FUZZ_TEST` passes alone and fails under `ctest` | `ctest` runs the property in unit mode; unit and fuzzing modes are described in `references/testing.md` | rerun the property under `--fuzz=` to explore more inputs, then fix the property or narrow the domain | the property holds across repeated `--fuzz=` runs |
| `std::string` passed as the format string fails to compile | `std::format` requires a compile time string; a runtime string needs `std::vformat` | keep literals in `std::format`, route runtime strings through `std::vformat` | the call compiles and formats correctly |
| Out of range access aborts in an unoptimized build but passes at `-O2` | `_GLIBCXX_ASSERTIONS` is defined by default with no optimization and adds bounds checking to strings and containers | fix the index or iterator, do not just switch to `-O2` to hide it | the test passes at both `-O0` and `-O2` |
| Fuzz run under the libFuzzer engine misses features or reports odd behavior | `-DFUZZTEST_COMPATIBILITY_MODE=libfuzzer` is experimental and does not guarantee full features | drop the compat option and use the built in fuzzing mode described in `references/testing.md` | the `--fuzz=` run shows FuzzTest corpus and edge output |
| Link reports an undefined reference to a vtable or to the first non inline virtual function | the key function is declared but never defined, often in a missing translation unit | define the function or add the missing source file to the target | the link succeeds |
| Same symbol defined in two translation units | a non inline function or variable lives in a header included twice | move the definition to one `.cpp` file, or mark it `inline` | the link succeeds with no duplicate symbol |
| Fuzzing build instruments the FuzzTest framework itself and behaves recursively | coverage and sanitizer flags were set before the framework was added | order the setup as in `references/testing.md`: add the framework before applying the fuzzing flags | the framework builds clean and only project code shows coverage |

## Sources

- FuzzTest needs Clang and Linux, GCC is not supported, compatibility mode is experimental, `-DFUZZTEST_COMPATIBILITY_MODE=libfuzzer`: <https://github.com/google/fuzztest/blob/main/doc/quickstart-cmake.md>
- `std::format` compile time check, `std::vformat` for runtime strings: <https://en.cppreference.com/w/cpp/utility/format/format>
- `_GLIBCXX_ASSERTIONS` defined by default with no optimization, adds bounds checking: <https://gcc.gnu.org/onlinedocs/libstdc++/manual/using_macros.html>
- vtable and inline definitions in standard C++: <https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines>
- FuzzTest flag order, `add_subdirectory` before `fuzztest_setup_fuzzing_flags`: <https://github.com/google/fuzztest/blob/main/doc/quickstart-cmake.md>
