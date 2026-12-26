# Odin build and test failures

Grounded on 2026-12-12.

Read this when a build, test, or run fails and the cause is not yet known. Each row gives the symptom, the cause, the fix, and how to confirm.

## Failure rows

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| A test line reads `+++ leak 1.00KiB @ 0x... [tests.odin:8:my_test()]` with `(0/1)` free and alloc counts | The test allocated memory it never freed; the runner tracks memory per test by default <https://odin-lang.org/docs/testing/> | `free` or `delete` the allocation, or scope it with `defer free(x)` so it releases at block end | Rerun `odin test`; the package line for that test no longer appears |
| A test line reads `+++ bad free @ 0x... [tests.odin:10:my_test()]` | `free` or `delete` ran on an invalid pointer, usually a double free or a pointer that was never allocated <https://odin-lang.org/docs/testing/> | Audit ownership of that pointer and remove the second free; keep one owner per allocation | Rerun `odin test`; the `bad free` line is gone |
| The run aborts with `Test timed out after ... total runtime` | The test exceeded the budget set by `testing.set_fail_timeout`, or it deadlocked; each call restarts the timeout from the call time <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin> <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin> | Raise the budget at the right point, or fix the hang; pass `time.MAX_DURATION` to disable the timeout for that test | The test completes inside the new budget on repeat runs |
| The run stops with `trapped, which ends the test run` and later tests never execute | An assertion, panic, or signal fired while tests ran inline, which ends the whole run instead of isolating the fault <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin> | Reproduce without the inline define to get per-test isolation and a named failing test | The summary lists the single failing test instead of aborting the run |
| The build fails with Unknown `ODIN_TEST_LOG_LEVEL`: "x", naming the possible levels | The `ODIN_TEST_LOG_LEVEL` define names a level outside the supported set <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin> | Use one of `debug`, `info`, `warning`, `error`, or `fatal`, for example `-define:ODIN_TEST_LOG_LEVEL=warning` | The runner starts and logs at the requested level |

## Sources

- https://odin-lang.org/docs/testing/ - supports the memory tracker `leak` and `bad free` line formats.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin - supports `set_fail_timeout` budget setting, per-call restart, and the `time.MAX_DURATION` disable.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin - supports the timeout message text, the inline trap message, and the log level panic.
