# Rust compile-time optimization

Profile before changing configuration, apply one change at a time against a baseline `forge build --timings` report, and keep only measured wins. Edit only `Cargo.toml` and `.cargo/config.toml` (version control as rollback); report `rustup component add` and system package install commands for the user rather than executing them.

## Baseline profiling

Run `forge build --timings` (add `--release` when release builds are slow) and read the HTML report under `target/cargo-timings/` for long serial chains, dominating crates, and proc-macro crates blocking downstream work. If Cargo is too old for `--timings`, record the toolchain version and fall back to per-crate timings from `forge build -vv`. Run `cargo llvm-lines --release` to locate monomorphization-heavy functions, and inspect the dependency graph with `forge tree` and `forge tree -d`.

## Caching repeated builds with the Forge store

`forge` shares every compiled crate across checkouts through a content-addressed store, `~/.forge/store` by default, and replaces a configured `RUSTC_WRAPPER=sccache` for its own builds.

```bash
forge store status
forge build --explain-misses
```

`forge store status` reports the units stored and reused; `--explain-misses` ends the build with why units were compiled instead of taken from the store. For CI, cache the directory that `forge store path` prints in place of `target/`, restore it in every run, and save it only from the default branch. Keep the store on the same filesystem as `target/`, or Forge copies files instead of cloning them.

`sccache` applies only to builds that run bare `cargo`: set `RUSTC_WRAPPER=sccache` or `rustc-wrapper = "sccache"` under `[build]` in `.cargo/config.toml`, and verify hits on a rebuild with `sccache --show-stats`.

## Cranelift backend for nightly dev builds

Under `forge` the Forge backend already compiles dev builds without LLVM, and a profile `codegen-backend` takes those units away from it. For bare `cargo` builds on nightly, Cranelift compiles dev builds faster than LLVM while producing slower code, so keep release builds on LLVM:

```toml
# .cargo/config.toml (nightly only)
[unstable]
codegen-backend = true

[profile.dev]
codegen-backend = "cranelift"
```

Report `rustup component add rustc-codegen-cranelift-preview` for the user to install. Keep any crate using unsupported intrinsics or SIMD paths on LLVM.

## Workspace splitting and dependency cleanup

Break circular dependencies first (extracting shared types into a common crate when a split hits a cycle), move proc macros into their own crate, and isolate frequently edited code so edits invalidate fewer downstream crates.

## LTO and codegen-units per profile

Leave `lto` and `codegen-units` at their dev-profile defaults (`false` and 256 for incremental builds) for fast dev iteration; use `lto = "thin"` for most release builds, reserving `lto = true` (fat) and `codegen-units = 1` for workloads where runtime impact is measured to matter:

```toml
[profile.release]
lto = "thin"
```

## Faster linker (mold or lld)

On `x86_64-unknown-linux-gnu`, `rustc` 1.90 and later already links with `lld` by default. When linking still dominates incremental builds, select `mold` (fastest on Linux) through the clang driver:

```toml
# .cargo/config.toml
[target.x86_64-unknown-linux-gnu]
linker = "clang"
rustflags = ["-C", "link-arg=-fuse-ld=mold"]
```

For a target or older toolchain that does not default to `lld`, you can substitute `-fuse-ld=lld`. For either linker, report the system package install command rather than running it.

## Debug info and incremental flags

- `debug = "line-tables-only"` in `[profile.dev]` emits line tables only; `debug = 1` (`"limited"`) also emits module-level info, without types or variables.
- `split-debuginfo = "unpacked"` shrinks linker input on supported platforms.
- `CARGO_INCREMENTAL=0` can beat incremental tracking on clean CI builds.
