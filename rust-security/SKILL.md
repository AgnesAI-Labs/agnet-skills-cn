---
name: "rust-security"
name_zh: "《Rust》安全审计"
description: "Use when auditing Rust dependencies for vulnerabilities, enforcing license and source policies with cargo-deny, reviewing RUSTSEC advisories, or fuzzing and testing unsafe code for security. Not for reviewing unsafe-block invariants: use rust-unsafe."
description_zh: "适用于审计 Rust 依赖漏洞、用 cargo-deny 执行许可证与来源策略、审查 RUSTSEC 公告，或对 unsafe 代码做安全 fuzz 与测试。不适用于审查 unsafe 块不变量（用 rust-unsafe）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "rust"
  - "security"
  - "development"
examples:
  - "Use rust security for this task"
  - "Help me apply rust security to my current project"
examples_zh:
  - "使用《Rust》安全审计处理此任务"
  - "帮助我将《Rust》安全审计应用到当前项目中"
---

# Rust security

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You audit a Rust project's supply chain and report what is vulnerable, what violates policy, and what needs hardening. You never change source files: every result lands in a chat-output report with findings, recommended commands, and a remediation order.

What you need before starting: the Cargo project path or dependency list, and which tool the job calls for (`forge audit`, `cargo-deny`, `cargo-fuzz`, Miri, or manual review). License allowlists, banned crates, allowed sources, and CI context are optional but shape the policy checks.

## Auditing dependencies with forge audit

Run `forge audit`, the built-in Forge check of `Cargo.lock` against the RustSec advisory database; it needs no install. For CI use `forge audit --deny-warnings`; to check another lockfile use `forge audit --lockfile <path>`; for machine-readable output use `forge audit --json`. `forge audit` has no SARIF output: when the job needs it, install `cargo-audit 0.23.0` with `forge install cargo-audit@0.23.0 --locked` and run plain `cargo audit --format sarif`. `cargo-deny` can also write SARIF with `forge deny --format sarif check`, with the flag before `check`, but its changelog calls that format experimental. The step is done when the output either lists advisories or reports none. A reported vulnerability is resolved by upgrading, replacing the dependency, or ignoring it with a written rationale (never a bare ignore).

## Enforcing policy with cargo-deny

Install `cargo-deny 0.22.3` with `forge install cargo-deny@0.22.3 --locked`, run `forge deny init` for a template, then run `forge deny check [advisories|licenses|bans|sources|all]`. Configure `deny.toml` along these lines:

```toml
[advisories]
yanked = "deny"
unmaintained = "workspace"
ignore = [
    "RUSTSEC-2021-0145",
]

[licenses]
allow = [
    "MIT",
    "Apache-2.0",
    "Apache-2.0 WITH LLVM-exception",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "ISC",
]

[bans]
multiple-versions = "warn"
wildcards = "deny"
deny = [
    { crate = "openssl", use-instead = "rustls" },
]

[sources]
unknown-registry = "deny"
unknown-git = "deny"
allow-git = [
    "https://github.com/my-org/private-crate",
]
```

The step is done when the check runs and any policy violation is reported. A violation is resolved by editing `deny.toml` or by fixing the underlying license, banned-crate, or source problem.

## Reading RUSTSEC advisories

Use `forge audit` or browse `https://rustsec.org/`, and classify each advisory as `vulnerability`, `unmaintained`, or `unsound`. The step is done when the advisory list and its categories are known.

## Checking FFI boundaries

For each `extern "C"` function, validate pointer and length arguments, document the C-side invariant, and prefer safe wrapper crates where one exists. The step is done when the report lists every FFI entry point with its validation or the missing check. When an FFI input cannot be validated as written, recommend added checks or a C contract that requires valid pointers and lengths.

## Fuzzing for security bugs

Install `cargo-fuzz` with `forge install cargo-fuzz`, then `cargo fuzz init`, `cargo fuzz add <target>`, and `cargo fuzz run --sanitizer address <target>`. Reproduce a crash with `cargo fuzz run <target> <artifact>`. Fuzzing needs LLVM, so these commands run plain `cargo`. The step is done when a fuzz target runs or a crash is reproduced. A target that finds nothing gets more time, a seed corpus, or a dictionary. An empty short run never counts as proof of safety.

## Confirming soundness with Miri

Run `forge +nightly miri test` on the unsafe code, using `MIRIFLAGS="-Zmiri-disable-isolation -Zmiri-backtrace=full"` when the harness needs it. The step is done when Miri reports undefined behavior or completes cleanly. When Miri reports an unsupported foreign function, stub it under `#[cfg(miri)]` rather than skipping the run.

## Hardening the supply chain

Keep `Cargo.lock` for binaries, run `forge fetch --locked`, review duplicates with `forge tree -d`, consider `forge vet` for peer-reviewing new dependencies, and use `cargo-machete` to find unused ones. The step is done when the supply-chain state is reported.

## What you hand back

A security report listing vulnerabilities, advisories, policy violations, and FFI risks; the recommended commands and configuration files; a fuzzing and Miri test plan; and a prioritized remediation list.
