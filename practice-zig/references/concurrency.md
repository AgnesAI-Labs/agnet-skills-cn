# Zig concurrency with std.Io

Grounded on 2026-12-12.

Load when the task adds threads, async tasks, shared state, locks, channels, or cancellation.

Zig 0.17 runs concurrent work through the `std.Io` interface rather than language keywords or a thread pool. `io.async` spawns a task as a `Future(T)`; `Group`, `Queue`, `Select`, and `Batch` coordinate tasks. Cancellation arrives as `error.Canceled` at cancelation points <https://ziglang.org/download/0.16.0/release-notes.html>.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Dropped task handle | `io.async` with no `await` or `cancel`. `Group.await` or `Group.cancel` must run before the scope ends, because only then are all tasks of the group guaranteed to have run <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig> | `defer if (future.cancel(io)) \|resource\| resource.deinit() else \|_\| {}`, so cancel also releases the task's resource <https://ziglang.org/download/0.16.0/release-notes.html> | Leak reports from the checking allocator; review every `async` for its settle |
| Swallowed cancellation | Catching `error.Canceled` and continuing as if nothing happened. The `Future.cancel` doc says it is usually a bug to ignore it <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig> | Propagate it; or call `io.recancel()` and do not propagate, which rearms the request; or make it unreachable with `io.swapCancelProtection()` <https://ziglang.org/download/0.16.0/release-notes.html> | Tests that cancel a task and assert prompt shutdown |
| Shared `Future` or `Group` across threads | Awaiting or canceling one future from two threads. `await` and `cancel` are idempotent but not threadsafe <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig> | Single owner per future; share data through `std.atomic.Value` or guard it with `std.Io.Mutex` <https://ziglang.org/download/0.16.0/release-notes.html> | Review ownership; races between resize, remap, and free panic or fault under `SafeAllocator` <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig> |
| Unbalanced mutex use | `lock` without `unlock`, or `unlock` on an unlocked mutex, which is `unreachable` <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig> | `try m.lock(io)` then `defer m.unlock(io)`, since `lock` is a cancelation point and returns `Cancelable!void`; `lockUncancelable` for sections that must not be cancelled; `tryLock` returns `bool` for best-effort paths | Checked-mode panic on misuse; a deadlock shows as a `--test-timeout` kill |
| Global mutable state as shared context | Hand-rolled once-init or lazy globals, the pattern `practices.md` warns against | Pass state through task arguments or an `Io` value; see `practices.md` | Tests run in varied orders expose the coupling |
| Detached thread nobody settles | `std.Thread.spawn` then dropping the handle; the thread outlives the scope that started it <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Thread.zig> | `join` every spawned thread, or `detach` deliberately with a shutdown protocol the thread honors | A `--test-timeout` kill or a hang at exit points at the missing settle |
| Unbounded producer flooding memory | Hand-rolled queue with no backpressure between producers and consumers | Use a bounded `Queue(T)`: consumers suspend when it is empty and producers suspend when it is full <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig> | Memory stays flat under burst load; producers block instead of buffering forever |

## Shared references

Cross-language concurrency structure (sharding, bounded queues versus lock-free designs, false sharing, structured concurrency) lives in `optimize-extremely/references/concurrency-design.md`; use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. Atomic ordering proofs route to `memory-model`. This file keeps the Zig and `std.Io` APIs.

## Sources

- https://ziglang.org/download/0.16.0/release-notes.html
- https://ziglang.org/download/0.17.0/release-notes.html
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Thread.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig
