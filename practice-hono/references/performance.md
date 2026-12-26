# Hono performance

Grounded on 2026-12-12.

## How to measure

- Micro benchmark routing and handlers with `hono benchmark`, which calls `app.request()` in a fresh process with no HTTP stack or network. Compare runs with `--duration` (milliseconds per route, default 500) and `--warmup`, and pin one path with `-P`. <https://hono.dev/docs/agents/cli>
- Attribute server time per request with the `timing()` middleware and `setMetric()`, `startTime()`, `endTime()`, or `wrapTime()` from `hono/timing`. On Workers the timer metrics may not be accurate, since timers only show the time of last I/O. <https://hono.dev/docs/middleware/builtin/timing>
- Confirm end to end with `hono request --trace`, which shows the matched middleware and handler. <https://hono.dev/docs/agents/cli>

| Change | When it helps | How to measure it |
|---|---|---|
| drop `compress()` on Workers and Deno Deploy | the platform already compresses, so the middleware adds work for no bytes saved; elsewhere keep the default `1024` byte threshold and let `gzip` win unless a route needs `deflate` <https://hono.dev/docs/middleware/builtin/compress> | compare response bytes and `hono benchmark` before and after |
| tune `cache()` with `cacheControl` and `cacheableStatusCodes` | repeated `GET` routes serve from the cache; the default only caches `200` and `QUERY` bodies above `65536` bytes bypass it <https://hono.dev/docs/middleware/builtin/cache> | request the same URL twice and compare handler time via `Server-Timing` |

## Sources

- `https://hono.dev/docs/agents/cli` supports the benchmark flags and trace claims.
- `https://hono.dev/docs/middleware/builtin/timing` supports the metrics claims and the Workers caveat.
- `https://hono.dev/docs/middleware/builtin/compress` supports the threshold and platform claims.
- `https://hono.dev/docs/middleware/builtin/etag` supports the `304` behavior.
- `https://hono.dev/docs/middleware/builtin/cache` supports the status codes and body size defaults.
