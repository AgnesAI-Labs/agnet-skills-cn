# C build, test, and run failures

Grounded on 2026-12-12.

Read this file when a build, test, or run fails and the cause is not yet known. Each row gives the symptom, the cause, the fix, and how to confirm.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| Build stops at a call to a function with no visible prototype | missing header or missing forward declaration | include the right header or declare the prototype before use | the failing translation unit compiles clean |
| UBSan prints `runtime error: signed integer overflow: 2147483647 + 1 cannot be represented in type 'int'` | signed arithmetic left the range of its type | rewrite the operation with a checked form from `stdckdint.h` or with explicit range checks; `references/practices.md` lists the helpers | rerun the UBSan preset, no report appears |
| ASan prints `heap-use-after-free` with an address and two stack traces, `freed by thread` and `previously allocated by thread` | a pointer outlived the object it points to | shorten the lifetime of the pointer or lengthen the lifetime of the object | rerun the asan preset from SKILL.md, no report appears |
| Program dies with `SIGABRT` inside a string or memory call on a fortified build | `_FORTIFY_SOURCE` replaced the call with a checked variant that caught an overrun at runtime | fix the buffer size or the length argument, do not just drop the hardening flag | rerun, the abort is gone and the output is correct |
| Test binary runs but later asserts in one test never execute | Unity aborts the current test function on the first failed assert and moves to the next test | put each behavior in its own `test_` function so one failure cannot hide the rest | rerun, every `test_` function reports its own pass or fail line |
| `ctest` reports no tests after a successful build | `enable_testing()` or the `add_test` call is missing, so no test file was registered | add both, then reconfigure | `ctest -N` lists the tests |
| Link fails on `pthread_create` and friends on an old toolchain | the link line lacks the thread library | link with `-pthread` | the link succeeds; on glibc 2.34 and later the pthread code lives in libc itself |
| `sparse` warns where a bitwise type mixes with a plain integer | missing annotation at the boundary between the two types | add the `__force` cast the sparse page prescribes, or fix the type | `make C=1` is quiet on the file |

```sh
ctest -N
```

## Sources

- UBSan report wording for signed overflow: <https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html>
- ASan `heap-use-after-free` and the `freed by thread` and `previously allocated by thread` stacks: <https://clang.llvm.org/docs/AddressSanitizer.html>
- `_FORTIFY_SOURCE` levels, checked variants, `SIGABRT` on failure: <https://sourceware.org/glibc/manual/2.43/html_node/Source-Fortification.html>
- Unity `TEST_ABORT` longjmps out of the current test: <https://raw.githubusercontent.com/ThrowTheSwitch/Unity/master/src/unity_internals.h>
- ctest `-N`, `--show-only`: <https://cmake.org/cmake/help/latest/manual/ctest.1.html>
- libpthread merged into libc in glibc 2.34: <https://sourceware.org/glibc/wiki/Release/2.34>
- sparse `__force` and bitwise types: <https://www.kernel.org/doc/html/latest/dev-tools/sparse.html>
- prototypes and declarations in standard C: <https://www.open-std.org/jtc1/sc22/wg14/>
