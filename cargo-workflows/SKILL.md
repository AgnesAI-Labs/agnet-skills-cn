---
name: "cargo-workflows"
name_zh: "《Cargo》工作流"
description: "Use when managing Cargo workspaces, feature flags, build scripts, CI caching, dependency auditing, or Cargo.lock with Rust."
description_zh: "适用于管理 Rust 的 Cargo workspace、feature flag、构建脚本、CI 缓存、依赖审计或 Cargo.lock 时。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "cargo"
  - "workflows"
  - "development"
examples:
  - "Use cargo workflows for this task"
  - "Help me apply cargo workflows to my current project"
examples_zh:
  - "使用《Cargo》工作流处理此任务"
  - "帮助我将《Cargo》工作流应用到当前项目中"
---

# Cargo workflows

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You maintain the Cargo side of a Rust project: workspaces, additive features, build scripts that rerun only when inputs change, CI caching, nextest runs, dependency audits, and the lockfile. You write only local files the user names (`Cargo.toml`, `build.rs`, `Cargo.lock`, CI workflow files, report files), which rollback covers through `git checkout --`, `git reset`, or `rm` for new reports. Nothing here mutates anything remote. The job is done when the requested workflow builds or runs cleanly, or when the failing command and its cause are reported.

What you need before starting:

- Project path, required: the workspace root or member crate.
- Task, required: workspace setup, feature flags, build script, CI caching, `forge nextest`, dependency audit, or `Cargo.lock` management.
- Rust version, optional: defaults to 1.100.1 with edition 2024.
- Target crate or feature names, optional: used for scoped builds, tests, and updates.
- CI platform, optional: GitHub Actions, GitLab CI, or local runner.

## Running Cargo through forge

Run Cargo commands as `forge <command>` by default. `forge` runs the real Cargo with the Forge backend and a shared build store, and passes `cargo-*` plugins through unchanged. Use plain `cargo` whenever `forge` does not work well for the task (it is not installed, `forge doctor` fails, a build or a test fails or behaves differently under it, or a built-in such as `audit`, `outdated`, `watch`, `bloat`, or `dist` shadows the Cargo plugin you need) and whenever the build needs LLVM, such as a sanitizer build. An existing script or CI job that pins `cargo` changes only on request.

## Finding the toolchain and the workspace root

Run `rustc --version` and `forge --version`, then locate the workspace root by finding the `Cargo.toml` that holds `[workspace]` or the root package. This step is done when the toolchain version and the workspace root are known.

## Setting up workspaces and feature flags

For workspace setup, create or edit the root `Cargo.toml` with `[workspace]`, `members`, `resolver = "3"`, `[workspace.dependencies]`, and `[workspace.package]`, and have members inherit with `version.workspace = true` and `edition.workspace = true`. Read `references/workspace-patterns.md` when you need an example of inherited workspace dependencies, feature resolution, a virtual manifest, path, registry or Git dependencies, per-member build commands, lockfile commands, a CI matrix, a minimum supported Rust version, or the manifest and commands for publishing a crate. This step is done when `forge check --workspace` succeeds. When the workspace will not build, check the `members` paths, the resolver, and missing `Cargo.toml` files, fix, and rerun.

For feature flags, configure `[features]` in the member `Cargo.toml`, keep features additive, use `dep:optional_dep` syntax for optional dependencies, and set `resolver = "3"` (or `"2"` on an edition 2021 workspace). Verify with `forge check --no-default-features` and `forge check --all-features`. This step is done when the requested feature combinations build cleanly. When feature unification leaks across the workspace, confirm `resolver = "3"` (or `"2"` on an edition 2021 workspace), split dev and prod feature edges, and inspect with `forge tree -e features`.

## Writing build scripts that rerun only when they should

Add or edit `build.rs` at the crate root, emitting `cargo:rerun-if-changed=...`, `cargo:rustc-link-lib`, `cargo:rustc-link-search`, `cargo:rustc-cfg`, `cargo:rustc-env`, and `cargo:warning` directives. This step is done when `forge build` reruns the script only when inputs change and the crate links or generates correctly. When the script reruns too often, add a `cargo:rerun-if-changed` line for every input file and environment variable.

## Caching CI and running nextest

For CI caching, configure `Swatinem/rust-cache@v2` or `actions/cache@v6` (Node 24 runtime; self-hosted runners need 2.327.1 or newer) to cache `~/.cargo/registry` and `target/`, and set `[profile.release] incremental = false` when release builds must stay deterministic. This step is done when CI logs show cache hits and build times are stable. On cache misses, verify the cache keys include `Cargo.lock` and that both `target/` and `~/.cargo` are restored. When CI builds with `forge`, cache the directory that `forge store path` prints (`~/.forge/store` by default) in place of `target/`, restore it in every run, and save it only from the default branch.

