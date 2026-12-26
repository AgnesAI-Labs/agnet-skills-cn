# Nim performance

Grounded on 2026-12-12.

## Profiling and inspection

Measure on a release build before changing hot code. Note that `--stackTrace:on` (required by ESTP) slows execution compared with a plain `-d:release` build (<https://nim-lang.org/docs/estp.html>).

```sh
# Embedded Stack Trace Profiler (ESTP): CPU sampling -> profile_results.txt
nim c --profiler:on --stackTrace:on src/main.nim

# ESTP memory allocation profiler (note --profiler:off is required)
nim c --profiler:off --stackTrace:on -d:memProfiler src/main.nim

# Native profiler symbols for perf / valgrind, or heaptrack integration
nim c -d:release --debugger:native src/main.nim
nim c -d:release -d:heaptrack src/main.nim

# Compiler copy/allocation hints and ARC/ORC lowering dump
nim c -d:release --hint:Performance:on --expandArc:hotProc src/main.nim
```

- Guard ESTP import with `when compileOption("profiler"): import std/nimprof`; adjust interval with `setSamplingFrequency(intervalInUs)` (default 5 ms) and add `-d:ignoreAllocationSize` with `-d:memProfiler` to count allocation frequency instead of bytes (<https://nim-lang.org/docs/estp.html>, <https://nim-lang.org/docs/nimprof.html>).
- Profile compile-time VM or macro bottlenecks with `--profileVM:on` and `--benchmarkVM:on` (<https://nim-lang.org/docs/nimc.html>).

## Changes that reliably matter

| Optimization | Concrete mechanism | How to measure | Source |
|---|---|---|---|
| Eliminate hidden `=copy` calls in hot procs | Inspect `--hint:Performance:on` and `--expandArc:procName` (or `--expandArc:fileName`); replace allocating slices `s[a..b]` with zero-copy `toOpenArray(s, a, b)`, use `move` (or static `ensureMove`), and enable `--sinkInference:on` where appropriate | Confirm zero `=copy` calls in `--expandArc` output and lower allocs in `-d:memProfiler` / `heaptrack` | <https://nim-lang.org/docs/mm.html>, <https://nim-lang.org/docs/destructors.html>, <https://nim-lang.org/docs/system.html>, <https://nim-lang.org/docs/nimc.html> |
| Reduce RC traffic on linked-structure traversals | Annotate non-owning traversal variables (`var it {.cursor.} = root`) or non-owning back-edges with `{.cursor.}` (raw unchecked non-owning pointer; not a weak pointer) | Compare `--expandArc` RC ops and `perf` cycles on traversal loops | <https://nim-lang.org/docs/destructors.html> |
| Enable Nim 2.4 small-string optimization and pre-allocate buffers | Build with `--strings:sso` after migrating raw pointer accesses per `SKILL.md`; pre-size with `newStringOfCap`, `newSeqOfCap`, and `initTable(initialSize)`, and reuse buffers with `std/strbasics` (`add(var string, openArray[char])`, in-place `strip`, `setSlice`) instead of repeated `&` or `fmt"..."` (each `fmt` allocates a fresh `newStringOfCap`) | Measure RSS and allocation counts with `-d:memProfiler` or `-d:heaptrack` under both default strings and `--strings:sso` | <https://nim-lang.org/blog/2026/10/28/nim-240.html>, <https://nim-lang.org/docs/system.html>, <https://nim-lang.org/docs/strbasics.html>, <https://nim-lang.org/docs/strformat.html>, <https://nim-lang.org/docs/tables.html> |
| Skip cycle-collector overhead on cycle-free graphs | Mark provably acyclic recursive `ref object` types with `{.acyclic.}` (safe if wrong: leaks cycles without breaking memory safety); for binaries with no cycles and no `std/asyncdispatch`, `--mm:arc` produces smaller code and skips ORC bookkeeping (never use `--mm:arc` with `std/asyncdispatch`, whose futures form cycles and leak memory) | Compare runtime, binary size, and leak checks under `--mm:orc` vs `{.acyclic.}` / `--mm:arc` | <https://nim-lang.org/docs/mm.html>, <https://nim-lang.org/docs/manual.html> |
| Reuse `FutureVar[T]` in hot async loops and avoid `Mimetypes` reloads | Use `newFutureVar[T]` + `clean` from `std/asyncfutures` to avoid per-iteration `Future` allocations; pass a cached `mimeDb = newMimetypes()` into `httpclient.addFiles` so it does not allocate a new database per call | Profile allocations with `-d:memProfiler` or `-d:heaptrack` | <https://nim-lang.org/docs/asyncfutures.html>, <https://nim-lang.org/docs/httpclient.html> |
| Tune release optimization, LTO, and binary size | Build production binaries with `-d:release -d:lto` (or `-d:lto_incremental` on Clang/VCC), `--opt:speed` for throughput, or `--opt:size -d:lto -d:strip` for footprint; `--panics:on` turns `Defect` into process termination and `--exceptions:goto` selects goto-based exception lowering | Benchmark throughput and binary size before and after each flag | <https://nim-lang.org/docs/nimc.html> |
| Speed up incremental and parallel builds | Compile with Nim 2.4 `--ic:on` (multi-process parallel incremental rebuilds; Nim 2.4 release notes measured compiling the Nim compiler dropping from 31 s to 25 s cold on 16 cores) and `--parallelBuild:0` | Time cold and incremental builds with `time nim c --ic:on` | <https://nim-lang.org/blog/2026/10/28/nim-240.html>, <https://nim-lang.org/docs/nimc.html> |

## Verifying zero-copy moves statically

```nim
proc appendToken(dst: var seq[string]; tok: sink string) =
  dst.add(ensureMove tok)
```

## Sources

- <https://nim-lang.org/docs/estp.html> (supports: `--profiler:on --stackTrace:on`, `--profiler:off --stackTrace:on -d:memProfiler`, `-d:ignoreAllocationSize`, `profile_results.txt`, `--stackTrace:on` overhead)
- <https://nim-lang.org/docs/nimprof.html> (supports: `setSamplingFrequency` 5 ms default, `enableProfiling`/`disableProfiling`)
- <https://nim-lang.org/docs/nimc.html> (supports: `-d:release`, `--debugger:native`, `-d:heaptrack`, `--hint:Performance:on`, `--expandArc`, `--profileVM:on`, `--benchmarkVM:on`, `-d:lto`, `-d:lto_incremental`, `--opt:speed`, `--opt:size`, `-d:strip`, `--panics:on`, `--exceptions:goto`, `--parallelBuild:0`)
- <https://nim-lang.org/docs/mm.html> (supports: `--expandArc:functionName`/`fileName`, `--mm:arc` vs `--mm:orc`, `{.acyclic.}`, `std/asyncdispatch` leaking cycles under `--mm:arc`)
- <https://nim-lang.org/docs/destructors.html> (supports: `move`, `ensureMove`, `--sinkInference:on`, `{.cursor.}` non-owning pointer)
- <https://nim-lang.org/docs/system.html> (supports: `toOpenArray`, `newStringOfCap`, `newSeqOfCap`)
- <https://nim-lang.org/docs/strbasics.html> (supports: in-place `add(var string, openArray[char])`, `strip`, `setSlice`)
- <https://nim-lang.org/docs/strformat.html> (supports: `fmt`/`&` allocating a new `newStringOfCap` per expansion)
- <https://nim-lang.org/docs/tables.html> (supports: `initTable(initialSize)`)
- <https://nim-lang.org/docs/manual.html> (supports: `{.acyclic.}` pragma safety note)
- <https://nim-lang.org/docs/asyncfutures.html> (supports: `newFutureVar` and `clean` for reducing Future allocations)
- <https://nim-lang.org/docs/httpclient.html> (supports: `addFiles(..., mimeDb = mimes)` avoiding per-call `Mimetypes` allocation)
- <https://nim-lang.org/blog/2026/10/28/nim-240.html> (supports: `--strings:sso`, `--ic:on` 31 s vs 25 s cold build benchmark)
