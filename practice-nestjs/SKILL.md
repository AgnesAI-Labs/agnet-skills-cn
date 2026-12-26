---
name: "practice-nestjs"
name_zh: "《NestJS》开发实践"
description: "Use when writing, reviewing, or refactoring NestJS backends built from modules, controllers, and providers. Not for frontend work or other server frameworks."
description_zh: "适用于编写、审查或重构由模块、控制器和提供者构成的 NestJS 后端。不适用于前端工作或其他服务端框架。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "nestjs"
  - "development"
examples:
  - "Use practice nestjs for this task"
  - "Help me apply practice nestjs to my current project"
examples_zh:
  - "使用《NestJS》开发实践处理此任务"
  - "帮助我将《NestJS》开发实践应用到当前项目中"
---

# NestJS practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This framework skill changes how you write NestJS modules, controllers, providers, validation, serialization, and errors.

## Before you write

Language tooling (package manager, formatter, linter, type checker, test runner) follows the project's language setup, as `practice-typescript` says. Read `package.json`, `nest-cli.json`, `tsconfig.json`, the `.env` files, and the `ConfigModule` setup first. The project's `@nestjs/*` pins win; never raise them unasked.

Grounded on 2026-12-12 against NestJS 12.6.3; the 12.7.0 through 12.7.4 release notes were checked on 2026-12-22. On the 12.7 line use 12.7.4 or later: 12.7.0 through 12.7.3 use about 25 to 30% more CPU per request on a plain JSON route.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Validation | `StandardSchemaValidationPipe` with a Standard Schema, such as Valibot | class-validator DTOs | one schema is both the runtime check and the inferred type |
| Data access | `@nestjs/drizzle` with `drizzle-orm` | TypeORM entities | table functions infer result types, so no decorator metadata drifts |
| Auth | `@nestjs/authentication` with the built-in `PasswordHasher` (scrypt) | `@nestjs/passport` with argon2 | typed first-party providers and no native dependency; `@nestjs/passport` stays maintained for teams with Passport strategies |
| Logging | built-in `ConsoleLogger` with `json: true` | Pino | JSON output with structured params and no new dependency |
| Tracing | `@nestjs/observe` through its `openTelemetry` option | a generic Node APM agent alone | instruments the Nest lifecycle, so spans name your class and method; joins W3C traces from other services |
| CSRF | `app.enableCsrfProtection()` | `csurf`, `csrf-csrf` | built in since 12.1 |
| Security headers | `app.useSecurityHeaders()` | the Helmet package | built in since 12.1 |
| HTTP adapter | `NodeAdapter` from `@nestjs/platform-node`, passed explicitly | the implicit Express default | recommended since 12.3; v13 makes it the default, so pass it to `NestFactory.create()` and to `createNestApplication()` in e2e tests now. Use `FastifyAdapter` when the code needs Fastify plugins or route constraints |
| Test runner in CommonJS projects | Jest on Node.js 24.24.0 or later, or 26.15.1 or later | Vitest | CommonJS projects load ESM-only v12 packages through Jest only from Node.js 24.9 (older versions fail with `ERR_REQUIRE_ASYNC_MODULE`); releases before 24.24.0 and 26.15.1 have high or critical advisories |
| E2E driver | `supertest` on `app.getHttpServer()`, or `app.inject()` on the Fastify and Node adapters | a listening port | no server binds, so the test stays in process |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Each row gives the stale or wrong form, the current form, and the version where it changed. `Always` marks a rule with no version. Rows marked "class-validator" apply only to projects that still use class-validator DTOs.

