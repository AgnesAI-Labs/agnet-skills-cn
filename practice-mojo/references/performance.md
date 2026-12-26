# Mojo performance

Grounded on 2026-12-12.

Use this file when the task optimizes a measured hot path. Do not guess: every change below names its measurement. Profiler flags (`--sanitize`, `--fp-mode`) stay in `SKILL.md`.

Profile with `std.benchmark`: `run()` repeats the function until `min_runtime_secs` (default `0.1`) elapses, up to `max_iters` (default `1_000_000_000`) or `max_runtime_secs` (default `60`), and returns a `Report` with the average time in ns <https://mojolang.org/docs/std/benchmark/benchmark/run.md>. For comparisons across runs use `Bench` with a `BenchConfig` and record throughput with `ThroughputMeasure`, then print with `dump_report` <https://mojolang.org/docs/std/benchmark/quick_bench/QuickBench.md>. For quick clocks use `time_function`, `perf_counter_ns`, or `monotonic` from `std.time` <https://mojolang.org/llms-stdlib.txt>.

| Change | How to measure it |
|---|---|
| Benchmark with `std.benchmark.run()` instead of a hand-rolled timing loop, so warmup and statistics are handled | Read the `Report` (average, min, max per batch); rerun and require the delta to survive noise <https://mojolang.org/docs/std/benchmark/benchmark/run.md> |
| Wrap the measured value with `keep()` and surround regions with `black_box()` or `clobber_memory()` so the optimizer cannot elide the work | The benchmark time must move when the workload changes; a zero-time `Report` means the code was optimized away <https://mojolang.org/llms-stdlib.txt> |
| Shape one-off microbenchmarks as `QuickBench.run` targets: one closure with no arguments that captures its inputs and returns a `TrivialRegisterPassable` value or nothing, such as `qb.run(lambda () {x} -> Float32: exp(x), bench_id=BenchId("exp"))`, identified by a `BenchId` | `dump_report` before and after the change; keep the same `BenchId` so runs compare <https://mojolang.org/docs/std/benchmark/quick_bench/QuickBench.md> |
| Compare optimization levels explicitly instead of tuning against an unoptimized build | `mojo build --optimization-level 0` against the default level `3`, under the same `Bench` harness <https://mojolang.org/docs/cli/build.md> |
| Specialize numeric code per target with `simd_width_of[DType.float32]()` and a `CompilationTarget` query instead of hard-coding widths | Measure on each target; lane counts inside kernels stay on `WARP_SIZE` (stated in `SKILL.md`) <https://mojolang.org/docs/reference/cheat-sheets/compile-time.md> |

## Sources

- https://mojolang.org/docs/std/benchmark/benchmark/run.md supports the `run()` signature and its defaults.
- https://mojolang.org/docs/std/benchmark/quick_bench/QuickBench.md supports the no-argument closure form, `BenchId`, `ThroughputMeasure`, and `dump_report`.
- https://mojolang.org/llms-stdlib.txt supports `keep`, `black_box`, `clobber_memory`, `time_function`, `perf_counter_ns`, and `monotonic`.
- https://mojolang.org/docs/cli/build.md supports the `--optimization-level` default of `3`.
- https://mojolang.org/docs/reference/cheat-sheets/compile-time.md supports `simd_width_of` and `CompilationTarget` queries.
