# Rust versions and sources
Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Rust stable | 1.100.1 | 2026-11-27 | until the next stable release | Rust blog 1.100.1 notes, Rust security policy |
| Edition | 2024, shipped in 1.85.0 | 2025-02-20 | current edition | Edition Guide |
| `cargo`, `rustfmt`, `clippy` | ship with 1.100.1 | 2026-11-27 | with the toolchain | rustup channels page |
| `forge` | 0.2.0 | 2026-12-11 | unconfirmed on 2026-12-13; prebuilt backends match Rust 1.100.1, 1.99.1, and nightly-2026-11-13 only | GitHub releases API, Forge README and CLI reference, read on 2026-12-13 |
| `cargo-nextest` | 0.9.152 | 2026-11-13 | unconfirmed on 2026-12-12 | crates.io API |
| `thiserror` | 2.0.21 | 2026-09-23 | unconfirmed on 2026-12-12 | crates.io API |
| `anyhow` | 1.0.105 | 2026-11-23 | unconfirmed on 2026-12-12 | crates.io API |
| `jiff` | 1.1.1 | 2026-12-09 | unconfirmed on 2026-12-12 | crates.io API |
| `chrono` (rival) | 0.4.46 | 2026-12-10 | unmaintained; RUSTSEC-2026-0543 covers all versions and names `jiff` or `time` | crates.io API, RustSec |
| `tokio` | 1.55.0 | 2026-12-20 | not an LTS line; the LTS lines are `1.51.x` until March 2027 and `1.53.x` until September 2027. From 1.55.0 the `full` feature no longer enables `parking_lot` | crates.io API, tokio README, tokio 1.55.0 release notes, OSV (no records), read on 2026-12-22 |
| `async-std` (rival) | 1.13.2 | 2025-08-15 | discontinued; RUSTSEC-2025-0052 marks it unmaintained | crates.io API, async-std README, RustSec |
| `serde` / `serde_json` (existing projects only) | 1.0.230 / 1.0.157 | 2026-12-08 / 2026-12-07 | unconfirmed on 2026-12-12 | crates.io API |
| `sonic-rs` | 0.5.12 | 2026-11-19 | unconfirmed on 2026-12-12 | `https://crates.io/api/v1/crates/sonic-rs`; OSV query returned no records on 2026-12-12 |
| `criterion` | 0.8.2 | 2026-02-04 | unconfirmed on 2026-12-12 | crates.io API |
| `divan` (rival) | 0.1.21 | 2025-04-10 | unconfirmed on 2026-12-12 | crates.io API |
| `proptest` | 1.12.0 | 2026-10-10 | unconfirmed on 2026-12-12 | crates.io API |
| `quickcheck` (rival) | 1.1.0 | 2026-02-10 | unconfirmed on 2026-12-12 | crates.io API |
| `insta` | 1.49.0 | 2026-10-03 | unconfirmed on 2026-12-12 | crates.io API |
| `cargo-deny` | 0.22.3 | 2026-12-03 | unconfirmed on 2026-12-12 | crates.io API |

Rust ships a new stable release every six weeks, and the security policy says the project "only provides support and security updates for the most recent stable release". There is no LTS line.

## Maintenance check

Checked 2026-12-12: each pick is the `max_stable_version` of its crate on crates.io, and none is yanked; `tokio` 1.55.0 was checked on 2026-12-22. The GitHub API shows `archived: false` for `thiserror`, `jiff`, `tokio`, `proptest`, and `nextest`. An OSV `v1/query` returns no advisories for any pick at its pinned version. The rivals carry INFO Unmaintained advisories: `chrono` (RUSTSEC-2026-0543) and `async-std` (RUSTSEC-2025-0052). Downloads: `serde` 1.9B, `serde_json` 1.8B, `tokio` 1.3B, `proptest` 284M against `quickcheck` at 85M, `criterion` 373M against `divan` at 12M.

## Sources

- https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/
- https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/
- https://blog.rust-lang.org/2026/10/01/Rust-1.99.0/
- https://blog.rust-lang.org/2026/08/20/Rust-1.98.0/
- https://blog.rust-lang.org/releases/
- https://doc.rust-lang.org/stable/releases.html
- https://doc.rust-lang.org/edition-guide/rust-2024/index.html
- https://doc.rust-lang.org/edition-guide/rust-2024/language.html
- https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-extern.html
- https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-attributes.html
- https://doc.rust-lang.org/edition-guide/rust-2024/gen-keyword.html
- https://doc.rust-lang.org/std/macro.assert_matches.html
- https://doc.rust-lang.org/cargo/
- https://github.com/0xtlt/forge
- https://github.com/0xtlt/forge/blob/main/docs/cli.md
- https://doc.rust-lang.org/clippy/index.html
- https://doc.rust-lang.org/stable/clippy/lints.html
- https://rust-lang.github.io/rustup/concepts/channels.html
- https://www.rust-lang.org/policies/security
- https://doc.rust-lang.org/book/appendix-07-nightly-rust.html
- https://blog.rust-lang.org/2025/02/20/Rust-1.85.0/
- https://crates.io/api/v1/crates/<name>/<version>
- https://github.com/async-rs/async-std
- https://rustsec.org/advisories/RUSTSEC-2025-0052.html
- https://rustsec.org/advisories/RUSTSEC-2026-0543.html
- https://api.osv.dev/v1/query
- https://github.com/rust-lang/rustfmt
- https://github.com/rust-lang/rust-clippy
- https://github.com/nextest-rs/nextest
- https://nexte.st/
- https://docs.rs/thiserror/latest/thiserror/
- https://docs.rs/anyhow/latest/anyhow/
- https://docs.rs/jiff/latest/jiff/
- https://github.com/BurntSushi/jiff
- https://docs.rs/criterion/latest/criterion/
- https://github.com/camshaft/bolero
- https://proptest-rs.github.io/proptest/
- https://github.com/dtolnay/thiserror/
- https://github.com/tokio-rs/tokio
- https://github.com/proptest-rs/proptest
