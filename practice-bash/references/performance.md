# Bash performance
Grounded on 2026-12-12.

Measure first with the `time` keyword on the real workload, change one thing, and compare. Findings below were reproduced on bash 5.3.

| Change | Why it matters | How to measure it |
|---|---|---|
| Capture output with `${ cmd; }` instead of `$(cmd)` in hot loops | The new form runs in the current shell: `BASHPID` is identical inside and outside, so one fork per call disappears | `time` the loop before and after on the real input |
| Read files with `mapfile -t arr < file` instead of a `while read` loop | One builtin call replaces thousands of `read` iterations plus per-line arithmetic | `time` both forms on the target file size |
| Skip sorting huge globs with `GLOBSORT=none` | Pathname expansion sorts results by the `GLOBSORT` value, and `none` is one of its values; the sort time saved is unconfirmed on 2026-12-12 | List a large directory with and without the variable under `time` |
| Replace the shell with the last command via `exec` | `exec cmd` replaces the shell without creating a new process | `ps` shows one process instead of a shell plus child |

`${ cmd; }` strips trailing newlines like `$( )` and leaves side effects such as `cd` and variable assignments in the current shell. Prefer it only where the fork is the cost, not for clarity alone.

```bash
out=${ git rev-parse --short HEAD; }
echo "built $out in shell $BASHPID"
```

`GLOBSORT` also accepts `name`, `size`, `blocks`, `mtime`, `atime`, `ctime`, and `numeric`, each optionally prefixed with `-` for descending order.

## Sources

- `${ cmd; }` running without forking and `GLOBSORT` values: <https://tiswww.case.edu/php/chet/bash/NEWS>
- Same `BASHPID` inside `${ ; }`, differing inside `$( )`: reproduced on bash 5.3 on 2026-12-12
- `exec` replacing the shell without a new process: <https://tiswww.case.edu/php/chet/bash/bashref.html>
