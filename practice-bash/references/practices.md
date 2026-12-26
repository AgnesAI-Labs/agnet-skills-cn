# Bash practices
Grounded on 2026-12-12.

Each row pairs a bad practice with the best practice and names the failure the bad one causes. Quoting, `eval`, removal guards, and exit-status mechanics live in `security.md` and `common-failures.md`, not here.

| Bad practice | Best practice | Failure it causes | Source |
|---|---|---|---|
| Reading `$1` with no check | Guard inputs at the function top: `: "${1:?usage: cmd src}"` | A missing argument fails ten lines later with a confusing message | <https://www.shellcheck.net/wiki/SC2115> |
| Mixing diagnostics into captured output | Print data to stdout and diagnostics to stderr; `run` puts both streams in `$output` unless `--separate-stderr` is set | Log lines corrupt the value the caller captured | <https://bats-core.readthedocs.io/en/stable/writing-tests.html> |
| Space-joined strings for lists of files or flags | Store lists in arrays and expand with `"${items[@]}"` | An item containing a space splits into two arguments | <https://www.shellcheck.net/wiki/SC2086> |
| Assigning globals from helper functions | Declare every function variable `local` | A helper silently clobbers a caller variable of the same name | <https://tiswww.case.edu/php/chet/bash/bashref.html> |

Keep one contract per helper: arguments in, status out, human text on stderr. Callers check `$?` and tests use `run`.

```bash
compile_one() {
    local src=${1:?missing source}
    local out
    out=$(mktemp "${TMPDIR:-/tmp}/compile.XXXXXX") || return 1
    cc -o "$out" "$src" 2> "$out.log" || {
        cat "$out.log" >&2
        return 1
    }
    printf '%s\n' "$out"
}
```

## Sources

- `:?` failing on null or unset values: <https://www.shellcheck.net/wiki/SC2115>
- `run` combining stdout and stderr into `$output` unless `--separate-stderr` is set: <https://bats-core.readthedocs.io/en/stable/writing-tests.html>
- Arrays instead of space-joined strings: <https://www.shellcheck.net/wiki/SC2086>
- Function-local variables with `local`: <https://tiswww.case.edu/php/chet/bash/bashref.html>
