# Odin test commands and smells

Grounded on 2026-12-12.

Read this when the task writes or repairs tests. It covers the `core:testing` commands, the runner defines, and the smells specific to this stack.

## Run forms

| Command | Use |
|---|---|
| `odin test . -all-packages -define:ODIN_TEST_FANCY=false` | Batch and CI form: all packages, no animated progress report <https://odin-lang.org/docs/testing/> |
| `-define:ODIN_TEST_THREADS=n` | Set the runner thread count; the default uses the available CPUs <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin> |
| `-define:ODIN_TEST_NAMES=pkg.test,test_only` | Select tests by name with optional package prefix, comma separated <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin> |
| `-define:ODIN_TEST_JSON_REPORT=path` | Write a machine-readable report of the run to the given path <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin> |
| `-define:ODIN_TEST_TRACK_MEMORY=false` | Disable per-test memory tracking when chasing a non-memory fault <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin> |

## Test API

| Form | Use |
|---|---|
| `@(test) name :: proc(t: ^testing.T)` | The only test shape the runner collects; the procedure must take exactly one `^testing.T` <https://odin-lang.org/docs/testing/> |
| `testing.expect` and `testing.expectf` | Record a boolean condition; they return `false` on failure so the test can bail out early <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin> |
| `testing.expect_value(t, value, expected)` | Compare with `==` plus nil handling; on mismatch it logs `expected <expr> to be <e>, got <v>` <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin> |
| `testing.fail` versus `testing.fail_now` | `fail` records one error and continues; `fail_now` traps immediately without running deferred statements <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin> |
| `testing.cleanup(t, procedure, user_data)` | Last-resort release for unstable tests; unlike `defer`, it runs in the main thread after a panic or timeout, so it must never fail itself <https://odin-lang.org/docs/testing/> |
| `testing.expect_assert_from` and `testing.expect_assert_message` | Declare up to 5 expected assertion sites or messages; the test fails if it returns without hitting one <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin> |
| `t.seed` | The per-run random seed, identical for every test in the run; seed a local generator from it instead of the shared global one <https://odin-lang.org/docs/testing/> |

## Test smells

| Smell | Fix |
|---|---|
| A test logs at `error` or `fatal` level and fails with all expectations met | The runner fails any test that raises `error` or `fatal` logs; demote diagnostic output to `warning` or below <https://odin-lang.org/docs/testing/> |
| Tests share one global random generator across threads | Seed a per-test generator from `t.seed` so reruns with the same seed reproduce exactly <https://odin-lang.org/docs/testing/> |
| Asserting from a helper without a declared expectation | Register the site with `expect_assert_from` before triggering it, and guard such tests with `when !testing.INLINE` since inline runs cannot isolate traps <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin> |

## Sources

- https://odin-lang.org/docs/testing/ - supports the `@(test)` shape, `cleanup` versus `defer`, the log-level failure rule, and `t.seed`.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin - supports `expect`, `expect_value`, `fail_now`, and `expect_assert` limits.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/runner.odin - supports the `ODIN_TEST_*` defines.
