---
name: "practice-hono"
name_zh: "《Hono》开发实践"
description: "Use when writing, reviewing, or refactoring Hono web applications, routes, middleware, validation, streaming, RPC clients, or tests. Not for general TypeScript type design outside Hono or frontend component frameworks."
description_zh: "适用于编写、审查或重构 Hono Web 应用、路由、中间件、校验、流式响应、RPC 客户端或测试。不适用于 Hono 之外的通用 TypeScript 类型设计或前端组件框架。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "hono"
  - "development"
examples:
  - "Use practice hono for this task"
  - "Help me apply practice hono to my current project"
examples_zh:
  - "使用《Hono》开发实践处理此任务"
  - "帮助我将《Hono》开发实践应用到当前项目中"
---

# Hono practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This framework skill changes how you write Hono v5 routes, middleware, validators, streaming endpoints, RPC clients, and tests.

## Before you write

Language tooling (package manager, formatter, linter, type checker, test runner) follows the project's language setup, as `practice-typescript` says. Read `package.json`, the lockfile, the runtime config (`wrangler.jsonc`, `cloudflare.config.ts`, or `vite.config.ts`), and `AGENTS.md` first. The project's pinned `hono` major, runtime, and scripts win; never raise a pin unasked.

For a new project, keep the app in `src/app.ts`, exporting the app and `export type AppType = typeof app`, and bind the runtime adapter in `src/index.ts`. Then `vitest` and `@hono/cli` load `src/app.ts` without opening a port.

Grounded on 2026-12-22 against hono 5.0.5. For new code, use 5.0.5 or later, or 4.13.28 or later on v4: older releases leave a streaming `GET` handler running after each `HEAD` request (GHSA-mw99-gmf7-9h45, high). If an existing project pins an older release, report the advisory and raise the pin only when asked.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Request validation | `sValidator()` from `@hono/standard-validator` | `@hono/zod-validator`, `@hono/valibot-validator`, hand-written `hono/validator` | first-party Standard Schema middleware types `c.req.valid()` and `hc` |
| Error channel | explicit `c.json(body, status)` for expected failures; `HTTPException` with `app.onError()` for the rest | raw `throw new Error()`, bare `c.notFound()` | explicit statuses keep every `hc` branch typed |
| Route tests | `app.request()` or `testClient(app)` from `hono/testing` | live dev servers | runs the middleware chain in process without binding a port |
| Local inspection | `@hono/cli` (`hono routes`, `hono request`, `hono batch`) | a background dev server plus `curl` | loads the app in process and prints JSON; its Node.js floor is in `references/versions-and-sources.md` |
| Router | default `SmartRouter` | `hono/quick`, `hono/tiny` | `hono/quick` (LinearRouter) only for one-shot per-request environments; `hono/tiny` (PatternRouter) only under a bundle budget below 15 KB |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Chain every route onto one expression, and export its type as `AppType`. Discarding an intermediate return drops routes from `hc<AppType>` and `testClient(app)`:

```ts
import { Hono } from 'hono'
import { sValidator } from '@hono/standard-validator'
import * as v from 'valibot'
const books = new Hono().post(
  '/',
  sValidator('json', v.object({ title: v.pipe(v.string(), v.minLength(1)) })),
  (c) => c.json({ title: c.req.valid('json').title }, 201)
)
const app = new Hono().route('/books', books)
export type AppType = typeof app
```

Each row gives the stale or wrong form, the current form, and the version where it changed. `Always` marks a rule with no version.

