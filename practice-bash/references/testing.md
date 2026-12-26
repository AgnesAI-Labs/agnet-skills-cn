# Bash testing
Grounded on 2026-12-12.

Bats runs each test in its own process. Use `run` and the helper libraries for assertions, filters for selection, and timeouts to stop hangs. Runner gates stay in `SKILL.md`.

| What | How | Confirm |
|---|---|---|
| Run a subset of tests | `bats --filter 'name pattern' test/` selects by test name; `bats --filter-tags a,b` selects by tags | Only matching tests execute |
| Split stdout and stderr assertions | `run --separate-stderr cmd` fills `$output` with stdout and `$stderr` with stderr (bats-core 1.5.0 and later) | Each stream asserts independently |
| Stop a hanging test | Set `BATS_TEST_TIMEOUT` before `setup()` starts, or in `setup_file()` | The test fails instead of blocking the suite |
| Honor `set -e` inside helpers under `run` | Pass `--errexit` to `bats` so `run` executes commands in a `set -eET` subshell; the 1.14.0 changelog says `run` honors `set -e` by default (with `suppress_errexit() { "$@" \|\| return $?; }` to opt out), while v1.14.0 `test_functions.bash` gates `bats_errexit_subshell` on `BATS_RUN_ERREXIT` (default behavior unconfirmed on 2026-12-12) | A helper called through `run` stops at its first failing command under `--errexit` |
| Share setup across every file | Put `setup_suite` and `teardown_suite` in `setup_suite.bash` next to the `.bats` files | The suite hooks run once around all files |
| Assert a command fails | Use `run ! cmd`; a bare `! cmd` does not fail the test because bash excludes negated returns from `set -e` | The test fails when the command unexpectedly succeeds |
| Share helpers and globals | Pass the exact filename to `load` (auto-appending `.bash` is deprecated), use `bats_load_library` for installed libraries, and declare shared globals with `declare -g` | Helpers resolve and variables survive `load` returning |
| Keep tests directory-independent | `cd` in `setup_file` or `setup`; bats starts in the directory where it was invoked | The suite passes from any working directory |
| Show real output on failure | Assert with `assert_output` and `assert_success` instead of `[ "$output" = ... ]` | Failures print the captured output |

Source helper files inside `setup` or the test itself. The example loads `compile_one` from `helpers/compile.bash` and uses `bats_load_library` for installed libraries. Files sourced at top level or in `setup_file` run before bats internals are ready and produce hard to diagnose errors.

```bash
setup() {
    bats_require_minimum_version 1.5.0
    bats_load_library bats-support
    bats_load_library bats-assert
    load 'helpers/compile.bash'
    cd "$BATS_TEST_DIRNAME" || return 1
}

@test "rejects a missing file" {
    run --separate-stderr compile_one /nonexistent.c
    assert_failure
    assert_stderr --partial "No such file"
}
```

Test smells specific to this stack: tests that pass only from one directory, bare `! cmd` assertions, `[ "$status" -eq 0 ]` instead of `assert_success`, and sourcing helpers at file top level.

## Sources

- `run`, `--separate-stderr`, `load`, `bats_load_library`, and `setup_suite`: <https://bats-core.readthedocs.io/en/stable/writing-tests.html>
- `BATS_TEST_TIMEOUT`, working directory, sourcing helpers, and `assert_output` over `[ ]`: <https://bats-core.readthedocs.io/en/stable/faq.html>
- Negated statements, `run` subshell variable loss, and `load` suffix with `declare -g`: <https://bats-core.readthedocs.io/en/stable/gotchas.html>
- `run` honoring `set -e` and the `--errexit` flag in 1.14.0: <https://github.com/bats-core/bats-core/blob/master/docs/CHANGELOG.md>
- `bats_require_minimum_version` guard for `--separate-stderr` before bats-core 1.5.0: <https://bats-core.readthedocs.io/en/stable/warnings/BW02.html>
- `--filter`, `--filter-tags`, and `--errexit` CLI flags: <https://bats-core.readthedocs.io/en/stable/usage.html>
- `run` gating `bats_errexit_subshell` on `BATS_RUN_ERREXIT` in v1.14.0: <https://raw.githubusercontent.com/bats-core/bats-core/v1.14.0/lib/bats-core/test_functions.bash>
