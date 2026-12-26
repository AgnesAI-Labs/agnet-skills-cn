# Odin concurrency hazards

Grounded on 2026-12-12.

Odin threads are explicit: `thread.create` makes a suspended thread, `thread.start` runs it, `thread.join` waits for it, and `thread.destroy` frees it <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/thread/thread.odin>. A `thread.Pool` runs queued `Task` values on fixed threads, bounded by a `sync.Sema` and guarded by a `sync.Mutex` <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/thread/thread_pool.odin>. Threads exchange fixed-size messages through `chan.Chan`, and `nbio` allows at most one event loop per thread <https://pkg.odin-lang.org/core/nbio/>.

## Hazard rows

| Hazard | Unsafe form | Safe form |
|---|---|---|
| Touching a running pool | Reading or writing pool members directly while pool threads run; the pool memory address must not change until it is destroyed <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/thread/thread_pool.odin> | Init once with `pool_init`, hand out work only through tasks, then `pool_start`, `pool_join`, and `pool_destroy` |
| Lost thread temp allocator | Setting `init_context` on a thread and expecting automatic cleanup; with a custom context the allocators must be managed by hand <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/thread/thread.odin> | When `init_context` uses the default temp allocator, call `runtime.default_temp_allocator_destroy` from the thread procedure |
| Copied lock | Copying a `Mutex` or `RW_Mutex` after first use; waiters watch one address and a copy silently splits the wait set <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/sync/primitives.odin> | Share locks by pointer (`^Mutex`) and scope critical sections with `mutex_guard`, which unlocks at scope end |
| Two event loops on one thread | Calling the `nbio` acquire twice on the same thread, since running multiple loops there is meaningless <https://pkg.odin-lang.org/core/nbio/> | `acquire_thread_event_loop` once per thread with `defer release_thread_event_loop`, then drive it with `tick`, `run`, or `run_until` |
| Abandoned pool work | `pool_join` while tasks are still queued; user memory for waiting tasks is not freed on that path <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/thread/thread_pool.odin> | Stop submitting before shutdown, or use `thread.terminate` only with an exit plan for owned task memory |

## Sources

- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/thread/thread.odin - supports `create`, `start`, `join`, `destroy`, and the `init_context` allocator rule.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/thread/thread_pool.odin - supports pool address stability, `pool_start`, `pool_join`, and waiting-task memory behavior.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/sync/primitives.odin - supports the no-copy lock rule and `mutex_guard` scope behavior.
- https://pkg.odin-lang.org/core/sync/chan/ - supports `Chan` message passing between threads.
- https://pkg.odin-lang.org/core/nbio/ - supports the one-loop-per-thread rule and acquire and release calls.
