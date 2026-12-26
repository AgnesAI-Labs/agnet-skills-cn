# Clippy and linting discipline
Grounded on 2026-12-12.

Clippy provides static analysis beyond standard compiler diagnostics, identifying performance hazards, non-idiomatic constructs, redundant allocations, and subtle concurrency or safety bugs.

Verify that Clippy is installed for the active toolchain:

```shell
forge clippy -V
```

A successful version query confirms the component is present, not that the codebase passes its lints. If the component is missing from your toolchain, install it:

```shell
rustup component add clippy
```

Official reference documentation is available at the [Clippy Usage Guide](https://doc.rust-lang.org/clippy/usage.html).

## Standard Clippy invocations

Prefer the repository's native verification gate (e.g., `forge xtask lint`, `just lint`, or project-specific CI check scripts) whenever available to exercise the exact targets and feature flags tested in continuous integration.

When invoking Clippy directly, each flag of the fallback command in SKILL.md does one job:

- `--workspace`: checks every member package. Without it, a workspace root selects `workspace.default-members` when set; otherwise a virtual workspace already selects every member, and a non-virtual workspace selects only the root crate.
- `--all-targets`: checks library targets, binaries, tests, benchmarks, and examples.
- `--locked`: fails when `Cargo.lock` is missing or Cargo would need to change it.
- `-D warnings`: elevates all warnings to fatal compiler errors.

Feature flag considerations:
- Use `--all-features` only when all feature flags across the workspace are mutually compatible. Do not assume `--all-features` selects every workspace member by itself; it enables all features for selected packages.
- If workspace crates contain mutually exclusive features or platform-specific feature combinations, run Clippy against explicitly supported target and feature combinations rather than a blanket `--all-features`.

Optional additions for stricter verification:

- `-- -W clippy::pedantic`: enables opinionated style, documentation, and structural lints.
- `-- -W clippy::nursery`: checks experimental lints under active development.
- Automation: integrate the repo-native gate into CI pipelines, `xtask`, Justfile, or Makefile recipes.

## Critical Clippy lints

| Lint | Category | Rationale | Documentation |
| --- | --- | --- | --- |
| `redundant_clone` | Nursery | Detects unnecessary `.clone()` operations when borrowed references or ownership transfer suffice. | [redundant_clone](https://rust-lang.github.io/rust-clippy/master/#redundant_clone) |
| `needless_borrow` | Style | Checks for address-of operations (`&`) that the compiler dereferences immediately. | [needless_borrow](https://rust-lang.github.io/rust-clippy/master/#needless_borrow) |
| `map_unwrap_or` / `unnecessary_map_or` | Pedantic / Style | `map_unwrap_or` flags `.map(f).unwrap_or(a)` on `Option` and `Result` and suggests `map_or`; `unnecessary_map_or` flags `map_or` calls that only test equality or a variant, such as an equality test inside `map_or(false, ...)`, and suggests `opt == Some(5)`, `is_none_or`, `is_ok`, or `is_err`. | [map_unwrap_or](https://rust-lang.github.io/rust-clippy/master/#map_unwrap_or), [unnecessary_map_or](https://rust-lang.github.io/rust-clippy/master/#unnecessary_map_or) |
| `manual_ok_or` | Style | Suggests `.ok_or()` or `.ok_or_else()` instead of verbose `match` blocks on `Option`. | [manual_ok_or](https://rust-lang.github.io/rust-clippy/master/#manual_ok_or) |
| `large_enum_variant` | Perf | Warns when a single variant inflates the memory footprint of an enum. Suggests heap-indirection via `Box`. | [large_enum_variant](https://rust-lang.github.io/rust-clippy/master/#large_enum_variant) |
| `unnecessary_wraps` | Pedantic | Checks for private functions that only return `Ok` or `Some`. | [unnecessary_wraps](https://rust-lang.github.io/rust-clippy/master/#unnecessary_wraps) |
| `clone_on_copy` | Complexity | Flags `.clone()` calls on types that implement `Copy`, where copying occurs implicitly. | [clone_on_copy](https://rust-lang.github.io/rust-clippy/master/#clone_on_copy) |
| `needless_collect` | Nursery | Prevents eagerly collecting an iterator into an allocated collection (`Vec`) when intermediate consumption suffices. | [needless_collect](https://rust-lang.github.io/rust-clippy/master/#needless_collect) |
| `undocumented_unsafe_blocks` | Restriction | Enforces that every `unsafe` block is preceded by a `// SAFETY:` comment justifying why invariants are upheld. | [undocumented_unsafe_blocks](https://rust-lang.github.io/rust-clippy/master/#undocumented_unsafe_blocks) |
| `missing_safety_doc` | Style | Enforces explicit `# Safety` sections in rustdoc comments on public `unsafe fn` items. | [missing_safety_doc](https://rust-lang.github.io/rust-clippy/master/#missing_safety_doc) |

## Warning suppression discipline

Do not silence lints indiscriminately. Suppress a lint only when:

1. The underlying architectural invariant or tradeoff is understood and documented.
2. The suppression is scoped to the smallest possible item or block rather than a whole module or crate.
3. You prefer `#[expect(clippy::lint_name)]` over `#[allow(clippy::lint_name)]`. Unlike `allow`, `expect` emits a warning when the lint no longer fires, preventing obsolete suppressions from surviving unnoticed.

### Tradeoff example: large enum variants

When pattern-matching dispatch throughput outweighs stack allocation size, document the decision directly on the type:

```rust
#[expect(clippy::large_enum_variant, reason = "match performance outweighs variant footprint")]
enum Message {
    Code(u8),
    Content([u8; 1024]),
}
```

When memory efficiency is preferred, introduce heap indirection with `Box`. The variant size drops to pointer width and no suppression is needed:

```rust
enum Message {
    Code(u8),
    Content(Box<[u8; 1024]>),
}
```

### Managing false positives

When Clippy raises a false positive:

1. Attempt to refactor the code to eliminate the ambiguity or anti-pattern cleanly.
2. If refactoring introduces unnecessary complexity, apply a localized `#[expect(clippy::lint_name, reason = "...")]` with a concise explanation.
3. Avoid crate-wide or module-wide `#![allow(...)]` declarations. Never use generic rationales like "framework architecture" to justify blanket lint suppressions; every suppression must cite a concrete, verified technical constraint and be scoped as narrowly as possible.

## Workspace and package lint configuration

Declare lints centrally in `Cargo.toml`. When configuring lints, priority determines precedence (higher numbers take precedence over lower numbers).

Lint groups (such as `all`, `pedantic`, or `nursery`) must have a lower priority than individual lint overrides so that specific rules can override group defaults. By convention, assign lower or negative priorities to lint groups (e.g., `priority = -1`) and higher priorities to specific overrides (e.g., `priority = 1` or default `0`).

Package configuration:

```toml
[lints.rust]
future_incompatible = "warn"
nonstandard_style = "deny"

[lints.clippy]
all = { level = "deny", priority = -1 }
pedantic = { level = "warn", priority = -2 }
redundant_clone = { level = "deny", priority = 1 }
undocumented_unsafe_blocks = { level = "deny", priority = 1 }
manual_while_let_some = { level = "deny", priority = 1 }
```

Workspace configuration:

```toml
[workspace.lints.rust]
future_incompatible = "warn"
nonstandard_style = "deny"

[workspace.lints.clippy]
all = { level = "deny", priority = -1 }
pedantic = { level = "warn", priority = -2 }
redundant_clone = { level = "deny", priority = 1 }
undocumented_unsafe_blocks = { level = "deny", priority = 1 }
manual_while_let_some = { level = "deny", priority = 1 }
```

Workspace members then inherit the shared configuration:

```toml
[lints]
workspace = true
```

## Sources
https://doc.rust-lang.org/clippy/index.html
https://clippy.rust-lang.org/stable/index.html
https://github.com/rust-lang/rust-clippy
https://doc.rust-lang.org/cargo/commands/cargo-check.html
https://doc.rust-lang.org/cargo/reference/manifest.html#the-lints-section
https://doc.rust-lang.org/reference/attributes/diagnostics.html
