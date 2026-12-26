# Hono concurrency

Grounded on 2026-12-12.

Hono handlers are async functions on one event loop per isolate or process; requests interleave at each await and share module scope. There is no per request thread; parallelism comes from nonblocking I/O across many requests. Work that must survive the response belongs to the runtime through `c.executionCtx.waitUntil()`, and open streams must watch for abort.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| lost background work on Workers | fire and forget `fetch()` or `KV.put()` without await or `waitUntil` | `c.executionCtx.waitUntil(promise)`; `await` the work when the response depends on it, and use a queue past the 30 second `waitUntil` limit <https://developers.cloudflare.com/workers/runtime-apis/context/> | assert side effects only after `waitOnExecutionContext(ctx)` in tests <https://developers.cloudflare.com/workers/testing/vitest-integration/test-apis/> |
| `TypeError: Illegal invocation: function called with incorrect this reference` on the context | `const { waitUntil } = c.executionCtx; waitUntil(p)`, which drops the method's `this` <https://developers.cloudflare.com/workers/observability/errors/> | call the method on its object: `c.executionCtx.waitUntil(p)` <https://developers.cloudflare.com/workers/observability/errors/> | the failing test passes |
| empty cache on Deno | `cache()` with defaults on Deno | pass `wait: true`, which Deno requires before `cache.put` resolves <https://hono.dev/docs/middleware/builtin/cache> | the second identical `GET` hits the cache |
| broken WebSocket upgrade | header middleware such as `cors()` on an `upgradeWebSocket()` route | keep header mutating middleware off WebSocket routes <https://hono.dev/docs/helpers/websocket> | `hono request` to the route shows no immutable headers error |
| writes after the client left | an SSE loop that never checks cancellation | loop on `!stream.aborted` or a flag set in `stream.onAbort()`, and clear timers there <https://hono.dev/docs/helpers/streaming> | disconnect the client in a test and assert the loop stops |

## Sources

- `https://developers.cloudflare.com/workers/runtime-apis/context/` supports the `waitUntil` 30 second limit and queue guidance.
- `https://developers.cloudflare.com/workers/testing/vitest-integration/test-apis/` supports the test helper claims.
- `https://developers.cloudflare.com/workers/observability/errors/` supports the illegal invocation message and the destructuring example.
- `https://hono.dev/docs/middleware/builtin/cache` supports the Deno `wait` claim.
- `https://hono.dev/docs/helpers/websocket` supports the middleware warning.
- `https://hono.dev/docs/helpers/streaming` supports the abort flag and error callback claims.
