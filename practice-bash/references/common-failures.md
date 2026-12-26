# Bash common failures
Grounded on 2026-12-12.

Each row gives the exact error text or behavior, the cause, the fix, and how to confirm it. Error texts below were reproduced on bash 5.3. Version changes stay in `SKILL.md`.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `NOPE: unbound variable`, exit 127 | `set -u` is active and the name was never assigned | Assign a default before use: `: "${NOPE:=}"`, or export it from the caller | The script runs past the line with the variable set |
| `$'nosuchcmd\r': command not found`, exit 127 | The file has CRLF line endings, so the carriage return is part of the command name | Convert with `dos2unix` or `sed -i 's/\r$//'` and save new files with LF | `file script.sh` no longer reports CRLF |
| `dash: 1: [[: not found`, exit 127 | A `[[ ]]` test runs under `sh` (dash), where it is undefined | Use a `bash` shebang, or rewrite with `[ ]` for `sh` scripts | `shellcheck -s sh` flags it as SC3010 before it ships |
| A `local out=$(cmd)` line hides a failure | The `local` builtin returns zero and masks the substitution status | Declare first, assign separately: `local out; out=$(cmd)` | ShellCheck reports SC2155 on the combined form |
| A command fails inside a function that a `$( )` calls, and the function keeps running | Bash clears `-e` in command substitution subshells unless POSIX mode or `inherit_errexit` is on | Add `shopt -s inherit_errexit`, or write `out=$(set -e; deploy)` | With `inherit_errexit` set, the script exits at the failing call |
| `cmd \| grep -q pattern` passes or fails at random under `pipefail` | `grep -q` exits early, the producer dies on SIGPIPE, and `pipefail` reports the pipeline as failed | Feed input without a pipe: `grep -q pattern < <(cmd)` or `grep -q pattern <<< "$text"` | ShellCheck reports SC2337 on the piped form |
| `source helper.sh` fails with `helper.sh: No such file or directory`, or with `source: helper.sh: file not found` in POSIX mode; exit 1 | A name with no slash is searched on `PATH`; default bash also tries the working directory, and POSIX mode does not | Use an explicit path: `source ./helper.sh` or `source "$dir/helper.sh"` | The script sources the file from any working directory |

## Sources

- `local` masking return values (SC2155): <https://www.shellcheck.net/wiki/SC2155>
- `set -e` cleared in command substitution and `inherit_errexit` (SC2311): <https://www.shellcheck.net/wiki/SC2311>
- `grep -q` under `pipefail` (SC2337): <https://www.shellcheck.net/wiki/SC2337>
- `[[ ]]` undefined in POSIX sh (SC3010): verified with `shellcheck -s sh` and `dash` on 2026-12-12
- `unbound variable`, CR command names, and `source` misses: reproduced on bash 5.3 on 2026-12-12
- `source` PATH search and the working-directory fallback outside POSIX mode: <https://tiswww.case.edu/php/chet/bash/bashref.html>
- `set -e` cleared in command substitution subshells unless POSIX mode or `inherit_errexit`: <https://tiswww.case.edu/php/chet/bash/bashref.html>
