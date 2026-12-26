# Mojo concurrency

Grounded on 2026-12-12.

Use this file when the task adds threads, async tasks, shared state, locks, channels, or cancellation.

Mojo `1.3` still ships no finished async runtime: bare `async def` warns and `__async def` is private and unfinished <https://mojolang.org/releases/v1.2.0.md>, so keep concurrent designs synchronous and coordinate shared state explicitly. The standard library synchronizes through `std.atomic.Atomic` with an explicit `Ordering` on every operation. Coarse critical sections use `std.utils.lock`. Data races are found with the thread-sanitizer build flag, not by inspection.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Data race on a shared counter or flag | A shared `var` read and written from two threads | `Atomic` with `fetch_add`, `load`, and `store`; keep the default orderings (`load` and `store` are `Ordering.sequential`; `fetch_add` and `compare_exchange` are `Ordering.relaxed` only on Apple GPU targets) <https://mojolang.org/docs/std/atomic/atomic/Atomic.md> <https://mojolang.org/docs/std/atomic/atomic/Ordering.md> | `mojo build --sanitize thread` <https://mojolang.org/docs/cli/build.md> |
| Unprotected critical section | A hand-rolled integer flag loop | `BlockingSpinLock` with its `BlockingScopedLock` guard, which the guide describes as automatic lock management <https://mojolang.org/docs/std/utils/lock.md> | `mojo build --sanitize thread` |
| Compare-and-swap that fails once and gives up | `compare_exchange` with `weak=True` on a single attempt | Call the weak form only inside a retry loop, as its contract requires <https://mojolang.org/docs/std/atomic/atomic/Atomic.md> | Stress the loop under `--sanitize thread` and assert convergence |
| Reaching for `async`/`await` to overlap work | Bare `async def`, which warns from `1.2`, or `__async def`, which is private and unfinished <https://mojolang.org/releases/v1.2.0.md> | Keep the code synchronous; do not ship either spelling | The compiler warning on bare `async def` <https://mojolang.org/releases/v1.2.0.md> |

## Sources

- https://mojolang.org/docs/std/atomic/atomic/Atomic.md supports `fetch_add`, `load`, `store`, `compare_exchange`, the `weak` retry-loop contract, `sequential` `load` and `store` defaults, and Apple GPU `relaxed` defaults on `fetch_add` and `compare_exchange`.
- https://mojolang.org/docs/std/atomic/atomic/Ordering.md supports the `sequential`, `relaxed`, `acquire`, `release`, and `acquire_release` orderings (uppercase names deprecated in `1.3`).
- https://mojolang.org/docs/std/utils/lock.md supports `BlockingSpinLock`, `BlockingScopedLock`, and `SpinWaiter`.
- https://mojolang.org/docs/cli/build.md supports `--sanitize thread` and `--sanitize address`.
- https://mojolang.org/releases/v1.2.0.md supports the async rename: `__async` and `__await` mark unstable support, and the unprefixed spellings warn.