| Stale or wrong form | Current form | Since |
|---|---|---|
| authorizing in an interceptor or pipe | guards authorize, interceptors transform, pipes validate, filters map errors. Requests run middleware, then guards, then interceptors, then pipes, then the handler | Always |
| field injection or a service locator | `constructor(private readonly users: UsersService) {}` | Always |
| a `REQUEST`-scoped provider to read the user or tenant | a handler argument, or `tracerService.getAttribute()`, with singleton providers; the v12 Observe store covers HTTP, GraphQL, gRPC, and queues | 12 |
| a request-scoped controller by choice | `Scope.DEFAULT` singletons; request scope only when the lifetime must follow the request. A request-scoped dependency makes its controller request-scoped too; transient providers do not spread it that way | Always |
| a custom `AsyncLocalStorage` module and middleware | `ObserveModule` with `ObserveInstrument` for the store, or `nestjs-cls` | 12 |
| `@Optional()` declared once in a base class | redeclare `@Optional()` in each subclass constructor that needs it; v12 reads markers from the declaring class | 12 |
| a provider that cannot run, such as an abstract class as an `APP_GUARD` value | fix the provider; v12 fails the application at startup | 12.2 |
| validation left to each handler | register one global pipe: `app.useGlobalPipes(new StandardSchemaValidationPipe())` | Always |
| `csurf`, hand-written Helmet config, or calling the built-ins after `app.listen()` | `app.useSecurityHeaders()` then `app.enableCsrfProtection()` in `main.ts` before `app.listen()`; list a cross-origin frontend in `trustedOrigins`; calling them late throws | 12.1 |
| a DTO as an interface or generic, or `import type` for a DTO (class-validator) | a concrete class, or a schema via `@Body({ schema: createUserSchema })`; type-only imports erase the metadata `ValidationPipe` reads | Always |
| `@IsOptional()` for a field that must reject `null` (class-validator) | `@ValidateIf((_, value) => value !== undefined)`; `@IsOptional()` skips `null` too | Always |
| `PartialType()` expected to reject `null` (class-validator) | `PartialType()` with `{ skipNullProperties: false }` as the second argument | 10, still current in 12 |
| array body typed `CreateUserDto[]` under `ValidationPipe` (class-validator) | `ParseArrayPipe` with `{ items: CreateUserDto }`, or a Standard Schema array | Always |
| reading `error.target` in `exceptionFactory` (class-validator) | set `validationError: { target: true }`; the default is now `false` | 12.2 |
| unbounded validation error messages (class-validator) | `maxErrorMessagesLength`, default `1000000`, shared by both validation pipes | 12.2 |
| `FileTypeValidator` with a string `font/woff` expected to match `font/woff2` | a `RegExp` for a prefix; a string matches to the end of the name | 12.2 |
| an array or primitive body for a validated class | rejected with 400 | 12.2 |
| upload field names nested deeper than 5 levels (`a[b][c]` has 2) | rejected with 400 by default (the limit was 32); raise `limits.fieldNestingDepth` for the route that needs it | 12.7 |
| `FileTypeValidator` without a `fileType` | rejects every file (it accepted every file before); always pass `fileType` | 12.7 |
| plain objects from a handler behind `ClassSerializerInterceptor` | return entity instances, or `@SerializeOptions({ type: UserEntity })`; plain objects skip `@Exclude()`. Add `excludeExtraneousValues: true` and `@Expose()` when the type class must be the full allowlist | Always |
| `StandardSchemaSerializerInterceptor` expected to serialize streams | one item schema applies per array element and per streamed line; `null`, `undefined`, primitives, and `StreamableFile` pass through; neither interceptor serializes `StreamableFile` | 12 |
| clients that branch on message text | `throw new BadRequestException('Password is too weak', { errorCode: 'WEAK_PASSWORD' })` | 12 |
| `onModuleInit` order assumed root first | v12 runs modules from the most deeply imported module to the root, ordered by hierarchy level | 12 |
| shutdown hooks assumed on | call `app.enableShutdownHooks()`; without it, SIGTERM skips `onModuleDestroy`, `beforeApplicationShutdown`, and `onApplicationShutdown`. Request-scoped classes never receive lifecycle hooks | Always |
| `validationSchema` assumed to need Zod | `validationSchema` accepts any Standard Schema object, so the Valibot pick applies here too. Joi needs v18 or later, and its settings move under `validationOptions.libraryOptions` | 12 |
| a Terminus `HealthCheckError` thrown to report a dependency down | `HealthIndicatorService.check(key)` returns `indicator.up()` or `indicator.down()`, or chains `.attempt(() => ping()).withTimeout(1500)`; the Terminus legacy API is gone | 12 |
| route order assumed to decide conflicts | `routeConflictPolicy` and `routeResolutionStrategy` are opt-in; the old order-sensitive behavior stays until set | 12 |
| a forced ESM rewrite at upgrade | stay CommonJS unless the team wants ESM; v12 accepts both through `require(esm)` | 12 |
| a CommonJS v12 app on AWS Lambda Node runtimes | `NODE_OPTIONS=--experimental-require-module` | 12 |
| Webpack flags in the build | `--builder rspack`; the Webpack flags are deprecated | 12 |
| NATS through the `nats` package | `@nats-io/transport-node`; the transporter targets NATS v3: uninstall the legacy `nats` package | 12 |
| GraphQL subscriptions through the old transport | `graphql-ws`; support for `subscriptions-transport-ws` is removed | 12 |
| upgrading several majors in one step | one major at a time with `nest upgrade`, with every `@nestjs/*` package on the same major | Always |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the `package.json` scripts first. Run them only with the user's consent or in a credential-free sandbox: a script runs with your process access, and `timeout` bounds only duration.

Run the project's `lint`, `test`, and `test:e2e` scripts when `package.json` defines them. Each command runs under a timeout, with the project's package manager:

```
timeout 600 pnpm run test:e2e
```

Each changed handler needs an e2e case through `supertest` or `app.inject()`.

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
