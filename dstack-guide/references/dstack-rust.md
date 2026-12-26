# DStack Rust

DStack workflows for Rust development: cargo, async, FFI, cross-compilation, debugging, and unsafe review. Install it with `claude plugin install dstack-rust@dstack` in Claude Code or `codex plugin add dstack-rust@dstack` in Codex; Claude Code invokes its skills as `/dstack-rust:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- Writing or reviewing Rust: dstack-code `/skill:practice-rust`.
- Builds: `/skill:cargo-workflows` (workspaces, features, build scripts, CI caching, nextest, audits, lockfiles), `/skill:rustc-basics`, core `/skill:reduce-compile-time` (Rust timings, the Forge store, sccache for bare Cargo, Cranelift, LTO, linker), `/skill:rust-cross` (verifies target triples, build artifacts, and linking outputs at hand-back). Poll model, `Pin`, and `select!` or `join!` behavior: `/skill:rust-async-internals`; panics, stuck async tasks, and `no_std` targets: `/skill:rust-debugging`; FFI: `/skill:rust-ffi`. `/skill:rust-unsafe` (unsafe-block invariants) and `/skill:rust-security` (dependencies, policy, SARIF output, FFI, fuzzing) report and recommend without editing source.
