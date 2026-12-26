---
name: "practice-axum"
name_zh: "《Axum》Rust 服务实践"
description: "Use when writing, reviewing, or refactoring Axum services in Rust: routing, extractors, state, error responses, middleware, and serving. Not for general Rust idioms outside a web service or for other web frameworks."
description_zh: "适用于编写、审查或重构 Rust 的 Axum 服务，包括路由、提取器、状态、错误响应、中间件与服务托管。不适用于 Web 服务之外的通用 Rust 习惯用法或其他 Web 框架。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "axum"
  - "development"
examples:
  - "Use practice axum for this task"
  - "Help me apply practice axum to my current project"
examples_zh:
  - "使用《Axum》Rust 服务实践处理此任务"
  - "帮助我将《Axum》Rust 服务实践应用到当前项目中"
---
# Axum practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill supplies the Axum 0.8 changes: `/{id}` routes, checked `State`, one typed error, `tower` layers, and an `axum::serve` drain on shutdown.

## Before you write

Rust tooling, versions, and checks follow the project's Rust setup and `practice-rust`. Read the `axum`, `tokio`, `tower`, and `tower-http` pins in `Cargo.toml` and `Cargo.lock` and the `axum` features the project enables. The project pin wins: never raise a pin unasked, and never mix 0.7 route syntax into a 0.8 router or the reverse.

Grounded on 2026-12-12 against Axum 0.8.9, tower 0.5.3, tower-http 0.7.1.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| `tokio` with the `macros` and `rt-multi-thread` features | `async-std` | `axum` is designed to work with `tokio` and `hyper`, so another runtime splits it |
| `tower` `ServiceBuilder` with `tower-http` layers | hand-rolled layers | `axum` has no middleware system of its own |
| `State<T>` with `FromRef` substates | `Extension<T>` | a missing `State` fails to compile; a missing `Extension` answers 500 |
| One `thiserror` `AppError` that implements `IntoResponse` | `anyhow` in handlers | each variant names its status and payload. This is the typed boundary `practice-rust` names, so its `anyhow` pick does not reach the handler |
| `sqlx` 0.9.1 | `diesel` 2.4.1, `sea-orm` 2.0.4 | async-first with compile-time checked queries; 216M downloads against 51M and 32M |
| `utoipa` 6.0.0 with `utoipa-axum` 0.3.0 | `okapi` 0.7.0, hand-kept yaml | the bindings read path, query, and body types into OpenAPI 3.1 |
| `validator` 0.21.0 derive | hand-written checks | declared rules run before handler logic |
| `tracing` with `TraceLayer` and `tracing-subscriber` | `println` logging | spans follow each request through the layers |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since | What the stale form does |
|---|---|---|---|
| `/:id` | `/{id}` | 0.8.0 | panic when the router is built |
| `/*rest` | `/{*rest}` | 0.8.0 | panic when the router is built |
| `axum::extract::Host` | `axum_extra::extract::Host` | 0.8.0 | compile error, item moved out of `axum` |
| `Serve::tcp_nodelay`, `WithGracefulShutdown::tcp_nodelay` | `serve::ListenerExt::tap_io` | 0.8.0 | compile error, methods removed |
| `WebSocket::close()` | send a close `Message` explicitly | 0.8.0 | compile error, method removed |
| `Message::Text(String)`, `Message::Binary(Vec<u8>)` | `Utf8Bytes`, `Bytes` | 0.8.0 | compile error, variants changed type |
| `BoxBody` | `axum::body::Body` | 0.7.0 | compile error, type removed |
| A router still on 0.7 routes | `Router::without_v07_checks` while migrating; remove it once every route uses the new form | 0.8.0 | 0.7 routes panic |
| `Path<(u32, u32)>` on `/{a}` | Match the tuple length to the route | 0.8.0 | the request is rejected instead of the gap ignored |
| `Option<T>` as an extractor | `T` implements `OptionalFromRequest` or `OptionalFromRequestParts` | 0.8.0 | compile error; `Query` lost its optional impl |
| `Option<Path<T>>` to make a parameter optional | Match the path in a separate route | 0.8.0 | malformed input is rejected, not `None` |
| A body with trailing characters after the JSON document | Send the document alone | 0.8.5 | the request is rejected |
| A `Redirect` built from a location that is not a valid header value | Validate the location first; an invalid location answers 500 | 0.8.5 | the constructor panics before 0.8.5 |
| A fallible `tower` layer such as a timeout added alone | `HandleErrorLayer` before it, or `tower_http::timeout::TimeoutLayer`, which needs no error handler | unconfirmed on 2026-12-12 | compile error, or the error type changes to `BoxError` |
| Routes added after `Router::layer`, or auth on `layer` | Add routes before `layer`; `layer` wraps only earlier routes. Put auth on `route_layer`, which runs only when the path matches | 0.3.2 | routes skip auth, or unknown paths answer 401 |
| Reading repeated `layer` calls and `ServiceBuilder` alike | Repeated `layer` calls run bottom to top; `ServiceBuilder` layers run top to bottom | unconfirmed on 2026-12-12 | the wrong order runs |
| `middleware::from_fn` with `State` | `from_fn_with_state`. `from_fn` takes `FromRequestParts` extractors, one `FromRequest`, then `Next` | 0.6.0 | compile error |
| A `CorsLayer` with no `allow_origin` | Set `allow_origin` to the callers served | unconfirmed on 2026-12-12 | no headers are sent by default, so browsers block the cross-origin call |
| A custom server loop for a Unix socket | `serve` accepts any `Listener` | 0.8.0 | unneeded code |
| A page-long trait error on a handler | Add `#[debug_handler]` from `axum-macros` while it fails to compile; it is silent in release builds | 0.5.12 | the broken extractor bound is not named |

The `macros` feature gives `#[derive(FromRef)]` for state substates. The `Unreleased` section of the `axum` changelog on 2026-12-12 lists changes not in 0.8.9 (`tower-log` leaving the default features, `ListenerExt::limit_connections`, `Serve::with_executor`, a `header_read_timeout` default in `serve`, and a `serve` future type callers must handle). Do not write code that depends on them.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the `practice-rust` checks, each under its timeout: `forge fmt --check`, `forge clippy --workspace --all-targets --locked -- -D warnings`, `forge nextest run`, and `forge test --doc`. Axum adds no command of its own.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when the task is |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task pins or upgrades a crate, or the grounding date is more than 90 days old |
