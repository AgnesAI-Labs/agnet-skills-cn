# Bash concurrency
Grounded on 2026-12-12.

Bash has no threads. Concurrency means pipelines, background jobs, process substitution, and coprocesses, all as separate processes with no shared variables. Findings below were reproduced on bash 5.3.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Pipeline stages cannot return variables | Setting a variable inside `cmd \| while read` and reading it after | Restructure around process substitution or redirection: `while read -r l; do ...; done < <(cmd)` | reproduced on bash 5.3 on 2026-12-12 |
| Lost job status | `job & wait` returns zero even when the job failed | Wait on the pid: `job & pid=$!; wait "$pid"` | reproduced on bash 5.3 on 2026-12-12 |
| Unbounded parallel jobs | Starting N background jobs and one `wait` | Bound the fan-out by keeping each child PID, waiting on the oldest PID once the limit is reached, then waiting on the rest after the loop. A bare counter with `wait -n` fails on bash 5.2 when jobs finish early, because `wait -n` with no unwaited-for child returns 127 | <https://tiswww.case.edu/php/chet/bash/NEWS> |
| Wrong stage blamed for a pipeline failure | Reading `$?` after a pipeline, which reports only the last stage | Read `${PIPESTATUS[@]}` immediately, or set `pipefail` so the pipeline reports the rightmost nonzero status | <https://tiswww.case.edu/php/chet/bash/bashref.html> |

Each pipeline stage runs in a subshell: assignments and `cd` inside it vanish when the stage ends.

```bash
x=0
echo hi | { read -r got; x=1; }
echo "got=[$got] x=$x"   # got=[] x=0
```

Bounded parallelism keeps at most four jobs running and stops at the first failed job it waits on.

```bash
pids=()
for f in *.log; do
    process "$f" &
    pids+=("$!")
    if ((${#pids[@]} >= 4)); then
        wait "${pids[0]}" || exit 1
        pids=("${pids[@]:1}")
    fi
done
for pid in "${pids[@]}"; do
    wait "$pid" || exit 1
done
```

## Sources

- Pipeline subshell variable loss and `wait` pid semantics: reproduced on bash 5.3 on 2026-12-12
- `wait -n` returning terminated jobs and process substitutions: <https://tiswww.case.edu/php/chet/bash/NEWS>
- `PIPESTATUS`, `pipefail` (rightmost nonzero status), `wait` with a PID, and `wait -n` returning 127 with no unwaited-for child: <https://tiswww.case.edu/php/chet/bash/bashref.html>
