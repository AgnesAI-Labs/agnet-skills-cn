# Python performance

Grounded on 2026-12-12.

Read this when the task optimizes a measured hot path. In a `uv` project, prefix each `python` command below with `uv run` so it profiles the project's interpreter and dependencies.

Profile before changing code. Use the sampling profiler for production-like runs, the tracing profiler for exact call counts, `timeit` for small snippets, and `tracemalloc` or `memray` for memory. Report the command, the sample count or loop count, and the before and after numbers.

| Step | Command | What it answers |
| --- | --- | --- |
| Sample a script | `python -m profiling.sampling run script.py` <https://docs.python.org/3/library/profiling.html> | Where wall time goes with near-zero overhead. |
| Sample with output | `python -m profiling.sampling run --flamegraph -o profile.html script.py` <https://docs.python.org/3/library/profiling.sampling.html> | Which call subtree to shrink first. |
| Attach to a live PID | `python -m profiling.sampling attach 12345` <https://docs.python.org/3/library/profiling.sampling.html> | What a running server is doing without restart. |
| Snapshot one stuck process | `python -m profiling.sampling dump 12345` <https://docs.python.org/3/library/profiling.sampling.html> | Current stack of every thread right now. |
| Exact call counts | `python -m profiling.tracing script.py` <https://docs.python.org/3/library/profiling.html> | Which fast function runs far more often than sampling shows. |
| Micro benchmark | `python -m timeit -s "setup"` with `-n` and `-r 5`, keep the `min` <https://docs.python.org/3/library/timeit.html> | Which of two spellings is faster for this input. |
| Allocation top lines | `tracemalloc.start(25)` then `take_snapshot().statistics("lineno")` <https://docs.python.org/3/library/tracemalloc.html> | Which file and line allocates the most. |
| Leak check | Two `take_snapshot()` calls around the suspect call, then `compare_to` <https://docs.python.org/3/library/tracemalloc.html> | Whether the call retains memory after return. |

Reliable changes, each measured with the tool above:

- Hoist `try` out of a hot loop instead of `try` per iteration; `ruff` flags the slow shape as `PERF203` <https://docs.astral.sh/ruff/rules/>.
- Build a transformed list with a comprehension instead of `result = []` plus `append` in a loop; `ruff` flags the manual shape as `PERF401` <https://docs.astral.sh/ruff/rules/>.
- Iterate a dict view directly instead of `list(d)` before the loop; `ruff` flags the extra cast as `PERF101` <https://docs.astral.sh/ruff/rules/>.
- Compare `--mode cpu` against the default wall-clock profile to separate CPU burn from IO wait before rewriting IO code <https://docs.python.org/3/library/profiling.sampling.html>.

```sh
python -m profiling.sampling run -d 30 -r 20khz script.py
python -m timeit "'-'.join(map(str, range(1000)))"
```

```python
import tracemalloc


def run_suspect():
    return [str(i) for i in range(1000)]


tracemalloc.start(25)
before = tracemalloc.take_snapshot()
run_suspect()
after = tracemalloc.take_snapshot()
for stat in after.compare_to(before, "lineno")[:10]:
    print(stat)
```

## Sources

- Sampling versus tracing and when to use each: <https://docs.python.org/3/library/profiling.html>
- Sampling commands, modes, and output formats: <https://docs.python.org/3/library/profiling.sampling.html>
- `timeit` interface and keeping the `min`: <https://docs.python.org/3/library/timeit.html>
- Snapshot, statistics, and diff workflow: <https://docs.python.org/3/library/tracemalloc.html>
- `PERF101`, `PERF203`, `PERF401`: <https://docs.astral.sh/ruff/rules/>