| Stale or wrong form | Current form | Since |
|---|---|---|
| `hono/bun`, `hono/cloudflare-workers`, `hono/deno`, `hono/aws-lambda`, `hono/vercel`, `hono/netlify`, `hono/lambda-edge`, `hono/service-worker` (adapter subpaths), or `hono/cloudflare-pages` | `@hono/<runtime>` packages; `env()` and `getRuntimeKey()` stay in `hono/adapter`; `hono/cloudflare-pages` has no replacement, so deploy on Workers with static assets | 5.0.0 |
| Node.js older than the floor in `references/versions-and-sources.md`, or CommonJS with legacy resolution | Node.js at the floor in `references/versions-and-sources.md` or later, and ESM; subpath imports such as `hono/cookie` fail on legacy resolution | 5.0.0 |
| `app.mount('/sub', handler)` | `app.all('/sub/*', mount(handler))` from `hono/mount` | 5.0.0 |
| `app.fire()` | `fire(app)` from `@hono/service-worker` | 5.0.0 |
| `c.req.routePath`, `c.req.matchedRoutes` | `routePath(c)`, `matchedRoutes(c)` from `hono/route`; the old properties return `undefined` | 5.0.0 |
| `createMiddleware()`, `factory.createHandlers()` | `defineMiddleware()` from `hono/handler`, `factory.defineMiddleware()`; `factory.defineHandler()` replaces `createHandlers()` but is Experimental, so use chained handlers in production | 5.0.0 |
| `@hono/node-ws` | `upgradeWebSocket` and `serve({ fetch, websocket: { server: wss } })` from `@hono/node-server`, with `ws` | `@hono/node-server` 2.x |
| a shutdown with no handle on the Node.js server | `@hono/node-server`'s `serve()` returns the underlying `node:http` or `node:http2` server, so a shutdown can call its `close()`; the signal wiring itself belongs to `nodejs-service-foundations` | `@hono/node-server` 2.x |
| `c.jsonT()`, `c.stream()`, `c.streamText()`, `c.req.cookie()`, `app.showRoutes()`, `app.routerName`, `app.head()`, `hono/nextjs` | `c.json()`, `stream()` and `streamText()` from `hono/streaming`, `getCookie()` from `hono/cookie`, `showRoutes()` and `getRouterName()` from `hono/dev`, `app.get()`, `@hono/vercel` | 4.0.0 |
| `await c.req.json()` typed as `any` | `Promise<unknown>`; validate with `sValidator('json', schema)` and read `c.req.valid('json')` | 5.0.0 |
| unkeyed `c.req.query()` or `c.req.queries()` entries typed as `string` | `string \| undefined`; validate or narrow before use | 5.0.0 |
| `c.json(undefined)` (or a function or symbol) | `c.body(null, 204)` or a JSON-serializable value; the old form throws `TypeError` | 5.0.0 |
| `sValidator('header', ...)` or `c.req.header('Idempotency-Key')` | lowercase keys, such as `'idempotency-key'`; Hono lowercases header keys | Always |
| a JSON or form validator on a request with no matching `Content-Type` | the validator skips parsing and passes `{}`; send `Content-Type: application/json` in clients and tests | Always |
| repeated `c.req.json()` assumed to re-read the body | one cached body; `cloneRawRequest()` drops `Content-Length` when rebuilt from changed text | 5.0.0 |
| grouped field errors built by hand | `flattenErrors(result.error)` inside an `sValidator` hook | Always |
| child routes added after `parent.route('/x', child)` | define every child route first; `route()` copies the child's current route table | Always |
| `app.route('/books/*', books)` | `app.route('/books', books)`; `*` matches one extra segment | Always |
| `interface Bindings` in an `Env` generic | `type Bindings = { ... }` with `new Hono<{ Bindings: Bindings; Variables: Variables }>()`; an `interface` lacks the index signature `Env` needs | 3.0.0 |
| `c.notFound()` in an RPC route | `c.json({ error: 'not found' }, 404)`, or augment `NotFoundResponse` in `declare module 'hono'`; the bare call collapses `hc` output to `unknown` | Always |
| `hc` expected to type global `onError()` responses | wrap the type with `ApplyGlobalResponse<typeof app, { 500: { json: { error: string } } }>` from `hono/client` | Always |
| a `.then()` chain returned from a handler | an `async` handler that awaits and returns `c.json(...)`; `.then()` chains collapse `hc` output to `unknown` | Always |
| `hc<AppType>('/')` followed by `$url()` | an absolute URL such as `http://localhost:8787/`, or call `$path()`; a relative URL throws `TypeError` | Always |
| numbers passed to `hc` `param` or `query` | strings; coerce in the server schema | Always |
| `hc` `param` values containing slashes | `encodeURIComponent` the value, or match with `:id{.+}`; `hc` does not encode `param` values | Always |
| slow IDE or `Type instantiation is excessively deep` in a monorepo | identical `hono` versions on client and server, TypeScript project references, and one precompiled `hcWithType` export | Always |
| `/:id{^[0-9]+$}`, `/:id{[0-9]+}.json`, `/files/*/:name?`, `/x*y` | `/:id{[0-9]+}`; no `^` or `$`; no literal suffix after a regex parameter; `*` is a wildcard only at the end of a segment, so `/x*y` is a literal path; no optional param after a wildcard. `LinearRouter`, `RegExpRouter`, and `PatternRouter` throw `UnsupportedPathError` for the forms they reject, and the default `SmartRouter` falls back to `TrieRouter` | 5.0.0 and 5.0.1 |
| `app.head('/items', ...)` | `app.get('/items', ...)`; check `c.req.method === 'HEAD'` in middleware to skip body work; Hono converts `HEAD` to `GET`, so `app.head()` never fires | Always |
| `defineHandler()` in production | keep `sValidator()` with chained handlers until the Experimental badge goes (the badge is set in 5.0.1) (unconfirmed on 2026-12-12). `c.status(201)` before a plain object does not reach `hc` types; return `c.json(value, 201)` | 5.0.0 |
| `try { await next() } catch` in middleware | `await next()` never throws; errors go to `app.onError()` | Always |
| non-`Error` throws from handlers | wrapped in an `Error` whose `err.cause` holds the original value | 5.0.0 |
| `app.onError()` expected to catch sub-app errors | a sub-app's `onError()` takes precedence over the parent's; `app.notFound()` runs only on the top-level app | Always |
| `HTTPException.getResponse()` expected to keep headers set on `Context` | copy the headers onto a new `Response` | Always |
| `c.env` or bindings read at module load on Workers | read `c.env` inside a middleware wrapper, so each request gets its own bindings | Always |
| `serveStatic` with a relative `root` on Node.js | `root` resolves from `process.cwd()`; anchor it with `fileURLToPath(new URL('./', import.meta.url))` | Always |
| protected files under a `serveStatic` root guarded only by `app.use('/admin/*', auth)` | keep protected files outside static roots, or guard every path `serveStatic` handles; case-insensitive filesystems (macOS, Windows 8.3 names) reach `/ADMIN/...` past a case-sensitive route match | Always |
| `cors()` with the default origin and `credentials: true` | restrict `origin` when `credentials` is true; under Vite, set `server: { cors: false }` | Always |
| `secureHeaders()` overwriting stricter per-handler headers | pass `{ overwrite: false }`; mount it before `poweredBy()`; use `NONCE` and `SecureHeadersVariables` for per-request CSP nonces | Always |
| `csrf()` with a dynamic `origin` regex that prefix-matches | anchor the regex with `$` | Always |
| `jwt()` without `alg`, `verification.iss`, or `verification.aud` | set all three; `jwt()` requires `alg`, and it does not check `iss` or `aud` by default (`exp`, `nbf`, and `iat` default on) | Always |
| `basicAuth()` with a missing username or password | throws at setup since 4.13.22; assert the environment variables exist first | 4.13.22 |
| `bodyLimit()` on Bun | raise `maxRequestBodySize` in `Bun.serve` above its 128 MiB default if the route needs it; otherwise Bun returns `413` before Hono runs | Always |
| a stream callback without the third-argument error callback | pass `(err, stream) => ...`, sync or async since 4.13.22; errors thrown inside the callback never reach `app.onError()` | Always |
| `timeout()` middleware on a stream | `setTimeout(() => stream.close(), ms)`, cleared inside `stream.onAbort()` | Always |
| Workers buffering streamed chunks | `c.header('Content-Encoding', 'Identity')` | Always |
| `getSignedCookie()` on a cookie signed by v4 | re-issue the cookie on upgrade; verification returns `false` because v5 signs the cookie name with the value | 5.0.0 |
| `setCookie()` with `__Secure-` lacking `secure`, `__Host-` lacking `secure` or `path: '/'` or with a `domain`, or `maxAge` or `expires` beyond 400 days | the call throws; set the attributes the prefix requires and keep the lifetime under 400 days | Always |
| `if (!val)` used to tell a bad signature from a missing cookie | `getSignedCookie()` returns `false` for a bad signature and `undefined` for a missing or unsigned cookie; the `!` test treats both alike | Always |
| mutating a module-level JSX signal on the server | never; requests share the signal, and v5 ignores server writes to shared signals | 5.0.0 |
| JSX attributes used as strings directly | narrow first (`typeof props.href === 'string'`); v5 types attributes as `T \| SignalLike<T>` | 5.0.0 |
| `timingSafeEqual(bufA, bufB)`, `bearerAuth({ invalidTokenMessage })`, `toSSG(app, fs, { beforeRequestHook })`, `getColorEnabledAsync()` | `timingSafeEqual(a, b)` with strings; `bearerAuth({ invalidToken: { message } })`; `toSSG(app, fs, { plugins: [{ beforeRequestHook }, defaultPlugin()] })`, since `defaultPlugin()` is skipped once `plugins` is set; `getColorEnabled(c.env)` | 5.0.0 |
| `hono` and its middleware imported from different registries under Deno | one registry for all of them (`npm:` or `jsr:`) in `deno.json`, so TypeScript sees one copy of the `Hono` types | Always |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Smoke-check the routes you changed without a server, each under a timeout:

```
timeout 30 pnpm exec hono routes src/app.ts
timeout 30 pnpm exec hono request /books src/app.ts
```

Each `@hono/cli` command prints `{ "ok": true, "data": ... }` on exit 0, except `snapshot`, which prints batch JSONL lines; check `ok` in the output, not only the exit code.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task needs release dates, version floors, runtime package versions, or the advisories behind a pin |
