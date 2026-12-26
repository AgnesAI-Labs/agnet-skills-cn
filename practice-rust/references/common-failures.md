# Rust failure diagnosis
Grounded on 2026-12-12.

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `rx.recv()` blocks forever although work looks finished | A cloned `Sender` is still alive, so the channel is not disconnected; `recv` waits for a message that never comes | Drop every sender, or scope them so they fall out of scope before joining the receiver | After the fix the receive loop ends; the docs note the program does not complete while one sender is left <https://doc.rust-lang.org/std/sync/mpsc/index.html> |
| `sync_channel(0)` send never returns | A zero bound is a rendezvous channel: each send blocks until a receive takes the message | Never pair a rendezvous send and receive on the same thread; run the receiver concurrently or use a nonzero bound | The send completes once the peer receives <https://doc.rust-lang.org/std/sync/mpsc/index.html> |
| A sender thread panics just after the receiver is dropped | `send` returns `Err` once the receiving half is gone, and unwrapping it propagates the failure into the sender thread | Handle the `Err` from `send` by breaking out, or scope the receiver so it outlives every sender | Re-run with the receiver dropped early; senders exit cleanly instead of panicking <https://doc.rust-lang.org/std/sync/mpsc/index.html> |
| Shutdown or a test hangs inside a `spawn_blocking` task that was aborted | `abort` on a `spawn_blocking` task has no effect once it started, and shutdown waits indefinitely for started blocking tasks | Keep blocking tasks bounded, use `shutdown_timeout` to stop waiting, and prefer `thread::spawn` for long-lived background work | Shutdown completes within the timeout; long-lived workers move to dedicated threads <https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html> |
| `forge nextest run` exits with code 4 and runs nothing | The filter or package selection matched no tests. `--no-tests` defaults to `auto`, which defaults to fail, and fail means "Produce an error message and exit with code 4" (`NO_TESTS_RUN`) | Fix the filter or package flags; pass `--no-tests=warn` or `--no-tests=pass` only for runs that may select nothing, such as a feature powerset | `forge nextest list` with the same filter and package flags shows the tests it would run <https://nexte.st/docs/running/> <https://nexte.st/docs/listing/> |

```rust
use std::sync::mpsc;
use std::thread;

fn main() {
    let (tx, rx) = mpsc::sync_channel::<String>(64);
    let worker = thread::spawn(move || {
        for n in 0..3 {
            if tx.send(format!("job {n}")).is_err() {
                break;
            }
        }
    });
    while let Ok(msg) = rx.recv() {
        println!("{msg}");
    }
    worker.join().expect("worker thread does not panic");
}
```

## Sources

- `sync_channel` bounds and rendezvous, dropping the last sender, `RecvError` and sender-side `SendError`: https://doc.rust-lang.org/std/sync/mpsc/index.html
- `spawn_blocking` abort semantics, shutdown wait, `shutdown_timeout`, dedicated threads: https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html
- `--no-tests` actions and exit code 4, `forge nextest list`: https://nexte.st/docs/running/ and https://nexte.st/docs/listing/
