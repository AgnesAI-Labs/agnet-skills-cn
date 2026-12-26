---
name: "nodejs-service-foundations"
name_zh: "《Node.js》服务基础"
description: "Use when asked to set up or harden Node.js service foundations (env validation, logging, typed errors, type stripping, shutdown wiring) or implement graceful SIGTERM/SIGINT connection draining and health-check signaling."
description_zh: "适用于配置或加固 Node.js 服务基础（环境变量校验、日志、类型化错误、类型剥离、关闭接线），或实现优雅的 SIGTERM/SIGINT 连接排空与健康检查信号时。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "nodejs"
  - "service"
  - "foundations"
  - "development"
examples:
  - "Use nodejs service foundations for this task"
  - "Help me apply nodejs service foundations to my current project"
examples_zh:
  - "使用《Node.js》服务基础处理此任务"
  - "帮助我将《Node.js》服务基础应用到当前项目中"
---

# Node.js service foundations

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You give a Node.js service a solid base: config that fails fast, logs that never leak secrets, errors middleware can route, startup that runs clean under the compiler, and signal-safe shutdown. When the task asks for full service termination with `SIGTERM`/`SIGINT` draining, `503` health-check signaling, and external handle teardown, load `references/graceful-shutdown.md` and follow its drain and test procedure; for initial service scaffolding, wire the `AbortController` shutdown spine below.

This stays local and reversible. You write only the named local artifacts (env schema, logger, error classes, tsconfig, package scripts, or shutdown handler and companion test) and install declared dependencies when missing. Rollback is version control (`git checkout -- <written files>` or deleting listed untracked files). No remote mutation.

What you need before starting for service scaffolding:

- Project root: directory containing or to receive `package.json`. Required.
- Environment variables: each name with its type and whether it is required or optional with a default. Required.
- Secret field names: env keys whose values must be redacted in log output. Required.
- Error catalogue: list of `{ code, message, httpStatus }` tuples for the domain errors. Required.
- Logger dependency: the structured logger in use (for example `pino`). Required, stated up front, not discovered midstream.

## Validate env before the server binds

Create `src/env.ts`. It reads `process.env` at import time and parses each declared variable against its type (string, number, boolean, URL). A required variable that is missing or malformed throws a descriptive error and the process exits with code `1` before any server binding. Export the frozen validated config object. The service never starts on invalid or missing config.

## Log structured JSON with secrets redacted

Create `src/logger.ts` on the stated logger dependency. Configure the level from env, ISO-8601 timestamps, and a request-id correlation field. Add a redaction serializer that replaces the value of every secret field name with `[REDACTED]` at every log level. Export a singleton instance. If a secret value ever appears unredacted in output, stop: fix the field-name list or serializer before proceeding.

## Throw errors the middleware can route

Create `src/errors.ts`. It exports a base `ServiceError` with `code: string`, `message: string`, `httpStatus: number`, and `cause?: Error`, plus one named subclass or factory per catalogue entry. Every entry keeps a working `instanceof ServiceError` check so middleware can map codes to HTTP responses, and every code maps to its declared status. Add any missing subclass or status before moving on.

## Wire the shutdown spine

In the service entry point, create an `AbortController`. Listen for `SIGTERM` and `SIGINT`, call `controller.abort()`, pass the signal to in-flight operations, drain active requests, then exit `0` on a clean drain or non-zero on timeout.

## Confirm startup, failure, types, and redaction

Run these checks and keep every result:

- Start with valid env: the server binds and the startup log is structured JSON with secrets redacted.
- Start with a required variable missing: the process exits code `1` with a descriptive message before binding.
- Run `tsc --noEmit`: zero errors. Fix type errors directly; never suppress with `@ts-ignore` or `any`.
- Instantiate one error subclass: `instanceof ServiceError` is true and its `httpStatus` matches the catalogue.
- Log a record containing a secret field name: the output shows `[REDACTED]`.
- If a stated logger or required package is missing, install it with the project package manager. If installation fails, stop and report it.

## What you hand back

Local named files: `src/env.ts` (validated schema), `src/logger.ts` (structured JSON with redaction), `src/errors.ts` (typed `ServiceError` base and subclasses), `tsconfig.json` (strict type-stripping config), `package.json` (ESM, engines, scripts), or the edited shutdown handler plus passing companion test when running the graceful-shutdown path. All reversible through the stated rollback path, with proof covering startup logs, the invalid-env exit, `tsc`, the `instanceof` check, the HTTP mapping, and redaction (plus `503` flip, clean drain, and exit codes when graceful shutdown was requested).
