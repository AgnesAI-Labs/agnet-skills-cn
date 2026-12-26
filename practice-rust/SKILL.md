---
name: "practice-rust"
name_zh: "《Rust》开发实践"
description: "Use when writing, reviewing, or refactoring Rust code under edition 2024 and current stable pins. Not for build tooling outside Cargo or for other languages."
description_zh: "适用于在 2024 edition 与当前稳定版本约束下编写、审查或重构 Rust 代码。不适用于 Cargo 之外的构建工具或其他语言。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "rust"
  - "development"
examples:
  - "Use practice rust for this task"
  - "Help me apply practice rust to my current project"
examples_zh:
  - "使用《Rust》开发实践处理此任务"
  - "帮助我将《Rust》开发实践应用到当前项目中"
---
# Rust practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill supplies the Rust facts newer than an agent writes from memory: the 1.96 to 1.100 stabilizations, the edition 2024 hard errors, and where typed errors replace `anyhow`.

## Before you write

Read the project's pins first: `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, and `.cargo/config.toml`. The pinned toolchain and edition win: never raise either unasked, and work inside the pinned behavior.

Grounded on 2026-12-12 against Rust 1.100.1, Edition 2024, cargo-nextest 0.9.152. Forge 0.2.0 grounded on 2026-12-13.

## Run Cargo through forge

Type `forge` wherever you would type `cargo`. `forge` runs the real Cargo with the Forge backend and a shared build store, takes the same arguments, and passes `cargo-*` plugins through unchanged. `Cargo.toml`, `Cargo.lock`, and `.cargo/config.toml` keep their names and meaning.

`forge` is the default, not a requirement. Use plain `cargo` whenever `forge` does not work well for the task: it is not installed, `forge doctor` fails, a build or a test fails or behaves differently under it, or one of its built-ins (`audit`, `outdated`, `watch`, `bloat`, `dist`) shadows the Cargo plugin you need. Use plain `cargo` as well whenever the build needs LLVM: sanitizers, `cargo-fuzz`, control-flow protection flags, or an inspection of LLVM's own output.

Commands you run and commands you write into new scripts follow this default. An existing script or CI job that pins `cargo` changes only on request.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| `thiserror` in libraries, a typed error at each framework boundary, and `anyhow` elsewhere in binaries | `anyhow` everywhere in a binary | the boundary type is what `IntoResponse` (Axum) and `Serialize` (Tauri) require; `practice-axum` and `practice-tauri` own the boundary rows |
| `jiff` 1.1.1 for date and time | `chrono` 0.4 | `chrono` has no 1.x line; `jiff` is the maintained stable 1.x line |
| `forge nextest run` plus `forge test --doc` | `forge test` alone | per-test processes with timeout tracking; `nextest` does not run doc tests |
| `serde` derive with `sonic-rs` | `serde_json`, hand-rolled parsers | owner default: `sonic-rs` keeps the `serde` derive types and the `from_str`, `to_string`, and `json!` shapes, so write `sonic_rs::` paths and never `serde_json::` in new code |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| A private uninhabited enum for an impossible error | Write `!`, as in `Result<T, !>`. `std::convert::Infallible` is an alias of `!` | 1.100 |
| Ignoring a `Result` from a generic function on a pre-2024 edition | Check the call. The never-type fallback changed from `()` to `!` | 1.100 |
| A hand-rolled rollback guard, or a struct with a manual `Drop` impl | `std::mem::DropGuard` over all-or-nothing mutation; call `DropGuard::dismiss` on success | 1.100 |
| Building a zero-sized value in `unsafe` code by hand | `std::mem::conjure_zst` | 1.100 |
| A new project with no publish cooldown | Set `global-min-publish-age` in `.cargo/config.toml`. Cargo skips versions published inside the window and reports what it held back. `forge install` ignores it, so pin install versions | 1.100 |
| Reading `Cargo.toml` as the list of used dependencies | `cargo::unused_dependencies` warns by default | 1.100 |
| No way to define a C-variadic function in Rust | `unsafe extern "C" fn f(args: ...)` with `VaList`; read arguments through `VaArgSafe` | 1.99 |
| `strip_prefix` paired with `strip_suffix` | `str::strip_circumfix` and `[T]::strip_circumfix` | 1.98 |
| Offset arithmetic to recover the range of a subslice | `str::substr_range` and `[T]::subslice_range` | 1.98 |
| A lossy guess at UTF-16 endianness | `String::from_utf16le` and `String::from_utf16be` | 1.98 |
| Matching `to_string()` output to assert an enum variant | `std::assert_matches!`, which also binds payloads | 1.96 |
| `extern "C" { ... }` | `unsafe extern "C" { ... }` | edition 2024 |
| `#[no_mangle]` | `#[unsafe(no_mangle)]` | edition 2024 |
| `let gen = 1;` | `let r#gen = 1;` or rename. Run `forge fix --edition` first; `keyword_idents_2024` rewrites `gen` for both editions | edition 2024 reserves `gen` |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the project scripts (`just`, `xtask`) when they exist. Otherwise each command must pass before the work is called done:

