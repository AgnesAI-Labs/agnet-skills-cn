# Lean concurrency

Grounded on 2026-12-12.

Load this file when adding threads, async tasks, shared state, locks, channels, or cancellation.

## Concurrency model

Lean schedules pure `Task.spawn` and effectful `IO.asTask`, `EIO.asTask`, and `BaseIO.asTask` computations onto a runtime thread pool sized from `LEAN_NUM_THREADS` (defaulting to logical processor count and expanding when needed to avoid deadlocks), with priorities `default` through `max` (`8`) plus `dedicated` OS threads outside the pool <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/>. Higher-level asynchronous I/O runs in `Std.Async` (`BaseAsync`, `EAsync`, `Async`) and `ContextAsync` (a `ReaderT CancellationContext Async` layer with hierarchical cancellation trees), communicating via `Std.Channel`, `Std.CloseableChannel`, `Std.Mutex`, `Std.Condvar`, and `IO.Promise` <https://lean-lang.org/doc/reference/4.36.0/IO/Async/>. Impure `asTask` tasks and `ContextAsync` computations use cooperative cancellation: dropping a handle or cancelling a context only flips a flag that tasks must poll or select on <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> <https://lean-lang.org/doc/reference/4.36.0/IO/Async/>.

## Hazards

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Read-modify-write race on `IO.Ref` | Running `let v ← ref.get` followed by `ref.set (f v)` across concurrent tasks | Use `ref.modify`, `ref.modifyGet`, or `ref.swap` for atomic pure updates, or guard multi-step `IO` critical sections with `Std.Mutex.atomically` (avoid `unsafe` `ST.Ref.take`/`put` unless writing a low-level primitive, because unbalanced `put` is undefined behavior) <https://lean-lang.org/doc/reference/4.36.0/IO/Mutable-References/> <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> | Stress test with `IO.asTask (prio := .dedicated)` and randomized `IO.sleep` delays |
| Re-entering a non-recursive `Std.Mutex` | Calling `Std.Mutex.atomically` or `atomicallyOnce` on a thread that already holds the underlying `BaseMutex` (undefined behavior) | Keep critical sections non-reentrant and free of callbacks that re-lock the same mutex, or use `Std.RecursiveMutex` when re-entrancy is required <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> | Code review of nested `atomically` calls; hangs under concurrent tests |
| Hanging on a dropped unresolved `IO.Promise` | Calling `promise.result!` on a promise that may be dropped before `promise.resolve` (panics, and without fatal panics blocks forever) | Use `promise.result?` (returns `none` if dropped unresolved) or `promise.resultD dflt`, or use `Std.CloseableChannel` to signal completion <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> | Unit test dropping the producer handle without resolving |
| Unbounded channel memory growth | Creating `Std.Channel.new` with default `capacity := none` between a fast producer and slow consumer | Bound capacity explicitly with `Std.Channel.new (some n)` (buffered) or `Std.Channel.new (some 0)` (rendezvous), or use `Std.CloseableChannel.new (some n)` <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> | Backpressure load test monitoring memory growth |
| Uncanceled impure tasks and `Async.race` orphans | Dropping an `IO.asTask` handle assuming it stops (only pure `Task.spawn` stops automatically), or calling `Async.race` / `Async.concurrently` expecting losing or sibling tasks to cancel | Poll `IO.checkCanceled` in impure loops; in async code use `ContextAsync.race` and `ContextAsync.concurrently` with cooperative checks (`ContextAsync.isCancelled`, `ContextAsync.awaitCancellation`, or `Selectable.one` with `Selector.cancelled`) <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> <https://lean-lang.org/doc/reference/4.36.0/IO/Async/> | Lifecycle test asserting workers exit after `IO.cancel` or `ContextAsync.cancel` |
| Silently vanished errors in `Async` tasks | Launching work via `Std.Async.background` or `ContextAsync.disown`, or never `await`ing an `async` task (errors vanish); assuming `Async.concurrently` reports errors chronologically (it awaits positionally) or `Async.race` ignores a fast error | `await` tasks whose failures must propagate, catch and log errors inside `background`/`disown` actions, and handle fast-error results from `race` explicitly <https://lean-lang.org/doc/reference/4.36.0/IO/Async/> | Test throwing `IO.userError` inside the background or losing branch |
| Spurious wakeups on `Std.Condvar` | Calling `Std.Condvar.wait` once without checking the condition in a loop | Wait through `Std.Mutex.atomicallyOnce mutex condvar pred k` or `Std.Condvar.waitUntil condvar baseMutex pred` <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> | Code review of every `Condvar.wait` call |
| Pool starvation from blocking calls or `Timer` zero-period assumptions | Running blocking I/O or blocking FFI on pooled priorities (`default`..`max`); assuming a repeating `Timer` with period `0` ms fires once (`4.36.0` ticks every millisecond) | Run blocking work with `prio := .dedicated` or use non-blocking `Std.Async` primitives, and pass a positive period for repeating timers <https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/> <https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/> | Run integration tests with `LEAN_NUM_THREADS=2` to expose pool starvation |

```lean
import Std

open Std.Async in
def waitOrCancel (ch : Std.CloseableChannel Nat) : ContextAsync (Option Nat) := do
  Selectable.one #[
    .case ch.recvSelector (fun n? => return n?),
    .case (← Selector.cancelled) (fun _ => return none)
  ]
```

## Sources

- https://lean-lang.org/doc/reference/4.36.0/IO/Tasks-and-Threads/ (`Task.spawn` vs `IO.asTask`, `LEAN_NUM_THREADS`, priorities `default`..`max` `8` and `dedicated`, `IO.checkCanceled`, `IO.cancel`, `Promise.result!` vs `result?`, `Std.Channel.new`, `Std.CloseableChannel`, `Std.Mutex.atomically`, `Std.RecursiveMutex`, `Std.Condvar.waitUntil`)
- https://lean-lang.org/doc/reference/4.36.0/IO/Mutable-References/ (`ST.Ref.modify`, `modifyGet`, `swap`, `get`/`set` race, `unsafe` `take`/`put` UB invariant)
- https://lean-lang.org/doc/reference/4.36.0/IO/Async/ (`Async`/`EAsync`/`BaseAsync`, `background`, `disown` error loss, `concurrently` positional error order, `race` non-canceling vs `ContextAsync.race`, `ContextAsync.isCancelled`, `awaitCancellation`, `Selector.cancelled`)
- https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/ (repeating `Timer` 0 ms period now ticks every millisecond)
