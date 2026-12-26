# C++ testing

Grounded on 2026-12-12.

Read this file when the task writes or repairs tests. FuzzTest is the picked property testing framework; plain unit tests use GoogleTest, which FuzzTest already pulls in.

| Practice | Detail |
|---|---|
| Write the property as a function, register it with `FUZZ_TEST` | `void ParseU32ReadsBackDecimal(std::uint32_t n)` plus `FUZZ_TEST(ParseU32Test, ParseU32ReadsBackDecimal)` turns the property into a fuzz test. The property calls the code under test and compares the result with a value the test already holds; a property that calls no application code, such as `a + b == b + a`, can never fail. Keep the property's own arithmetic defined: the default integer domain includes `INT_MAX`, and signed overflow inside the property is undefined behavior |
| Link the test binary with `link_fuzztest` and register with `gtest_discover_tests` | the FuzzTest quickstart calls both on the test target; the cases are then registered with CTest |
| Run unit mode first, fuzzing mode second | unit mode builds without coverage and runs each `FUZZ_TEST` briefly on random inputs; fuzzing mode needs `-DFUZZTEST_FUZZING_MODE=on` plus `fuzztest_setup_fuzzing_flags()` after `add_subdirectory` on FuzzTest |
| Fuzz one property with `--fuzz=` | `./first_fuzz_test --fuzz=ParseU32Test.ParseU32ReadsBackDecimal` runs that property until it finds a crash or stops |
| Keep the property function pure and fast | the fuzzer reports runs per second, and I/O or sleeps in the property stall exploration |
| Give each `TEST` its own state | shared statics and wall clock sleeps make tests order dependent and flaky; reset state in the test body |

```cpp
std::optional<std::uint32_t> ParseU32(std::string_view text);

void ParseU32ReadsBackDecimal(std::uint32_t n) {
    EXPECT_EQ(ParseU32(std::to_string(n)), n);
}
FUZZ_TEST(ParseU32Test, ParseU32ReadsBackDecimal);
```

## Sources

- `FUZZ_TEST`, `link_fuzztest`, `gtest_discover_tests`, unit versus fuzzing mode, `--fuzz=`, Clang and Linux requirement: <https://github.com/google/fuzztest/blob/main/doc/quickstart-cmake.md>
- FuzzTest is the picked framework: versions-and-sources.md in this skill
