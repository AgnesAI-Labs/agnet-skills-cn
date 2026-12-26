# C testing

Grounded on 2026-12-12.

Read this file when the task writes or repairs tests. Unity is the picked framework; AFL++ covers fuzzing.

| Practice | Detail |
|---|---|
| Name each test `test_<unit>_<state>_<expectation>` | the Unity example names tests `test_FindFunction_WhichIsBroken_ShouldReturnZeroIfItemIsNotInList_WhichWorksEvenInOurBrokenCode`, long names are normal |
| Pass expected first to `TEST_ASSERT_EQUAL` | `TEST_ASSERT_EQUAL(1, FindFunction_WhichIsBroken(34))` reads as expected 1, actual call result |
| Reset shared state in `setUp`, which runs before each test | the Unity example resets its `Counter` global in `setUp`; `tearDown` runs after each test |
| Give each behavior its own test function | one `test_` function per behavior keeps failures isolated |
| Explain non obvious asserts with `TEST_ASSERT_MESSAGE` | `TEST_ASSERT_MESSAGE(a == 2, "message")` prints the message with the file and line on failure |
| Turn on the AFL++ value profile for new fuzz targets | set `AFL_LLVM_VALUE_PROFILE=1` at build time and pass `-r <seconds>` to `afl-fuzz` to activate it |
| Measure line coverage of the unit tests | the GCC gcov manual documents the coverage tool; add a coverage preset next to the asan preset |

```c
#include <stddef.h>
#include "unity.h"

void ring_reset(size_t cap);
int ring_push(int value);
int ring_pop(int *out);

void setUp(void) { ring_reset(4); }
void tearDown(void) {}

void test_ring_push_then_pop_returns_oldest_item(void) {
    int out = 0;
    TEST_ASSERT_EQUAL(0, ring_push(10));
    TEST_ASSERT_EQUAL(0, ring_push(20));
    TEST_ASSERT_EQUAL(0, ring_pop(&out));
    TEST_ASSERT_EQUAL(10, out);
}
```

## Sources

- Unity example tests, `setUp` and `tearDown`: <https://github.com/ThrowTheSwitch/Unity/blob/master/examples/example_1/test/TestProductionCode.c>
- Unity assertion macros, including `TEST_ASSERT_MESSAGE`: <https://raw.githubusercontent.com/ThrowTheSwitch/Unity/master/src/unity.h>
- AFL++ value profile flags, `AFL_LLVM_VALUE_PROFILE` and `-r`: <https://github.com/AFLplusplus/AFLplusplus/blob/stable/docs/Changelog.md>
- gcov coverage tool: <https://gcc.gnu.org/onlinedocs/gcc/Gcov.html>
- Unity is the picked framework, one C file and two headers: versions-and-sources.md in this skill
