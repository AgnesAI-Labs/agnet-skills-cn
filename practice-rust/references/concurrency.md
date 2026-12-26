# Rust concurrency
Grounded on 2026-12-12.

Tokio drives async tasks on a multi-thread worker pool. A blocking call on a worker stalls every task scheduled on it. Tasks communicate through channels; blocking work moves to the blocking pool.

| Unsafe form | Safe form | Detector |
|---|---|---|
| A blocking call such as `std::thread::sleep` or heavy compute inside an `async fn` | Move it into `tokio::task::spawn_blocking`, which runs the closure on a thread dedicated to blocking operations | Workers parked in blocking calls under load; the docs call out that blocking starves the executor <https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html> |
| `std::sync::mpsc::SyncSender::send` or `Receiver::recv` on a bounded channel inside an async task | Use a `tokio::sync::mpsc` channel in async code, or call its `blocking_send` and `blocking_recv` from inside `spawn_blocking`; keep `std::sync::mpsc` `send` and `recv` on blocking threads | `blocking_send` and `blocking_recv` are `tokio::sync::mpsc` methods for non-async code; blocking still starves the executor <https://docs.rs/tokio/latest/tokio/sync/mpsc/index.html> <https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html> |
| `std::sync::mpsc::channel()` between a fast producer and a slow consumer | `sync_channel(n)` with a sized bound, handling backpressure instead of buffering forever | The unbounded `channel` never applies backpressure and sends never block, so memory grows without bound <https://doc.rust-lang.org/std/sync/mpsc/index.html> |
| `tokio::sync::mpsc::unbounded_channel` between a fast producer and a slow consumer | `tokio::sync::mpsc::channel(n)` with a sized bound; `.send().await` waits when the buffer fills instead of buffering forever | An unbounded channel has infinite capacity and `send` always completes immediately, so memory grows without bound <https://docs.rs/tokio/latest/tokio/sync/mpsc/index.html> |
| Holding a `std::sync::Mutex` guard across an `.await` | Shorten the critical section: compute under the lock, drop the guard at the end of a block, then await | `tokio::spawn` rejects the task with `error: future cannot be sent between threads safely` and ``note: future is not `Send` as this value is used across an await``, because `std::sync::MutexGuard` is not `Send`; the compiler judges this by scope, so the guard must leave its block before the await <https://tokio.rs/tokio/tutorial/shared-state> |
| Two threads that each lock the same two mutexes in opposite orders | Take every pair of locks in one fixed order, or hold one lock at a time | The Rust Book: deadlocks "occur when an operation needs to lock two resources and two threads have each acquired one of the locks, causing them to wait for each other forever" <https://doc.rust-lang.org/book/ch16-03-shared-state.html> |
| `tx.send(value).await` as a branch of `tokio::select!` | Make `tx.reserve()` the `select!` branch, then call `permit.send(value)` in its handler | If another branch completes first, "the message is dropped and will be lost"; the docs say to use `reserve` and the returned `Permit` <https://docs.rs/tokio/latest/tokio/sync/mpsc/struct.Sender.html#method.send> |

```rust
let summary = tokio::task::spawn_blocking(move || {
    compress(report)
})
.await
.expect("blocking task runs");
```

```rust
let result = {
    let guard = state.lock().expect("state lock is not poisoned");
    guard.snapshot()
};
store.put(result).await;
```

## Shared references

Cross-language concurrency structure (sharding, bounded queues versus lock-free designs, false sharing, structured concurrency) lives in `optimize-extremely/references/concurrency-design.md`; use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. Atomic ordering proofs route to `memory-model`. This file keeps the Rust and Tokio APIs.

## Sources

- Blocking starving the executor, `spawn_blocking` semantics, `blocking_send` and `blocking_recv`: https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html
- Bounded and unbounded `tokio::sync::mpsc` channels, backpressure: https://docs.rs/tokio/latest/tokio/sync/mpsc/index.html
- Unbounded `channel`, bounded `sync_channel`, blocking send and receive: https://doc.rust-lang.org/std/sync/mpsc/index.html
- `MutexGuard` held across `.await`, the compiler error text, scoping the guard: https://tokio.rs/tokio/tutorial/shared-state
- Lock-order deadlocks: https://doc.rust-lang.org/book/ch16-03-shared-state.html
- `Sender::send` cancellation in `select!`, `reserve` and `Permit`: https://docs.rs/tokio/latest/tokio/sync/mpsc/struct.Sender.html
- `Send` and `Sync` rules, `Arc` sharing: pointers-and-thread-safety.md in this skill
