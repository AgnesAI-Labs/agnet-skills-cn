# Bash security
Grounded on 2026-12-12.

Each row names a shell hazard with the unsafe form, the safe form, and the tool that detects it. Findings below reproduce on bash 5.3 unless noted.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Deleting the filesystem root | `rm -rf "$dir/"` with `dir` empty expands toward `/` | Guard the variable: `rm -rf "${dir:?}/"` so an empty value aborts | <https://www.shellcheck.net/wiki/SC2115> |
| Word splitting and glob expansion of untrusted values | `cmd $input` splits on spaces and expands `*` against the filesystem | Quote every expansion: `cmd "$input"` and `"${args[@]}"` | <https://www.shellcheck.net/wiki/SC2086> |
| Command injection through `eval` | `eval "$@"` re-splits array boundaries and runs expansions again | Drop the `eval` so the command runs without a second parse step | <https://www.shellcheck.net/wiki/SC2294> |
| Predictable temporary files | Creating `/tmp/work.$$` or fixed names that another user can pre-create | Create with `mktemp -d "${TMPDIR:-/tmp}/work.XXXXXX"` and remove it in an `EXIT` trap | reproduced on bash 5.3 on 2026-12-12 |
| Current directory silently on `PATH` | A leading, trailing, or doubled `:` in `PATH`, which bash treats as `.` | Set `PATH` explicitly with no empty entries so script lookups never resolve from the working directory | <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html> |
| Stale hashed command locations | Relying on a hashed path after directories changed | Use `command -p cmd` to search a fixed default path instead of the hash table | <https://tiswww.case.edu/php/chet/bash/NEWS> |

```bash
work=$(mktemp -d "${TMPDIR:-/tmp}/work.XXXXXX") || exit 1
trap 'rm -rf "${work:?}"' EXIT
```

## Sources

- `rm -rf` guard (SC2115): <https://www.shellcheck.net/wiki/SC2115>
- Quoting expansions (SC2086): <https://www.shellcheck.net/wiki/SC2086>
- `eval` on arrays (SC2294): <https://www.shellcheck.net/wiki/SC2294>
- `mktemp -d` template behavior: reproduced on bash 5.3 on 2026-12-12
- Empty `PATH` entry meaning the current directory: <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html>
- `command -p` no longer using the hash table (bash 5.2 item y): <https://tiswww.case.edu/php/chet/bash/NEWS>
