# Lean performance

Grounded on 2026-12-12.

Load this file when optimizing a measured elaboration or runtime hot path.

## Profiling elaboration and runtime

- Cumulative elaboration times per command: enable `set_option profiler true` (`profiler.threshold` defaults to `100` ms) <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Util/Profile.lean>.
- Structured elaboration flamegraphs: enable `set_option trace.profiler true` (`trace.profiler.threshold` defaults to `10` ms, or heartbeats when `trace.profiler.useHeartbeats true` for deterministic comparisons). Export to Firefox Profiler JSON with `trace.profiler.output "profile.json"` or serve live with `trace.profiler.serve true`; keep `trace.profiler.output.pp false` (default) to avoid pretty-printing overhead <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Util/Trace.lean>.
- Definitional-equality and kernel counters: enable `set_option diagnostics true` (`diagnostics.threshold` defaults to `20`) <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/CoreM.lean>.
- Compiled executable CPU profiling (`4.36.0`): record a demangled Firefox Profiler trace with `lake samply` (requires `samply`, `curl`, and `gzip`; `-o <file>` overrides `./profile-demangled.json.gz`, `--no-serve` skips opening a browser):

```sh
lake samply myExe -- -- arg1 arg2
```

  Source: <https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/>, <https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/>.

- Runtime reference-count sharing and compiler IR: insert `dbgTraceIfShared "label" val` in compiled binaries (do not trust `dbgTraceIfShared` under `#eval`, which distorts sharing) and inspect `inc`, `dec`, and `isShared` with `set_option trace.compiler.ir.result true` <https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Reference-Counting/>.

## Changes that reliably matter

| Bottleneck | Fix | How to measure |
|---|---|---|
| Shared `Array`, `ByteArray`, or `String` forcing O(n) copy-on-write | Use the value linearly (drop prior aliases before updating) so Lean mutates in place, and pre-allocate with `Array.emptyWithCapacity n` or `ByteArray.emptyWithCapacity n` <https://lean-lang.org/doc/reference/4.36.0/Basic-Types/Arrays/> <https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Reference-Counting/> | Compiled binary with `dbgTraceIfShared` emits no `shared RC` line on stderr, and `trace.compiler.ir.result true` shows no `inc` before the update |
| Hidden O(n) conversions between `Array` and `List`, or `ByteArray` and `Array UInt8` | Avoid calling `Array.mk`, `Array.toList`, `ByteArray.mk`, or `ByteArray.data` in hot loops (all four take O(n) time at runtime despite looking like constructors or fields) <https://lean-lang.org/doc/reference/4.36.0/Basic-Types/Arrays/> <https://lean-lang.org/doc/reference/4.36.0/Basic-Types/Byte-Arrays/> | Profile with `lake samply` for `toArrayImpl` / `toListImpl` frames |
| Boxing unboxed scalars in generic containers or `Nat` array indices | Store raw bytes in `ByteArray` instead of `Array UInt8` (no pointer indirection), keep scalar fields monomorphic in constructors instead of polymorphic fields, and index tight loops with `Array.uget` / `ByteArray.uget` (`USize` index) to skip `Nat` unboxing <https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Boxing/> <https://lean-lang.org/doc/reference/4.36.0/Basic-Types/Arrays/> <https://lean-lang.org/doc/reference/4.36.0/Basic-Types/Byte-Arrays/> | Compare `lake samply` CPU samples and `trace.compiler.ir.result true` |
| Closure allocation on hot higher-order functions | Annotate higher-order helpers with `@[specialize]` (optionally naming parameter names or 1-based indices) and small wrappers with `@[inline]` or `@[inline_if_reduce]` (for structurally recursive defs); use `@[macro_inline]` only on exposed non-recursive functions needing lazy argument evaluation, and `@[weak_specialize]` on types that should only specialize alongside another trigger <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Compiler/Specialize.lean> <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Compiler/InlineAttrs.lean> | Check `trace.compiler.ir.result true` for eliminated closure allocations and re-run `lake samply` |
| Multi-threaded atomic RC contention on shared heap objects | Keep mutable working buffers thread-local inside each task and merge results once at the boundary so values stay in Lean's faster single-threaded RC partition <https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Reference-Counting/> | Benchmark wall time and `lake samply` atomic RC frames before and after partitioning |
| Cross-command type-class cache invalidation during elaboration (`4.36.0`) | Lean `4.36.0` persists closed type-class queries (no metavariables, free variables, or local instances) across commands; keep local instances and mid-file `attribute [reducible]` changes scoped tightly so the shared cache stays valid <https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/> | Compare heartbeats with `set_option trace.profiler true` and `set_option trace.profiler.useHeartbeats true` |

```lean
set_option trace.profiler true
set_option trace.profiler.useHeartbeats true
set_option trace.profiler.threshold 100

def buildBuffer (n : Nat) : ByteArray := Id.run do
  let mut buf := ByteArray.emptyWithCapacity n
  for i in [0:n] do
    buf := buf.push i.toUInt8
  return buf
```

## Sources

- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Util/Profile.lean (`profiler`, `profiler.threshold` default `100` ms)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Util/Trace.lean (`trace.profiler`, `threshold` `10`, `useHeartbeats`, `output`, `serve`, `output.pp`)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/CoreM.lean (`diagnostics`, `diagnostics.threshold` `20`)
- https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/ (`lake samply`, `-o`, `--no-serve`, required `samply`/`curl`/`gzip`)
- https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/ (`lake samply`, `4.36.0` cross-command type-class cache conditions)
- https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Reference-Counting/ (`dbgTraceIfShared`, `#eval` caveat, `trace.compiler.ir.result`, single-threaded vs multi-threaded RC partition)
- https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Boxing/ (boxing of unboxed types in generic containers and polymorphic fields)
- https://lean-lang.org/doc/reference/4.36.0/Basic-Types/Arrays/ (`Array.emptyWithCapacity`, O(n) `Array.mk`/`Array.toList`, `Array.uget`)
- https://lean-lang.org/doc/reference/4.36.0/Basic-Types/Byte-Arrays/ (`ByteArray` packed representation, `emptyWithCapacity`, O(n) `ByteArray.mk`/`data`, `ByteArray.uget`)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Compiler/InlineAttrs.lean (`inline`, `noinline`, `always_inline`, `inline_if_reduce`, `macro_inline` non-recursive exposed requirement)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Compiler/Specialize.lean (`specialize`, `nospecialize`, `weak_specialize`)