For test execution, install `cargo-nextest` 0.9.152 or newer and run `forge nextest run`, adding a `nextest.toml` with profiles for CI and local runs. This step is done when the tests pass under the chosen profile.

## Auditing dependencies and managing the lockfile

For dependency auditing, run `forge audit` (Forge's built-in RustSec check of `Cargo.lock`), `forge deny check` from `cargo-deny 0.22.3`, or `forge machete`, with `deny.toml` configured for licenses, duplicate versions, and banned crates. This step is done when the tool reports no blocking findings or names each one. When an audit blocks the build, address the advisory, add a rationale to `deny.toml`, or switch to an allowed license.

For lock management, keep `Cargo.lock` in version control for applications and binaries and omit it for libraries, using `forge generate-lockfile`, `forge update`, and `forge update -p <crate> --precise <version>`. This step is done when the lockfile matches the intended dependency versions. When an update touches unexpected crates, preview with `forge update --dry-run` and scope with `forge update -p <crate>`.

For one-off commands, run the matching `forge build`, `forge test`, `forge tree`, `forge expand`, or `forge package` invocation for the requested crate and features. This step is done when the command output confirms the requested state.

## Nested library lockfiles

When `cargo publish` or `forge publish` for a vendored or nested library crate rewrites `Cargo.lock` and rejects the dirty tree, compare the package version in the nested `Cargo.toml` and tracked `Cargo.lock` to diagnose release drift. Do not refresh the lockfile; it drifts again at the next release. Prove the Cargo behavior in disposable scratch with `forge package --no-verify`: the `.crate` must contain `Cargo.lock` while the source worktree does not gain one. Delete the tracked nested library lockfile, never the root `Cargo.lock` of an application or binary workspace. Add an invariant to the owning manifest, vendoring or release gate that rejects `Cargo.lock` inside vendored library roots; prefer a visible validation error over a `.gitignore` rule, because an ignored stale lockfile can bypass a clean-tree check and still be packaged. Prove fail-before on the stale lockfiles, prove pass-after after deletion, run `forge publish --dry-run --manifest-path <crate>/Cargo.toml` for each affected crate, and confirm the only upload-related warning is the intentional dry-run abort and no source `Cargo.lock` was recreated.

## Isolating the build environment

Before diagnosing a build that picked up its environment, keep the failing output intact and record the actual child working directory, tool path, relevant path settings, unset variables and concurrency. Compare against a clean shell at the same revision and distinguish an absent variable from an empty one; when using `env`, put every `-u NAME` before assignments. Check `HOME` and `CARGO_HOME` first after sourcing a scenario file, and restore the known original `HOME` or start a clean shell; never set or override Git identity to compensate, and compare `git config --global --get user.email` and cache paths with the clean shell. Source trusted scenario files only inside a subshell with their consumer.

A private `--target-dir` does not isolate fingerprints when `CARGO_BUILD_BUILD_DIR` or `build.build-dir` points elsewhere. Same-named temporary crates can reuse another probe's success. Run the conflicting probes concurrently, since a serial pass is not a control, and capture each child's directory, effective build path, stderr and Cargo JSON. Look for the invalid crate's `compiler-artifact` with `"fresh":true` in the shared directory, no error diagnostic and a successful `build-finished`. Repeat the same parallel probes with the shared setting still on the parent, giving each child a fresh private `--target-dir` and explicitly setting its `CARGO_BUILD_BUILD_DIR` to that path; unsetting the variable leaves file configuration in effect. Verify each child's effective build path, expect fresh dependency builds per probe and, in at least three parallel runs, require the invalid crate to fail with the intended diagnostic and the valid control to compile. Remove diagnostic logging and wrappers, save a labeled rerun with the changed settings, and report which failures disappeared, which remain and which checks did not run.

## Diagnosing the real paths before blaming the build

Record the effective Cargo configuration and environment before diagnosing build placement. When resource errors name a different filesystem from the expected target directory, inspect the actual intermediate, target, temporary, and wrapper-owned paths supported by the installed Cargo and tool versions. Diagnose capacity and inode exhaustion separately. Redirect only the implicated run-owned paths and never disable a wrapper without evidence it preserves the failing environment. Never delete another user's or another run's caches. For cross-crate signature changes, enumerate reverse consumers, tests, feature combinations, and target-gated callers, since owner-crate success alone never establishes workspace compatibility. For new-warning attribution, compare complete diagnostics from matched revisions, toolchains, features, targets, and lint settings without mutating the tree under validation. Compare diagnostic identity and meaning despite shifted locations, and include affected callers, macros, and generated code rather than only textual hits in touched files.

## What you hand back

- A configured `Cargo.toml`, workspace, `build.rs`, or CI file matching the task.
- A `Cargo.lock` when needed, with deterministic dependency versions.
- A `nextest.toml` or `deny.toml` configuration when requested.
- A chat report naming the commands run and any remaining advisories or cache metrics.
