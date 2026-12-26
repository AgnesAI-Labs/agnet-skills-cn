# Axum security
Grounded on 2026-12-12.

Each row names an axum-level hazard with the unsafe form, the safe form, and the tool or flag that detects it. Framework-agnostic Rust advice stays in `practice-rust`.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Unbounded request bodies let one client exhaust server memory | Accepting `Bytes`, `String`, `Json`, or `Form` with no limit configured beyond the default | Keep the 2 MB default, or set `DefaultBodyLimit::max(n)` per route and `RequestBodyLimitLayer::new(n)` globally; `Content-Length` over the global limit answers `413` before the handler runs | <https://docs.rs/axum/latest/axum/extract/struct.DefaultBodyLimit.html> |
| Slow requests hold connections open indefinitely | No timeout layer, so a stalled client or handler never ends | Add `TimeoutLayer::with_status_code(StatusCode::REQUEST_TIMEOUT, duration)` so a slow request ends with a status code instead of hanging | <https://docs.rs/tower-http/latest/tower_http/timeout/index.html> |
| Slow body trickle holds a connection open | Only `TimeoutLayer`, which times the whole request and not the gap between body frames, on routes with large uploads | Add `RequestBodyTimeoutLayer` for the idle gap between frames or `RequestBodyDeadlineLayer` for the total body cap | <https://docs.rs/tower-http/latest/tower_http/timeout/index.html> |
| Malformed input reaches application logic | Reading the raw body and parsing it by hand in each handler | Let typed extractors (`Json`, `Query`, `Path`, `Form`) reject bad input with `400` or `422` before the handler runs | <https://docs.rs/axum/latest/src/axum/extract/rejection.rs.html> |
| Error responses leak internals | Returning database or IO error text to the client | Unit rejection bodies are static strings but `Error` variants append the inner error text, so map rejections to public-safe messages and log the full error server-side | <https://docs.rs/axum/latest/src/axum/extract/rejection.rs.html> |
| Secrets land in logs | Recording headers with `DefaultMakeSpan::new().include_headers(true)` on routes that carry tokens | Scope header recording to routes without credentials, or record only the headers the service needs | <https://docs.rs/tower-http/latest/tower_http/trace/index.html> |
| Sensitive headers in logs | Recording `AUTHORIZATION`, `COOKIE`, or `SET_COOKIE` with `TraceLayer` and no marking | Mark them with `SetSensitiveRequestHeadersLayer` before `TraceLayer` and `SetSensitiveResponseHeadersLayer` after it, so logs redact them on both sides | <https://docs.rs/tower-http/latest/tower_http/sensitive_headers/index.html> |
| Cross-site form posts change state | State-changing routes with no origin check | Add `CsrfLayer` from `tower_http::csrf` (since `tower-http` 0.7.0, feature `csrf`) with `add_trusted_origin` for each origin served; it answers `403`. A proxy that rewrites `Host` or strips `Origin` weakens it | <https://docs.rs/tower-http/latest/tower_http/csrf/index.html> |
| Invalid data is persisted | Writing a deserialized DTO straight to the database | Derive `validator` rules on the DTO and reject invalid input before the first write | <https://docs.rs/validator/latest/validator/> |

Size the global body limit from the largest legitimate upload, then tighten per-route limits with `DefaultBodyLimit::max` where a route needs less.

`RequestBodyLimitLayer` needs the `limit` feature of `tower-http`.

```rust
use axum::{extract::DefaultBodyLimit, routing::post, Router};
use tower_http::limit::RequestBodyLimitLayer;

async fn upload() {}

fn app() -> Router {
    Router::new()
        .route("/upload", post(upload))
        .layer(DefaultBodyLimit::disable())
        .layer(RequestBodyLimitLayer::new(10 * 1024 * 1024))
}
```

## Sources

- 2 MB default body limit, `disable`, `max`, and the difference from the global limit layer: <https://docs.rs/axum/latest/axum/extract/struct.DefaultBodyLimit.html>
- `RequestBodyLimitLayer` answering `413` before the handler runs: <https://docs.rs/tower-http/latest/tower_http/limit/index.html>
- `TimeoutLayer` with a status code and request body timeout layers: <https://docs.rs/tower-http/latest/tower_http/timeout/index.html>
- Rejection bodies and statuses: <https://docs.rs/axum/latest/src/axum/extract/rejection.rs.html>
- `TraceLayer` span customization including headers: <https://docs.rs/tower-http/latest/tower_http/trace/index.html>
- `validator` derive: <https://docs.rs/validator/latest/validator/>
- Sensitive headers marking: <https://docs.rs/tower-http/latest/tower_http/sensitive_headers/index.html>
- CSRF middleware and its `Host` and `Origin` deployment caveat: <https://docs.rs/tower-http/latest/tower_http/csrf/index.html>
