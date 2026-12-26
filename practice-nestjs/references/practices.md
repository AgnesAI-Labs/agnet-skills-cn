# NestJS practices

Grounded on 2026-12-12.

Use this file when the task reviews existing code or designs a public API. Picks, guards, validation, and lifecycle rules stay in `SKILL.md`.

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| Importing `CacheModule` in every feature module that caches | Register once with `isGlobal: true` in the root module, then inject `CACHE_MANAGER` where needed <https://docs.nestjs.com/data/caching.md> | Divergent TTL and store settings per module, and one more import to keep in sync |
| Mutating an object after `cacheManager.set` with the default in-memory store | Treat cached values as read-only, or copy a value before changing it: `get()` returns the same reference that was passed to `set()` <https://docs.nestjs.com/data/caching.md> | The mutation silently corrupts the cached entry for every later reader |
| One cache key for a per-user endpoint | Subclass `CacheInterceptor` and override `trackBy()` to include identity (for example the `Authorization` header) <https://docs.nestjs.com/data/caching.md> | One user receives another user's cached response |
| TTL set only at module level | Layer `@CacheTTL`: module default, then controller, then method, with the method winning; in WebSocket and microservice handlers `@CacheTTL` has no effect without `@CacheKey()` <https://docs.nestjs.com/data/caching.md> | A hot endpoint keeps a cold default TTL, or a socket handler caches nothing at all |
| Caching class instances and assuming methods survive | Map back to domain types after `get()`: Keyv stores serialize to JSON, so instances come back as plain objects and `Date` values come back as strings <https://docs.nestjs.com/data/caching.md> | `instance.method()` throws on a cache hit while working on a miss |

## Sources

- https://docs.nestjs.com/data/caching.md supports `isGlobal`, the shared-reference warning, `trackBy`, the `@CacheKey` and `@CacheTTL` layering rules, the WebSocket and microservice key requirement, and the Keyv serialization warning.
