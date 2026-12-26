# OCaml test commands and smells

Grounded on 2026-12-12.

Read this when the task writes or repairs tests. It covers the `alcotest` and `qcheck` commands and the smells specific to this stack.

## Run forms

| Command | Use |
|---|---|
| `dune runtest` | Run the suite in the current directory and below; `dune test` is the same command <https://dune.readthedocs.io/en/stable/tests.html> |
| `dune runtest test` | Run only the tests under the `test` directory and its subdirectories <https://dune.readthedocs.io/en/stable/tests.html> |
| `dune test tests/myCramTest.t` | Run one cram test by path, for file or directory cram tests <https://dune.readthedocs.io/en/stable/tests.html> |
| `ALCOTEST_JUNIT=1 dune test` | Also write one JUnit XML report per run under `_build/_tests/junit` for CI upload <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> |
| `QCheck.Test.check_exn test` | Run one property from the toplevel and raise on failure <https://github.com/c-cube/qcheck> |
| `QCheck_base_runner.run_tests [t1; t2]` | Run a list of properties with the base runner; add `~verbose:true` for full output <https://github.com/c-cube/qcheck> |

## Test organization

| Form | Use |
|---|---|
| `test_case "name" `Quick f` | The default: runs on every invocation <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> |
| `test_case "name" `Slow f` | Stress tests only; skip them locally with the `-q` flag <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> |
| `Tag` conditions with `--tags` or `ALCOTEST_TAGS` | Run subsets such as release-only or CI-only tests, for example `test --tags=ci` <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> |
| `QCheck.Test.make ~count:1000 ~name:"..." gen prop` | One property with an explicit case count and generator, for example `QCheck.(list nat_small)` <https://github.com/c-cube/qcheck> |
| `qcheck-core`, `qcheck-alcotest`, `qcheck-ounit` | The package split: core engine only, alcotest runner, ounit runner; `qcheck` is the compatibility alias <https://github.com/c-cube/qcheck> |

## Test smells

| Smell | Fix |
|---|---|
| Filtering by the case title, such as `./suite.exe test 'Lower case'`, selects nothing | Filter by test name and optional numbers, such as `./suite.exe test 'string-case'` or `./suite.exe test 'string-case' '1..3'` <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> |
| Comparing output with manual string equality instead of a testable | Assert with `Alcotest.check` and a `TESTABLE`, for example `Alcotest.(check string)`, so failures print both sides <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> |
| A low `~count` on stateful or shrinking properties | Raise `~count` and read the shrink-step line, such as `failed on 1 cases: [0; 1] (after 11 shrink steps)`, which names the smallest counterexample <https://github.com/c-cube/qcheck> |

## Sources

- https://dune.readthedocs.io/en/stable/tests.html - supports `dune runtest`, directory scoping, and cram path selection.
- https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md - supports speed levels, tags, JUnit reports, and the filter-by-name rule.
- https://github.com/c-cube/qcheck - supports `Test.make`, `check_exn`, the base runner, shrink output, and the package split.