- `timeout 300 forge fmt --check`
- `timeout 600 forge clippy --workspace --all-targets --locked -- -D warnings`
- `timeout 900 forge nextest run` and `timeout 600 forge test --doc`

## Prove the build tested the intended code

Record the checkout root, revision, local edits, lockfile, package and reverse dependencies, target triple, profile, features, exclusions, test binary and filter, and keep the tree still while compiling. Check `cfg` on the item and its enclosing modules, including crate-level gates, target OS, test mode and feature combinations; a host check cannot certify a foreign target. List tests with the same options as the intended run, require the named tests to execute, and never accept `running 0 tests` with exit `0` as proof. Compare `rustup which --toolchain <pin> rustc`, `rustup run <pin> rustc -Vv` and the actual recipe's `rustc -Vv`, `cargo -V`, `rustfmt --version` and `cargo clippy --version` by release and commit, not just paths; put a verified matching bin directory first on `PATH` for the entire recipe including generators, recover missing components only in a job-private `RUSTUP_HOME` with the exact pin when downloads are authorized, and never change the user's installation, global overrides or project pin.

Give each checkout and independent control its own `CARGO_TARGET_DIR` and `CARGO_BUILD_BUILD_DIR`, because relative package paths can collide across checkouts, and serialize jobs sharing either directory. Check the real paths in diagnostics rather than an empty `target/` tree. For quota errors, `ENOSPC`, LLVM output failures or linker `SIGBUS`, check blocks, inodes and user quota on both mounts and `TMPDIR`, create writable private directories on sufficient storage for all three including linker temps, and check separately for tests writing under `CARGO_MANIFEST_DIR`. On a compiler-cache response error, stale temporary path or `.d` permission error in a writable directory, compare one run with `RUSTC_WRAPPER` unset locally; for `undefined hidden symbol ... .llvm.` after concurrent builds, retry with fresh private outputs before changing source. Never purge shared caches, kill jobs by process name or drop a required check to meet a timeout; cancel only the owned job including its command chain.

On an implausibly fast pass or a repeated old failure, save both output streams to a fresh log, capture the producer's status before filtering, and compare copied bytes and source mtime with the matching profile's `.fingerprint/<crate>-<hash>/invoked.timestamp` and test executable. Avoid `cp -p` for staged repairs; refresh only the owned copy with `touch -c` or start with fresh private outputs. Require `Compiling <crate>` in the test build and the `Running` path of the intended executable; Clippy and `cargo check` cannot refresh a test executable. For a behavioral change compare its digest with the control, then check the actual assertion and exit status, bind any spawned helper explicitly to its rebuilt path, mark stale runs superseded, and keep the filter, timeout, fixture and features constant.

For a changed return type, error, enum or moved method, enumerate references across the workspace including tests and gated consumers, migrate callers together, recheck trait bounds such as `Send` and `Serialize`, preserve required wire bytes and layout with round trips or size assertions, and run the workspace type check with the relevant configurations. Run the required checks on the final candidate in repository order, including separate `forge test --doc` where required. For an unexpected failure, inspect nearby edits, changed backend versions in the lockfile, fixture availability, symlinks crossing the permitted root and scratch permissions, then run the exact failing case on an isolated unchanged base with matched conditions; a matching failure establishes a baseline symptom, not its cause, and a test that fails in parallel but passes in isolation may still be a race. Report the tree, effective tools, options, executable, selected and skipped tests, statuses and logs per check, and keep evidence outside volatile scratch.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when the task is |
|---|---|
| `references/coding-styles-and-idioms.md` | deciding between clone and borrow, whether to implement `Copy`, or iterator against loop |
| `references/clippy-and-linting.md` | answering a Clippy lint, suppressing one with `#[expect]`, or setting workspace lint configuration |
| `references/performance.md` | profiling Rust code after a profile or benchmark names it as the bottleneck |
| `references/errors-and-resilience.md` | designing an error hierarchy across crates, or testing error state invariants |
| `references/testing.md` | creating a test suite, a snapshot test, or a doc test, or isolating process-global state in tests |
| `references/generics-and-dispatch.md` | choosing generics against `dyn Trait` at an API boundary |
| `references/type-state-pattern.md` | moving an invalid-state check from runtime into types |
| `references/comments-versus-documentation.md` | writing doc comments for a public API or a `SAFETY` justification |
| `references/pointers-and-thread-safety.md` | choosing a pointer or sync primitive (`Rc`, `Arc`, `Mutex`, `OnceLock`), or proving `Send` and `Sync` |
| `references/retention-contracts.md` | writing a retention bound for a cache or retained heap memory |
| `references/json-boundaries.md` | changing a JSON representation on the wire |
| `references/common-failures.md` | diagnosing a hang, an empty nextest run, or a channel or shutdown stall |
| `references/security.md` | spawning a subprocess, adding a dependency, or touching the supply chain |
| `references/concurrency.md` | adding async tasks, channels, locks, blocking work, or cancellation |
| `references/versions-and-sources.md` | checking a pinned version, its release date, or its advisory status, or refreshing the grounding date |
