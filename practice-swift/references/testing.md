# Swift testing

Grounded on 2026-12-12.

| Tool | Exact command | What it covers |
|---|---|---|
| Swift Testing runner | `swift test` (`--num-workers N` sets how many tests run at once) | The full suite, including `@Test` suites and exit tests |
| Single test selection | `swift test --filter <regex>` to run matches, `swift test --skip <regex>` to exclude matches | One failing test without running the suite |
| Runtime checking | `swift test --sanitize=address`, `--sanitize=thread`, `--sanitize=undefined`, or `--sanitize=scudo` | Memory errors, data races, and undefined behavior during tests |
| Coverage and reporting | `swift test --enable-code-coverage` with `--show-codecov-path`; `--xunit-output <file>` for CI | Coverage export and machine-readable results |
| Exit tests | `#expect(processExitsWith:)` or `#require(processExitsWith:performing:)` | `precondition`, `fatalError`, and abnormal-exit paths |

Test smells specific to this stack:

- Suite passes with `--filter` on one test but fails under parallel runs: cases share mutable process state; build fresh state per test or serialize through an actor.
- Exit test fails even though the body runs: the declared expectation (for example `.failure`) does not match how the child actually exits; align the expectation with the real exit.
- Repeating a flaky test by hand in the terminal: use the scripted repetition flags from `swift test --help` so the rerun is reviewable and repeatable.

## Sources

- `swift test` flags for filter, skip, parallel, sanitizers, coverage, and xunit: <https://docs.swift.org/latest/documentation/packagemanagerdocs/swifttest/>
- Exit-test creation: <https://github.com/swiftlang/swift-testing/blob/swift-6.4.3-RELEASE/Sources/Testing/Testing.docc/exit-testing.md>
