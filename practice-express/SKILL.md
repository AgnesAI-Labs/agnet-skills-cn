---
name: "practice-express"
name_zh: "《Express》开发实践"
description: "Use when writing, reviewing, or refactoring Express code on Node.js. Not for Hono, NestJS, or plain Node scripts."
description_zh: "适用于在 Node.js 上编写、审查或重构 Express 代码。不适用于 Hono、NestJS 或普通 Node 脚本。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "express"
  - "development"
examples:
  - "Use practice express for this task"
  - "Help me apply practice express to my current project"
examples_zh:
  - "使用《Express》开发实践处理此任务"
  - "帮助我将《Express》开发实践应用到当前项目中"
---

# Express practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This framework skill changes how you write Express 5 routes, middleware, and error handling.

## Before you write

Language tooling (package manager, formatter, linter, type checker, test runner) follows the project's language setup, as `practice-typescript` says. Read the pinned `express` version in `package.json` and the route layout first. The project pin wins; never raise it unasked.

Grounded on 2026-12-12 against Express 5.3.0.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| HTTP tests | `supertest` on the exported `app` | calling handlers by hand | drives the full middleware chain in process, with no listening port |
| Error channel | `http-errors` | plain `Error` strings | a status code on the error maps to `res` in one place |
| Security headers | `helmet` | hand-set headers | tested defaults for each header value |
| CORS | `cors` | manual `Access-Control-*` headers | origin allowlist in one middleware |
| Rate limiting | `express-rate-limit` | ad hoc counters | validates `trust proxy`; set `standardHeaders: 'draft-8'` for `RateLimit` headers |
| Request logging | `pino-http` | `morgan` | async JSON logs keep the event loop free |
| Sessions | `express-session` with a real store | `cookie-session` | `cookie-session` data stays visible to the client and under about 4093 bytes per domain; the default memory store is not for production |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Each row gives the stale or wrong form, the current form, and the version where it changed. `Always` marks a rule with no version.

| Stale or wrong form | Current form | Since |
|---|---|---|
| `app.del(path, fn)` | `app.delete(path, fn)` | 5.0.0 |
| `app.param(fn)` | `app.param(name, fn)` | 5.0.0 |
| `req.param(name)` | `req.params`, `req.body`, or `req.query`, named by the source | 5.0.0 |
| `req.acceptsCharset()`, `req.acceptsEncoding()`, `req.acceptsLanguage()` | `req.acceptsCharsets()`, `req.acceptsEncodings()`, `req.acceptsLanguages()` | 5.0.0 |
| `res.json(obj, status)`, `res.jsonp(obj, status)`, `res.send(body, status)` (status ignored, sends 200) | `res.status(status).json(obj)`, `res.status(status).jsonp(obj)`, `res.status(status).send(body)` | 5.0.0 |
| `res.send(200)` | `res.sendStatus(200)` | 5.0.0 |
| `res.redirect(url, status)` | `res.redirect(status, url)` | 5.0.0 |
| `res.redirect('back')` | `res.redirect(req.get('Referrer') \|\| '/')` | 5.0.0 |
| `res.sendfile()` | `res.sendFile()` | 5.0.0 |
| `express.static.mime` | the `mime-types` package | 5.0.0 |
| `res.status(n)` with any number | integers 100 to 999 only | 5.0.0 |
| `res.vary()` with no field (warns in 4) | always pass a field; with none, 5 throws | 5.0.0 |
| `res.clearCookie(name, { maxAge })` expecting `maxAge` or `expires` to apply | both are ignored | 5.0.0 |
| `app.listen(port, cb)` expecting listen errors to be thrown | errors arrive as the callback argument | 5.0.0 |
| `express.urlencoded()` with `extended` true by default | `extended` is false by default; set it when you need nested objects | 5.0.0 |
| `req.query` as writable, with the extended parser | read-only getter with the simple parser; never assign to `req.query` | 5.0.0 |
| `req.body` read as `{}` when no parser ran | `undefined`; check `req.body === undefined` before reading | 5.0.0 |
| `req.params` as a plain object with missing keys present | null prototype; missing keys are omitted | 5.0.0 |
| bare `*` or `?` in a path | named wildcards: `/*splat`, or `/{*splat}` to match the root too; optional braces: `/:file{.:ext}` | 5.0.0 |
| regex syntax inside a path string | an array of path strings; escape `()[]?+!` with `\` to match literally; quote names that are not identifiers, such as `:"user-name"` | 5.0.0 |
| `async` handler with no catch, or a `.catch(next)` wrapper on each route | plain `async` handler; Express 5 forwards rejections to error middleware | 5.0.0 |
| floating promise in a handler | return it, or end the chain with `.catch(next)`; a floating promise crashes the process | Always |
| callback API error (such as `fs.readFile`) left to throw | pass it to `next(err)` yourself | Always |
| error middleware with fewer than four args | four args `(err, req, res, next)`, registered last | Always |
| error middleware that sends after `res.headersSent` | `if (res.headersSent) return next(err)` to delegate to the default handler | Always |
| upstream work keeps running after client disconnect | cancel on `req.signal`; return without rethrowing when `req.signal.aborted` is true | Node.js 24.20.0 on the 24 line, or 26.7.0 on the 26 line; run 24.24.0 or newer, or 26.15.1 or newer, because earlier releases have high or critical advisories |
| `app.set('trust proxy', true)` | `'loopback'` or explicit subnets, unless the last proxy strips `X-Forwarded-For`, `X-Forwarded-Host`, and `X-Forwarded-Proto` | Always |
| `res.redirect(userInput)` | check the target against an allowlist first; open redirects send users to hostile hosts | Always |
| `express.static` serving dotfiles | dotfiles are ignored by default | 5.0.0 |
| `DEBUG=express:router` | the `router` and `router:*` namespaces | 5.0.0 |
| `X-Powered-By` left on | `helmet()` or `app.disable('x-powered-by')` | Always |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the `check` and `test` scripts in `package.json` first. Run them only with the user's consent or in a credential-free sandbox: a script runs with your process access, and `timeout` bounds only duration.

Run the project's `check` script when `package.json` defines one, then the test script. Each command runs under a timeout:

```
timeout 300 pnpm test
```

Each changed route needs a `supertest` case against the exported `app`, not a listening server.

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
