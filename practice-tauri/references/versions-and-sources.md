# Tauri versions and sources

Grounded on 2026-12-12.

## Versions

Rust toolchain rows live in `practice-rust`; Node.js, TypeScript, Biome, Vitest, and pnpm rows live in `practice-typescript`.

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Tauri (`tauri` crate) | 2.13.0 | 2026-11-28 | none published, rolling minors | Tauri release overview, crates.io |
| Tauri CLI (`tauri-cli`, `@tauri-apps/cli`) | 2.13.0 | 2026-11-28 | same as core | Tauri release overview, crates.io, npm |
| `@tauri-apps/api` | 2.13.0 | 2026-11-28 | same as core | Tauri release overview, npm |
| Rust 1.92 as Tauri MSRV (set in Tauri 2.13.0 on 2026-11-28) | 1.92 | 2025-12-11 | superseded, use current stable | Tauri 2.13.0 release notes ('Set MSRV to 1.92'), crates.io `rust_version`, endoflife.date rust |
| Rust 1.94 needed by `tauri-plugin-dialog` 2.9.0, `tauri-plugin-fs` 2.8.0, `tauri-plugin-http` 2.10.0 (plugins dated 2026-11-30) | 1.94 | 2026-03-06 | superseded, use current stable | endoflife.date rust, crates.io `rust_version` |
| `tauri-plugin-updater` | 2.14.1 | 2026-10-28 | none published | Tauri release overview |
| `tauri-plugin-opener` | 2.7.3 | 2026-11-10 | none published | crates.io API |
| `tauri-plugin-store` | 2.5.1 | 2026-11-10 | none published | crates.io API |
| `tauri-plugin-shell` | 2.6.0 | 2026-10-28 | none published | crates.io API |
| `tauri-plugin-dialog` | 2.9.0 | 2026-11-30 | none published | crates.io API |
| `tauri-plugin-fs` | 2.8.0 | 2026-11-30 | none published | crates.io API |
| `tauri-plugin-http` | 2.10.0 | 2026-11-30 | none published | crates.io API |
| `tauri-plugin-process` | 2.4.0 | 2026-09-26 | none published | crates.io API |
| `tauri-plugin-notification` | 2.8.1 | 2026-11-10 | none published | crates.io API |
| `tauri-plugin-clipboard-manager` | 2.5.0 | 2026-10-14 | none published | crates.io API |
| `@wdio/tauri-service` | 2.0.0; needs `webdriverio` 9.33 or later 9.x, or 10.2 or later 10.x, and Node.js 22.23.4, 24.22.1, or 26.12.1 or later in each line (run 22.24.0, 24.24.0, or 26.15.1 or later for the Node.js security fixes) | 2026-12-19 | none published | npm registry, `https://github.com/webdriverio/desktop-mobile/releases` |
| `tauri-driver` (rival) | 2.2.0 | 2026-11-28 | unconfirmed on 2026-12-12 | crates.io API |
| `tauri-specta` (unpicked) | 1.0.2 stable; 2.0.0-rc.30 latest RC | 2026-12-09 (rc.30) | unconfirmed on 2026-12-12 | crates.io API |

The updater serves signed updates from static JSON or a dynamic server with `{{current_version}}`, `{{target}}`, `{{arch}}` endpoint variables.

## Maintenance check

Checked 2026-12-12 against crates.io and npm: core, CLI, and `@tauri-apps/api` are 2.13.0; each plugin row carries its latest stable release date. The `@wdio/tauri-service` row was rechecked on 2026-12-22. `tauri-specta` 2.x stays unpicked until it leaves release candidates.

## Sources

- https://v2.tauri.app/start/
- https://v2.tauri.app/start/migrate/from-tauri-1/
- https://v2.tauri.app/release/
- https://v2.tauri.app/release/core/
- https://v2.tauri.app/release/opener/all-versions/
- https://v2.tauri.app/reference/cli/
- https://v2.tauri.app/reference/javascript/opener/
- https://v2.tauri.app/develop/calling-rust/
- https://v2.tauri.app/develop/calling-frontend/
- https://v2.tauri.app/develop/configuration-files/
- https://v2.tauri.app/develop/tests/
- https://v2.tauri.app/develop/tests/mocking/
- https://v2.tauri.app/develop/tests/webdriver/
- https://v2.tauri.app/develop/tests/webdriver/manual-setup/
- https://v2.tauri.app/security/capabilities/
- https://v2.tauri.app/security/permissions/
- https://v2.tauri.app/security/csp/
- https://v2.tauri.app/plugin/updater/
- https://v2.tauri.app/plugin/opener/
- https://v2.tauri.app/plugin/shell/
- https://docs.rs/tauri/latest/tauri/test/index.html
- https://crates.io/api/v1/crates/tauri
- https://crates.io/api/v1/crates/tauri-cli
- https://crates.io/api/v1/crates/tauri-specta
- https://crates.io/api/v1/crates/tauri-plugin-dialog
- https://crates.io/api/v1/crates/tauri-plugin-process
- https://registry.npmjs.org/@tauri-apps/api/latest
- https://registry.npmjs.org/@tauri-apps/cli/latest
- https://registry.npmjs.org/@wdio/tauri-service/latest
- https://registry.npmjs.org/vitest/latest
- https://registry.npmjs.org/@biomejs/biome/latest
- https://registry.npmjs.org/pnpm/latest
- https://registry.npmjs.org/typescript
- https://endoflife.date/api/v1/products/rust/
- https://endoflife.date/api/v1/products/nodejs/
- https://nexte.st/docs/running/
- https://doc.rust-lang.org/cargo/commands/cargo-test.html
