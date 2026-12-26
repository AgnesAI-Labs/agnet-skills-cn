---
name: "practice-gleam"
name_zh: "《Gleam》开发实践"
description: "Use when writing, reviewing, or refactoring Gleam code on the Erlang or JavaScript target, covering module design, Result error types, gleeunit tests, and Hex dependencies. Not for Erlang or Elixir source in the same application."
description_zh: "适用于在 Erlang 或 JavaScript 目标上编写、审查或重构 Gleam 代码，覆盖模块设计、Result 错误类型、gleeunit 测试与 Hex 依赖。不适用于同一应用中的 Erlang 或 Elixir 源码。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "gleam"
  - "development"
examples:
  - "Use practice gleam for this task"
  - "Help me apply practice gleam to my current project"
examples_zh:
  - "使用《Gleam》开发实践处理此任务"
  - "帮助我将《Gleam》开发实践应用到当前项目中"
---

# Gleam practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Write and review Gleam against compiler `1.19` and `gleam_stdlib` `1.3` instead of removed pre-`1.0` standard library APIs.

## Before you write

Read `gleam.toml` (`name`, `version`, `gleam` requirement, `target`, `[dependencies]`, `[dev_dependencies]`, `[javascript]`, `[tools.*]`), `manifest.toml`, `src/`, `dev/`, `test/`, and `.github/workflows/test.yml`. The project's pinned version, target, and existing tools win; never raise a pin or migrate tools unless asked. `gleam.toml` uses TOML `1.1`, extra tool config goes under `[tools.<name>]` (no standalone tool config files), and modules under `src/<package>/internal` are internal by default.

Grounded on 2026-12-12 against Gleam `1.19.2`, `gleam_stdlib` `1.3.1`, and Erlang/OTP `29`.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| `glinter` | compiler warnings alone | rejects `panic` and `todo` by default, and flags discarded results, `Result(x, String)`, `echo`, and `string.inspect` |
| `qcheck` | hand-rolled random loops | property generators (`qcheck.given`) with integrated shrinking |
| Official `gleam_*` packages (`gleam_time`, `gleam_json`, `gleam_http`, `gleam_erlang`, `gleam_otp`, `gleam_javascript`) | per-project reimplementations | named in the Gleam conventions document as the shared foundation |
| `wisp` on `mist` | hand-rolled socket and routing code | maintained web framework and HTTP server on Hex |
| `simplifile`, `argv`, `envoy` | per-project FFI for files, CLI args, and env vars | maintained cross-target packages used in official Gleam docs |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `list.range(1, 10)` | `int.range(from: 1, to: 11, with: acc, run: fn(a, i) { ... })` (`to` is exclusive) | removed in `gleam_stdlib` `0.71.0` |
| `result.then(value, fun)` | `result.try(value, fun)` | removed in `gleam_stdlib` `0.68.0` |
| `result.unwrap_both(result)` | explicit `case` on `Ok` and `Error` | removed in `gleam_stdlib` `0.68.0` |
| `function.tap(value, fun)` | thread through `result.map` or a named binding | removed in `gleam_stdlib` `0.68.0` |
| `import gleam/iterator` | `import gleam/yielder` (`gleam_yielder` package) | removed in `gleam_stdlib` `0.50.0` |
| `import gleam/regex` | `import gleam/regexp` (`gleam_regexp` package) | removed in `gleam_stdlib` `0.50.0` |
| `import gleam/queue` | `import gleam/deque` (`gleam_deque` package) | removed in `gleam_stdlib` `0.50.0` |
| `string.byte_size(text)` | `string.code_unit_size(text)` (or `bit_array.from_string` + `bit_array.byte_size` for UTF-8 bytes) | deprecated in `gleam_stdlib` `1.3.0` |
| `dynamic` decoder combinators (`decode3`, etc.) | `gleam/dynamic/decode` functions | removed in `gleam_stdlib` `0.60.0` |
| `dynamic.from(value)` | typed constructors (`dynamic.string`, `dynamic.int`, etc.) | removed in `gleam_stdlib` `0.61.0` |
| `one \|> two(three)` meaning `two(three)(one)` | `one \|> two(three)()` | deprecated in Gleam `1.18` |
| `todo` disallowed in constant expressions | `todo` allowed in constants; `gleam export escript` bundles a BEAM executable | Gleam `1.17` |
| Fieldless custom-type variants allocated per use on JavaScript | compile to singletons on JavaScript | Gleam `1.18` |
| `.erl` files emitted by the Erlang target | compiler emits Erlang abstract forms (stack traces point to Gleam lines); `gleam compile-package --no-beam` writes Erlang source and produces no `.app` file | Gleam `1.19` |
| `--out` required on `gleam export package-information` and `package-interface` | omit `--out` to print JSON to stdout; literal lists are built through an optimised path on JavaScript | Gleam `1.19` |

- `string_builder` and `bytes_builder` are also removed; do not reintroduce them.
- Namespace and naming: place every module inside `src/<package>/` (two packages sharing a top-level module name fail to compile together). Write acronyms as one word (`Json`, not `JSON`), because BEAM derives module names from casing (`JSON` becomes `j_s_o_n`). Keep module names singular (`app/invoice`), import functions qualified (`list.map`), and avoid splitting one API into `client`, `config`, `decode`, `error`, `parser`, `types`.
- Guards and early returns: `case` `if` guards cannot call functions and do not prove exhaustiveness without an unguarded fallback. Use `use <- bool.guard(when:, return:)` for boolean early returns (`glinter` flags boolean `case` under `prefer_guard_clause`).
- Tests and runtimes: put tests in `test/<package>_test.gleam` with `pub fn main() -> Nil { gleeunit.main() }` and name each test `pub fn ..._test()`, because `gleam test` calls that module's `main` while `gleeunit.main()` discovers every `*_test` function in `test/`. Assert with `assert a == b` (prints both sides on failure). Deno needs read access to `gleam.toml`, `test`, and `build` under `[javascript.deno]`, unconfirmed on 2026-12-12.
- CLI and linter traps: `gleam check` has no `--warnings-as-errors` flag (use `gleam build --warnings-as-errors`). `gleam shell` starts an Erlang REPL requiring Erlang syntax. `glinter` runs after a successful build (`gleam run -m glinter`), exits non-zero only on errors (`avoid_panic`, `avoid_todo`), and warns on `assert_ok_pattern`, `thrown_away_error`, `discarded_result`, `error_context_lost`, `stringly_typed_error`, `missing_type_annotation`, `echo`, and `string.inspect`; configure rules under `[tools.glinter.rules]` and suppress with `// nolint:` on its own line above (`nolint_inline` and `nolint_unused` warn).
- Externals: declare an opaque external type with no constructors (`pub type Buffer`), not `Dynamic`; the compiler trusts `@external` annotations without checking them.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under `timeout`, and prefer the project's own script or workflow step when one exists. Add `timeout 300 gleam test --target javascript` when the package compiles to JavaScript, and run `glinter` when the project lists it.

```bash
timeout 300 gleam format --check src test
timeout 300 gleam build --warnings-as-errors
timeout 300 gleam test
```

```bash
# Only run when the project lists glinter
timeout 300 gleam run -m glinter
```

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task refreshes this skill's version facts or checks where a fact came from |
