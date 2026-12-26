# Axum concurrency
Grounded on 2026-12-12.

Axum runs each handler as a tokio task. A task must yield at `.await` points so other tasks can run. Shared `State` is cloned for every request.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Blocking the executor | Calling a blocking syscall, `std::thread::sleep`, or heavy compute directly in a handler | Move it to `task::spawn_blocking`, or `task::block_in_place` on the multi-threaded runtime | <https://docs.rs/tokio/latest/tokio/task/index.html> |
| Std mutex guard held across `.await` | Holding a `std::sync::Mutex` guard across `.await` | Drop the guard before awaiting, or use `tokio::sync::Mutex` when the lock must be held across `.await` | <https://docs.rs/axum/latest/axum/extract/struct.State.html> |
| Expensive state clones per request | Storing a large struct directly in `State` | Wrap shared state in `Arc` so each per-request clone is cheap | <https://docs.rs/axum/latest/axum/index.html> |
| Lost background work on shutdown | Fire-and-forget `tokio::spawn` with no handle | Track tasks in a `JoinSet` and abort or await them during shutdown; `abort` takes effect at the next `.await` | <https://docs.rs/tokio/latest/tokio/task/index.html> |
| In-flight requests cut off by deploys | Serving without a shutdown signal | Serve with `with_graceful_shutdown` so handlers drain; bound the drain with the timeout layer in `security.md` | <https://raw.githubusercontent.com/tokio-rs/axum/main/examples/graceful-shutdown/src/main.rs> |
| Unbounded blocking pool growth | `spawn_blocking` for long-lived workers | Use `spawn_blocking` for short bounded work and `std::thread::spawn` for persistent workers | <https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html> |

Keep critical sections short: lock the mutex, copy out what the handler needs, and drop the guard before any `.await`.

```rust
use axum::extract::State;
use std::sync::{Arc, Mutex};

#[derive(Clone)]
struct AppState { counter: Arc<Mutex<u64>> }
async fn bump(State(state): State<AppState>) -> String {
    let n = {
        let mut guard = state.counter.lock().expect("counter poisoned");
        *guard += 1; *guard
    };
    format!("{n}")
}
```

## Sources

- Tasks, `spawn`, `abort`, `spawn_blocking`, and `block_in_place`: <https://docs.rs/tokio/latest/tokio/task/index.html>
- `spawn_blocking` limits and dedicated threads for long-lived work: <https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html>
- `std::sync::Mutex` across `.await` producing `!Send` futures in axum: <https://docs.rs/axum/latest/axum/extract/struct.State.html>
- Which mutex to use and when: <https://docs.rs/tokio/latest/tokio/sync/struct.Mutex.html>
- `State` cloned per request and `Arc` guidance: <https://docs.rs/axum/latest/axum/index.html>
- Graceful shutdown with `TimeoutLayer`: <https://raw.githubusercontent.com/tokio-rs/axum/main/examples/graceful-shutdown/src/main.rs>
