# TypeScript concurrency

Grounded on 2026-12-12.

Node.js 26 runs one event loop: async work stays non-blocking, and CPU-bound work moves to `node:worker_threads`. An unawaited promise fails silently.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| A promise created and never awaited | `someAsync()` with no `await`, return, or `.catch` | `await` it, return it, or attach a rejection handler; use `using` for scoped cleanup | `oxlint` `typescript/no-floating-promises` and `typescript/no-misused-promises` <https://oxc.rs/docs/guide/usage/linter/type-aware> |
| A `using` resource disposed too early | `using` on a value returned or consumed after the block exits | Keep consuming reads inside the `using` block; use `await using` for async disposal | Resource closes at block exit before the caller uses it |
| CPU-bound work on the event loop | A large synchronous transform inline in a request handler | Offload to a pool of `node:worker_threads`, which run JavaScript in parallel threads | Event-loop latency spikes under load <https://nodejs.org/api/worker_threads.html> |
| Spawning a `Worker` per request | `new Worker(...)` created on every incoming call | Reuse a bounded pool of `Worker` threads and propagate async context with `AsyncResource` | Worker creation overhead exceeds compute savings <https://nodejs.org/api/worker_threads.html> |
| Synchronous core APIs in a server handler | `fs.*Sync`, `crypto.pbkdf2Sync`, `crypto.randomFillSync`, `zlib.deflateSync`, `child_process.execSync` in request paths | Use async equivalents (`node:fs/promises`, async `crypto`, async `zlib`, async `execFile`) | Concurrent requests stall while one request runs the sync call <https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop> |
| ReDoS or unbounded `JSON.parse` blocking the event loop | Backtracking regexes (nested quantifiers like `(a+)*` or backreferences) or huge untrusted JSON payloads parsed inline | Bound input sizes, use `indexOf` for literal matches instead of complex regexes, and stream or offload large JSON | CPU spikes to 100% on mismatched input or large payloads <https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop> |
| Starving the libuv worker pool with long tasks | Unpartitioned full-file reads or large single-shot crypto tasks mixed with short requests | Partition long work into chunks (for example `fs.createReadStream`) so other tasks interleave on the worker pool | Tail latency climbs for unrelated filesystem and DNS calls <https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop> |

## Sources

- https://oxc.rs/docs/guide/usage/linter/type-aware (`typescript/no-floating-promises` and `typescript/no-misused-promises`)
- https://nodejs.org/api/worker_threads.html (parallel JS threads, worker pools over per-call `new Worker`, and `AsyncResource` tracking)
- https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop (synchronous core APIs to avoid in servers, ReDoS, JSON DoS, and worker-pool task partitioning)
