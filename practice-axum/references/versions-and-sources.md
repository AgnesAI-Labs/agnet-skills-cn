# Axum versions and sources

Grounded on 2026-12-12.

## Versions

All rows checked on 2026-12-12 through the crates.io API: stable version, release date, `rust-version` metadata, and yank status. Advisory status checked the same day through the OSV API: zero known vulns for the pinned version of every crate. Rust toolchain rows live in `practice-rust`.

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `axum` | 0.8.9 | 2026-04-14 | rolling 0.x, unconfirmed on 2026-12-12 | axum CHANGELOG, crates.io API |
| `axum-extra` | 0.12.6 | 2026-04-14 | unconfirmed on 2026-12-12 | crates.io API |
| `axum-macros` | 0.5.1 | 2026-04-14 | unconfirmed on 2026-12-12 | crates.io API |
| `tower` | 0.5.3 | 2026-01-12 | unconfirmed on 2026-12-12 | crates.io API |
| `tower-http` | 0.7.1 | 2026-08-31 | unconfirmed on 2026-12-12 | crates.io API |
| `hyper` | 1.13.1 | 2026-12-07 | unconfirmed on 2026-12-12 | crates.io API |
| `anyhow` (rival) | 1.0.105 | 2026-11-23 | unconfirmed on 2026-12-12 | crates.io API |
| `sqlx` | 0.9.1 | 2026-11-18 | unconfirmed on 2026-12-12 | crates.io API |
| `utoipa` | 6.0.0 | 2026-09-22 | unconfirmed on 2026-12-12 | crates.io API |
| `utoipa-axum` | 0.3.0 | 2026-09-22 | unconfirmed on 2026-12-12 | crates.io API |
| `validator` | 0.21.0 | 2026-07-27 | unconfirmed on 2026-12-12 | crates.io API |
| `tracing` | 0.1.44 | 2025-12-18 | unconfirmed on 2026-12-12 | crates.io API |
| `tracing-subscriber` | 0.3.23 | 2026-03-13 | unconfirmed on 2026-12-12 | crates.io API |

No crate in this table has a published end-of-support date; each row holds until its next breaking release. `axum` 0.8.2 is yanked; do not pin it. MSRV: `axum`, `axum-extra`, and `axum-macros` 1.80; `tower-http` 1.65; `sqlx` 1.94.0; `utoipa` and `validator` 1.88.

## Maintenance check

Checked 2026-12-12: every pinned crate is stable, not yanked, with 0 OSV vulns. Downloads: `sqlx` 216M against `diesel` 51M and `sea-orm` 32M; `utoipa` 74M against `okapi` 2M; `argon2` 92M against `bcrypt` 28M; `jsonwebtoken` 277M.

## Sources

- https://raw.githubusercontent.com/tokio-rs/axum/main/axum/CHANGELOG.md
- https://raw.githubusercontent.com/tokio-rs/axum/main/examples/graceful-shutdown/src/main.rs
- https://docs.rs/axum/latest/axum/
- https://docs.rs/axum/latest/axum/extract/index.html
- https://docs.rs/axum/latest/axum/extract/struct.DefaultBodyLimit.html
- https://docs.rs/axum/latest/axum/error_handling/index.html
- https://docs.rs/axum/latest/axum/middleware/index.html
- https://docs.rs/axum/latest/axum/middleware/fn.from_fn.html
- https://docs.rs/axum/latest/axum/serve/index.html
- https://docs.rs/axum/latest/axum/struct.Router.html
- https://docs.rs/axum/latest/axum/response/index.html
- https://docs.rs/axum-macros/latest/axum_macros/attr.debug_handler.html
- https://docs.rs/tower/latest/tower/util/trait.ServiceExt.html
- https://docs.rs/tower-http/latest/tower_http/timeout/index.html
- https://docs.rs/tower-http/latest/tower_http/trace/index.html
- https://docs.rs/tower-http/latest/tower_http/cors/index.html
- https://docs.rs/utoipa/latest/utoipa/
- https://docs.rs/utoipa-axum/latest/utoipa_axum/
- https://docs.rs/validator/latest/validator/
- https://docs.rs/sqlx/latest/sqlx/
- https://crates.io/api/v1/crates/axum
- https://crates.io/api/v1/crates/axum-extra
- https://crates.io/api/v1/crates/axum-macros
- https://crates.io/api/v1/crates/tower
- https://crates.io/api/v1/crates/tower-http
- https://crates.io/api/v1/crates/hyper
- https://crates.io/api/v1/crates/anyhow
- https://crates.io/api/v1/crates/sqlx
- https://crates.io/api/v1/crates/utoipa
- https://crates.io/api/v1/crates/utoipa-axum
- https://crates.io/api/v1/crates/diesel
- https://crates.io/api/v1/crates/sea-orm
- https://crates.io/api/v1/crates/okapi
- https://crates.io/api/v1/crates/validator
- https://crates.io/api/v1/crates/tracing
- https://crates.io/api/v1/crates/tracing-subscriber
- https://api.osv.dev/v1/query
