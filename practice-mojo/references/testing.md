# Mojo testing

Grounded on 2026-12-12.

Use this file when the task writes or repairs tests. Runner mechanics (`mojo run`, filter flags, `TestSuite` discovery) stay in `SKILL.md`.

Test tools, each with its exact command:

- Unit tests run with `mojo run test_<module>.mojo` from a file whose `main()` calls `TestSuite.discover_tests[__functions_in_module()]().run()` <https://mojolang.org/docs/tools/testing.md>.
- Assertions come from `std.testing`: `assert_true`, `assert_false`, `assert_equal`, and `assert_not_equal`, each accepting an optional `msg` shown on failure <https://mojolang.org/docs/tools/testing.md>.
- Float comparisons use `assert_almost_equal` with `atol=`, never `assert_equal` <https://mojolang.org/docs/tools/testing.md>.
- Typed-error paths use plain `with assert_raises():` plus `contains="substring"` to pin the message; from `1.3`, `assert_raises[ParseError]()` checks the type, `error=` checks the value, and `check=` takes a predicate <https://mojolang.org/docs/tools/testing.md>.
- Randomized checks use `PropTest` with a `Strategy`: `PropTest().test(strategy, f)` calls `f` once per run with a drawn value; `f` is a function or a capturing closure of type `def(var StrategyType.Value) raises`, and it fails the test by raising <https://mojolang.org/docs/std/testing/prop/runner/PropTest.md>.
- Abort paths use `assert_aborts`: a failed `debug_assert` kills the process, so `try`/`except` cannot catch it; the helper re-runs the code in a re-exec child and checks the crash message <https://mojolang.org/docs/std/testing/assert_aborts.md>.

Test smells specific to this stack:

| Smell | Why it hurts here | Fix |
|---|---|---|
| A test function that is a struct method, takes arguments, or lacks the `test_` prefix | Discovery only picks up module-scope `def test_<name>() raises:` functions that return `None` <https://mojolang.org/docs/tools/testing.md> | Move it to module scope as `def test_<name>() raises:` |
| `assert_equal` on `Float64` results | `0.1 + 0.2` is `0.30000000000000004` at runtime while comptime literals stay exact, so bit equality fails on rounding <https://mojolang.org/docs/reference/cheat-sheets/compile-time.md> | `assert_almost_equal(got, want, atol=...)` |
| Many assertions in one test function | The function returns at the first raised assertion, hiding later checks <https://mojolang.org/docs/tools/testing.md> | Split into one test per behavior so each failure is visible |
| A bare `assert_true` guarding an invariant | The default report says only that the condition was unexpectedly `False` <https://mojolang.org/docs/tools/testing.md> | Pass `msg=` naming the violated invariant |

## Sources

- https://mojolang.org/docs/tools/testing.md supports `TestSuite` discovery, the test-function rules, every assertion above, `contains=`, and the first-failure-returns rule.
- https://mojolang.org/docs/std/testing/prop/runner/PropTest.md supports the `PropTest` shape and the `test(strategy, f)` signature.
- https://mojolang.org/docs/std/testing/assert_aborts.md supports the re-exec child behavior.
- https://mojolang.org/docs/reference/cheat-sheets/compile-time.md supports exact comptime literals versus rounded `Float64` arithmetic.
