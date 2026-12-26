# Elixir practices

Grounded on 2026-12-12.

Code review and public API design practices for Elixir `1.20` and Erlang/OTP `29`. Language picks and pre-`1.20` rewrites live in `SKILL.md`.

## API, OTP, and dependency review pairs

| Bad practice | Best practice | Failure caused |
| --- | --- | --- |
| Organizing pure domain functions behind a `GenServer` or `Agent` | Put pure logic in plain modules; spawn processes only for runtime state, concurrency, or fault isolation <https://hexdocs.pm/elixir/1.20.5/process-anti-patterns.html> | Serializes unrelated callers through one process mailbox bottleneck |
| Scattering `GenServer.call/3`, `GenServer.cast/2`, or `Agent.update/2` across modules | Expose a single client API module that wraps all messages to the process <https://hexdocs.pm/elixir/1.20.5/process-anti-patterns.html> | Couples callers to internal message formats and lets callers store inconsistent state shapes |
| Flattening error handling from many `with` steps into one complex `else` block | Normalize error tuples in private helper functions so `with` handles only the happy path <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> | Obscures which `<-` clause failed and causes overlapping error patterns |
| Using `try`/`rescue` around bang functions (`File.read!/1`) for expected errors | Return `{:ok, value}` or `{:error, reason}` (or `{:error, %MyError{}}` exception struct) for expected errors; keep `!` variants for scripts, tests, and invalid caller arguments <https://hexdocs.pm/elixir/1.20.5/design-anti-patterns.html> | Forces callers into exception control flow and hides expected failure modes |
| Reading required map keys with `map[:key]` or catching failures with a bare `_` clause | Use static `map.key` or pattern matching (`%{x: x, y: y}`) for required keys, `map[:key]` for optional keys, and explicit `{:error, reason}` clauses <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> | Propagates `nil` into distant crashes (`ArithmeticError`) and masks newly added return variants |
| Using truthy operators (`&&`, `||`, `!`) on boolean expressions or Erlang calls | Use strict boolean operators (`and`, `or`, `not`) <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> | Treats Erlang `:error` or `:undefined` atoms as truthy instead of failing fast |
| Options that change return types (`parse(s, discard_rest: true)`) or overlapping boolean flags (`admin: true, editor: true`) | Provide distinct functions per return type (`parse/1`, `parse_discard_rest/1`) and one atom option (`role: :admin \| :editor \| :default`) <https://hexdocs.pm/elixir/1.20.5/design-anti-patterns.html> | Confuses callers and compiler type inference, and creates hidden flag precedence |
| Grouping unrelated domain logic in one multi-clause function or extracting body-only fields across complex clause heads | Split unrelated operations into named functions, and match only dispatch/guard fields in multi-clause heads <https://hexdocs.pm/elixir/1.20.5/design-anti-patterns.html> <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> | Produces broad unreadable specs and hides which fields participate in clause dispatch |
| Defining structs with 32 or more fields | Keep structs under 32 fields by nesting optional or rarely read fields into sub-structs or maps <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> | BEAM switches maps at 32+ keys from shared-key flat maps to hash maps, raising memory usage and disabling compile-time key-tuple sharing |
| Configuring libraries via global `Application.get_env/3`, or reading `System.fetch_env!/1` in `config/config.exs` | Accept options as function arguments or supervisor child-spec args in libraries; read runtime env vars in `config/runtime.exs` without referencing `Mix` <https://hexdocs.pm/elixir/1.20.5/design-anti-patterns.html> <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Release.html> | Prevents two apps in one VM from configuring a library differently, and freezes build-host env vars into releases |
| Introducing transitive compile-time dependencies via module-body calls, `use` instead of `import`, or unexpanded macro args | Keep calls inside function bodies, use `Macro.expand_literals/2` in macros that store runtime module refs, prefer `alias`/`import` over `use`, and inspect with `mix xref graph --format cycles --label compile-connected` <https://hexdocs.pm/elixir/1.20.5/macro-anti-patterns.html> <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Xref.html> | Editing one leaf module triggers large transitive recompilation cascades |
| Defining library modules outside the package namespace, or pinning `== 1.2.3` / `~> 1.2.3` on `>= 1.0` Hex deps | Prefix all modules with the package name (`PlugAuth` for `:plug_auth`), require `"~> 1.2"` (or `"~> 1.2 and >= 1.2.1"`, `"~> 0.1.2"` pre-1.0), and check optional deps via `mix compile --no-optional-deps --warnings-as-errors` <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> <https://hexdocs.pm/elixir/1.20.5/library-guidelines.html> | Causes BEAM module-name clashes across packages and blocks downstream minor/security upgrades |

## Normalized `with` and enforced struct shape

```elixir
defmodule MyApp.Order do
  @enforce_keys [:id, :status]
  defstruct [:id, :status, metadata: %{}]
  def decode(raw) do
    with {:ok, map} <- JSON.decode(raw), {:ok, status} <- parse_status(map["status"]), do: {:ok, %__MODULE__{id: map["id"], status: status}}
  end
  defp parse_status("open"), do: {:ok, :open}
  defp parse_status(_), do: {:error, :invalid_status}
end
```

## Sources

- <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> (complex `else` in `with`, clause extractions, non-assertive map access, non-assertive pattern matching, non-assertive truthiness, 32-field struct threshold, namespace trespassing)
- <https://hexdocs.pm/elixir/1.20.5/design-anti-patterns.html> (alternative return types, boolean obsession, exceptions for control flow, unrelated multi-clause functions, application config in libraries)
- <https://hexdocs.pm/elixir/1.20.5/process-anti-patterns.html> (code organization by process, scattered process interfaces)
- <https://hexdocs.pm/elixir/1.20.5/macro-anti-patterns.html> (compile-time dependencies, `Macro.expand_literals/2`, `use` vs `import`, unnecessary macros)
- <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Xref.html> (`mix xref graph --format cycles --label compile-connected`, `mix xref trace`)
- <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Release.html> (`config/config.exs` vs `config/runtime.exs`, no `Mix` in releases)
- <https://hexdocs.pm/elixir/1.20.5/library-guidelines.html> (Hex dependency requirements `"~> x.y"`, `"~> 1.2 and >= 1.2.1"`, `--no-optional-deps`)
