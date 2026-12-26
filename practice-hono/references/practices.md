# Hono practices

Grounded on 2026-12-12.

Load this file when the task reviews existing code or designs a public API. Everyday handler edits follow `SKILL.md`; the rows below shape module structure and shared types.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| repeat `Hono<{ Bindings: B; Variables: V }>` on every app and middleware | declare `Env` once with `createFactory<Env>()`, then build with `factory.createApp()` and `factory.defineMiddleware()` | copies drift and `c.get()` types lie in files that missed an update <https://hono.dev/docs/helpers/factory> |
| augment `ContextVariableMap` for a variable set by one middleware | type the variable through the app `Variables` generic or the factory, so it only exists where the middleware runs | `c.get()` reads as `string` in handlers where the middleware never ran, hiding `undefined` at runtime <https://hono.dev/docs/api/context> |
| guard routes with `app.use('/api/*', auth)` and carve out public paths | attach route scoped middleware next to the handler as handler arguments; keep `app.use()` for cross cutting middleware | a public route added later inherits auth it should not have, or a private one misses it <https://hono.dev/docs/guides/best-practices> |
| nest access checks with `if` statements inside handlers | compose rules with `some()`, `every()`, and `except()` from `hono/combine` | checks differ between routes and one handler ships without its check <https://hono.dev/docs/middleware/builtin/combine> |
| keep every route and catch all in one file | split one file per resource exporting a `Hono` instance, mount with `app.route('/books', books)`, and register fallbacks last | an early wildcard swallows routes registered after it and the 404 only shows in production <https://hono.dev/docs/api/routing> |
| register both `/hello` and `/hello/` variants to be safe | decide `strict` once: `new Hono({ strict: false })` treats both alike, the default `true` keeps them distinct | one copy rots while the other serves, or the trailing slash form 404s <https://hono.dev/docs/api/hono> |

```ts
import { createFactory } from 'hono/factory'
import type { Context } from 'hono'

type Env = { Bindings: Record<string, string>; Variables: { user: string } }
declare function getUser(c: Context<Env>): Promise<string>

const factory = createFactory<Env>()
const app = factory.createApp()
const requireUser = factory.defineMiddleware(async (c, next) => {
  c.set('user', await getUser(c))
  await next()
})
```

## Sources

- `https://hono.dev/docs/helpers/factory` supports the factory row and the code sample.
- `https://hono.dev/docs/api/context` supports the `ContextVariableMap` warning.
- `https://hono.dev/docs/guides/best-practices` supports per handler middleware and one file per resource.
- `https://hono.dev/docs/middleware/builtin/combine` supports the `some`, `every`, `except` row.
- `https://hono.dev/docs/api/routing` supports registration order and grouping order.
- `https://hono.dev/docs/api/hono` supports the `strict` option.
