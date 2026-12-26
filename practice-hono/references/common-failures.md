# Hono common failures

Grounded on 2026-12-12.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| ``Context is not finalized. Did you forget to return a Response object or `await next()`?`` | a handler or middleware fell through without returning a `Response` and without calling `await next()` <https://raw.githubusercontent.com/honojs/hono/main/src/hono-base.ts> | return a response from every handler; in middleware either return a response or `await next()` | `timeout 30 pnpm exec hono request /path src/app.ts` returns 200 |
| `Can not add a route since the matcher is already built.` | routes were registered after the first request dispatched, which builds the matchers <https://raw.githubusercontent.com/honojs/hono/main/src/router.ts> | register all routes at startup before the first `app.fetch` or `app.request` | `timeout 30 pnpm exec hono routes src/app.ts` lists the route |
| `Context is not available` thrown from `getContext()` | the helper runs outside a request, `contextStorage()` is not mounted, or Workers lacks the `nodejs_compat` or `nodejs_als` flag, which `AsyncLocalStorage` needs <https://raw.githubusercontent.com/honojs/hono/main/src/middleware/context-storage/index.ts> <https://hono.dev/docs/middleware/builtin/context-storage> | mount `contextStorage()` before use, and call `tryGetContext()` with an `undefined` check in optional helpers | the failing `hono request` case passes |
| worker error `1101` with `The script will never generate a response` | the runtime finds no pending events and no response, for example when a server `WebSocket` is never closed after the client's `close` event <https://developers.cloudflare.com/workers/observability/errors/> | settle the promise; close the server socket on the close event | the test returns a response and no `1101` appears |
| conditional request with `If-None-Match` returns `200` with the full body | `cache()` is registered without `etag()` before it, so a hit returns the stored response as is <https://hono.dev/docs/middleware/builtin/cache> | register `app.use(etag())` before `cache()` | repeat with `If-None-Match`, expect `304` |
| `caches.delete()` with the original URL does not purge a `QUERY` route | `QUERY` entries are stored under an internal key of the form `/.hono/cache?__hono_cache_key=...` <https://hono.dev/docs/middleware/builtin/cache> | purge with the internal key form | the next `GET` misses the cache |

## Sources

- `https://raw.githubusercontent.com/honojs/hono/main/src/hono-base.ts` supports the finalization error text.
- `https://raw.githubusercontent.com/honojs/hono/main/src/router.ts` supports the matcher built error text.
- `https://raw.githubusercontent.com/honojs/hono/main/src/middleware/context-storage/index.ts` supports the `getContext` throw and `tryGetContext`.
- `https://hono.dev/docs/middleware/builtin/context-storage` supports the `nodejs_compat` and `nodejs_als` flags.
- `https://developers.cloudflare.com/workers/observability/errors/` supports the `1101` causes.
- `https://hono.dev/docs/middleware/builtin/cache` supports the `etag` ordering and the internal cache key form.
