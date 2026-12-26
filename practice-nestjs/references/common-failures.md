# NestJS build, test, and run failures

Grounded on 2026-12-12.

Use this file when a build, test, or run fails and the cause is not yet known. Each row gives the exact symptom, the cause, the fix, and how to confirm. Guard, pipe, and lifecycle rules stay in `SKILL.md`.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| Every injected provider is `undefined`, but only when run under `tsx` | `tsx` emits no decorator metadata, so type-injected providers resolve to nothing <https://docs.nestjs.com/llms.txt> | Run through the Nest CLI (or compiled output), never bare `tsx` | The same entrypoint works under `npm run start:dev` |
| `.overrideModule(CatsModule).useModule(X)` changes nothing for a dynamic module | Modules match by reference; calling the factory again makes a different object and the override silently has no effect <https://docs.nestjs.com/fundamentals/testing.md> | Pass the same object used in imports (for example a shared `dynamicCatsModule` const) | The test double takes effect in the next run |
| `HttpAdapterHost.httpAdapter` is `undefined` in a test | `compile()` builds no HTTP adapter or server | Build the app with `createNestApplication()` and `await app.init()`; the adapter setup is in `testing.md` <https://docs.nestjs.com/fundamentals/testing.md> | The host resolves the adapter after `init()` |
| `CacheInterceptor` caches nothing on a route | Only `GET` endpoints are cached, and handlers that inject the native response (`@Res()`) bypass the interceptor <https://docs.nestjs.com/data/caching.md> | Keep the interceptor off such routes, or drop `@Res()` so the handler returns through the framework | A second identical `GET` hits the cache in a test |
| Cross-origin `PUT`, `PATCH`, or `DELETE` fails preflight on Fastify while working on Express | The Fastify CORS package answers only safelisted methods by default, while the Express package answers the wider set <https://docs.nestjs.com/security/cors.md> | Set `methods: ['GET', 'HEAD', 'PUT', 'PATCH', 'POST', 'DELETE']` explicitly in `enableCors()` | The preflight response advertises the method |
| A route-level Multer limit does not lift the module limit | Since v12.0.4 the two `limits` objects merge key by key, and since v12.5 an `undefined` or `null` route value keeps the module value <https://docs.nestjs.com/http/file-upload.md> | Set the route value to `Infinity` to lift one limit | The oversized upload passes the route in a test |
| GraphQL responses are cached per field or not at all | Interceptors run separately for each field resolver, so `CacheModule` does not work properly there <https://docs.nestjs.com/data/caching.md> | Do not rely on `CacheModule` for GraphQL responses | Field resolvers execute once per request in a test |

## Sources

- https://docs.nestjs.com/llms.txt supports the `tsx` metadata warning.
- https://docs.nestjs.com/fundamentals/testing.md supports the dynamic-module reference match, the `compile()` adapter caveat, and the adapter-specific application setup.
- https://docs.nestjs.com/data/caching.md supports the `GET`-only rule, the `@Res()` bypass, and the GraphQL warning.
- https://docs.nestjs.com/security/cors.md supports the Fastify and Express method defaults.
- https://docs.nestjs.com/http/file-upload.md supports the v12.0.4 merge and v12.5 `undefined` rules.
