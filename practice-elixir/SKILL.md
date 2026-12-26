---
name: "practice-elixir"
name_zh: "《Elixir》开发实践"
description: "Use when writing, reviewing, or refactoring Elixir code on the current stable line. Routes the work through the compiler type checker, ExUnit, and Mix gates. Not for Erlang-only modules or asset pipelines."
description_zh: "适用于在当前稳定版本线上编写、审查或重构 Elixir 代码，并通过编译器类型检查、ExUnit 与 Mix 门禁推进工作。不适用于仅 Erlang 模块或资源管线。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "elixir"
  - "development"
examples:
  - "Use practice elixir for this task"
  - "Help me apply practice elixir to my current project"
examples_zh:
  - "使用《Elixir》开发实践处理此任务"
  - "帮助我将《Elixir》开发实践应用到当前项目中"
---

# Elixir practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Write and review Elixir against the `1.20` compiler type checker, current standard library replacements, and Mix gates instead of pre-`1.18` forms.

## Before you write

Read the project's pins and config first: `mix.exs` (`elixir:` requirement, `def cli`, `aliases`, `deps`), `.tool-versions` or container image, `.formatter.exs`, `config/config.exs`, `config/runtime.exs`, and `mix.lock`. The project's pinned version and existing tools win; never raise a pin or migrate tools unless asked. `config/runtime.exs` does not support imports, so keep it self-contained.

Grounded on 2026-12-12 against Elixir `1.20.5` and Erlang/OTP `29.2`.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| Compiler gradual set-theoretic checker (`mix compile --warnings-as-errors`) | `Dialyzer` as the default gate | first-party, on by default, checks calls and clauses across dependencies without annotations; keep `Dialyxir` for `@spec` audits |
| Built-in `JSON` module | `Jason` | in the standard library since `1.18`; add `Jason` only when a project already pins it |
| `Req` | `Tesla`, `HTTPoison` | single client with redirects, retries, JSON, and `Req.Test` plugs |
| `Bandit` | `Cowboy` | pure-Elixir Plug server with HTTP/2 and the `mix phx.new` default adapter |
| `StreamData` with `ExUnitProperties` | `PropCheck` | pure-Elixir generators with shrinking inside `ExUnit` and wider Hex adoption |
| `Credo` (`only: [:dev, :test], runtime: false`) | `Dogma` | maintained linter; `Dogma` stalled at `0.1.16` in 2018 |
| `Oban` | hand-rolled `GenServer` queues | database-backed jobs with uniqueness, cron, retries, and retained history |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| Plain `mix compile` as the type gate | `mix compile --warnings-as-errors` (type mismatches and dead clauses warn by default) | `1.20` |
| `unless cond do` | `if !cond do` (`mix format --migrate` rewrites it) | `1.18` |
| `'abc'` charlist quotes | `~c"abc"` (`mix format --migrate` rewrites it) | `1.18` |
| `Jason` for new JSON code | `JSON.decode/1` and `JSON.encode_to_iodata!/1` | `1.18` |
| `List.zip/1` | `Enum.zip/1` | `1.18` |
| `Tuple.append/2` | `Tuple.insert_at/3` | `1.18` |
| `Module.eval_quoted/3` | `Code.eval_quoted/3` | `1.18` |
| `mix cmd --app app` | `mix do --app app` | `1.18` |
| `:warnings_as_errors` in `elixirc_options` | `--warnings-as-errors` flag on `mix compile` or `mix test` | `1.18` |
| `<%#` comments in `EEx` | `<%!--` or `<% #` | `1.18` |
| Recursive variable definitions in patterns (`def foo(x = {:ok, y}, x = y)`) | non-recursive pattern bindings | `1.18`, compile error |
| `%URI{uri | path: x}` with no struct match | `%URI{} = uri = ...` first, or `%{uri | path: x}` | `1.19` |
| Third callback argument to `File.cp/3` and `File.cp_r/3` | `on_conflict: callback` option | `1.19` |
| `mix do foo, bar` | `mix do foo + bar` | `1.19` |
| `:default_task`, `:preferred_cli_env`, `:preferred_cli_target` in `project/0` | `def cli` with `:default_task`, `:preferred_envs`, `:preferred_targets` | `1.19` |
| `Node.start(name, host)` positional forms | `Node.start(name, opts)` with a keyword list | `1.19`, soft, no warnings |
| Regex as a `defstruct` default | build the struct in `new/0` on OTP `28` and later | `1.19` |
| `xref: [exclude: ...]` in `mix.exs` | `elixirc_options: [no_warn_undefined: ...]` | `1.20` |
| `Kernel.ParallelCompiler.async/1` | `Kernel.ParallelCompiler.pmap/2` | `1.20` |
| `File.stream!(path, modes, lines)` | `File.stream!(path, lines, modes)` | `1.20` |
| `<<x::size(var)>>` | `<<x::size(^var)>>` | `1.20`, hard deprecation |
| `Logger.enable/1` and `Logger.disable/1` | `Logger.put_process_level/2` and `Logger.delete_process_level/1` | `1.20` |
| `Logger` backends | `:logger` handlers attached with `Logger.add_handlers/1` | `1.20` |

- Compiler type inference (`1.20`): checks patterns, guards, clauses, anonymous functions (since `1.19`), protocol dispatch (since `1.19`; interpolating a `Range` or running `for` over a `Date` warns), and map operations. User-written type annotations do not exist yet; `@spec` and `@type` stay documentation checked by `Dialyzer`. `dynamic()` is a range (`dynamic(integer())` still warns where integers are rejected).
- Formatting: `.heex` templates require the `Phoenix.LiveView.HTMLFormatter` plugin in `.formatter.exs`. `mix format --migrate` rewrites deprecated AST forms such as `unless` and legacy charlists; run it on its own commit and review the diff because it is unsafe for heavy macro code.
- Dependency audits: acknowledge non-applicable `mix hex.audit` findings in the `:hex` section of `mix.exs` with `ignore_advisories` or `ignore_retirements`, never by editing `mix.lock`.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each gate under `timeout`, and prefer the project's `mix.exs` aliases when they exist. Run `credo` and `dialyzer` only when the project lists `credo` or `dialyxir`.

```bash
timeout 300 mix format --check-formatted
timeout 600 mix compile --warnings-as-errors
timeout 600 mix credo
timeout 1800 mix dialyzer
MIX_ENV=test timeout 900 mix do compile --warnings-as-errors + test --warnings-as-errors
timeout 300 mix deps.unlock --check-unused
timeout 300 mix hex.audit
```

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
| --- | --- |
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task pins a package or Elixir/OTP version, or checks a release or support date |
