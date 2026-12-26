# Elixir testing

Grounded on 2026-12-12.

ExUnit commands, property testing with `StreamData`, concurrent test helpers (`Mox`, `Req.Test`, `Ecto.Adapters.SQL.Sandbox`), and Elixir-specific test smells for Elixir `1.20`. Baseline test gate commands live in `SKILL.md`.

## Commands

```bash
mix test test/my_app/orders_test.exs:42
mix test --failed
mix test --stale
mix test --dry-run -n "refund"
mix test --repeat-until-failure 100 --max-failures 1
mix test --seed 646219
mix test --slowest 10 --slowest-modules 5
mix test --cover
```

- `FILE:LINE` runs the matching test or entire `describe` block; `--dry-run` and `-n` (`--name-pattern`) were added in `1.19` <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Test.html>.
- `--repeat-until-failure N --max-failures 1` hunts timing flakes inside one VM; `--seed N` reproduces both ExUnit test order and `StreamData` generator draws (`--seed 0` disables shuffling) <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Test.html> <https://hexdocs.pm/stream_data/ExUnitProperties.html>.
- `--cover` runs Erlang `:cover` with a default summary threshold of `90%`; `--trace` forces `--max-cases 1` and `:infinity` test timeout <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Test.html>.
- Property testing and generator fuzzing: `use ExUnitProperties` with `property` and `check all` (`max_runs:` defaults to `100`, `max_shrinking_steps:` defaults to `100`, `max_run_time:` caps duration; also works inside `doctest`). Elixir/OTP has no built-in coverage-guided binary fuzzer, so raise `max_runs` or `max_run_time` in `StreamData` for fuzz-style sweeps <https://hexdocs.pm/stream_data/ExUnitProperties.html>.

## Elixir-specific test smells

| Test smell | Why it fails on Elixir | Better form |
| --- | --- | --- |
| Calling `Process.sleep/1` to wait for async work | Races under host load and inflates suite time | Synchronize via `assert_receive/3` (defaults to `100` ms `assert_receive_timeout`), `Process.monitor/1` + `{:DOWN, ...}`, or `:sys.get_state/1` as a GenServer barrier <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.Assertions.html> <https://hexdocs.pm/elixir/1.20.5/GenServer.html> |
| Starting test processes with `MyServer.start_link/1` instead of `start_supervised!/1` | Processes leak past test exit, collide across tests, or fail shutdown ordering | Use `start_supervised!/2` for guaranteed reverse-order teardown before the next test starts (or `start_link_supervised!/2` when child crashes must fail the test immediately; both propagate `$callers` since `1.17`) <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.Callbacks.html> |
| Registering fixed module atom names (`name: MyServer`) in `async: true` tests | Parallel test modules collide with `{:error, {:already_started, pid}}` or share state | Accept a `:name` option in `start_link/1` and pass `name: nil` or a unique name per test <https://hexdocs.pm/elixir/1.20.5/GenServer.html> |
| Mutating `Application.put_env/3`, global `Logger.level/0`, or asserting exact `capture_io(:stderr, ...)` / `capture_log` in `async: true` tests | Application env, `:stderr`, and global logger level are VM-wide; concurrent tests interleave output into `:stderr` and `capture_log` <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.CaptureIO.html> <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.CaptureLog.html> | Pass config via options; use `capture_io/1` on `:stdio` (async-safe), assert partial matches with `=~` on `capture_log` / `:stderr`, or set `async: false` |
| Patching concrete modules globally in tests | Global module replacement breaks `async: true` and hides contract drift | Define a `@behaviour` and use `Mox.defmock/2` + `setup :verify_on_exit!` (private per-process expectations, `$callers`-aware), and stub HTTP with `Req.Test.stub/2` / `Req.Test.expect/3` <https://hexdocs.pm/mox/Mox.html> <https://hexdocs.pm/req/Req.Test.html> |
| Hardcoding unique DB values in `async: true` Ecto sandbox tests, or running async sandbox tests on MySQL | Concurrent PostgreSQL inserts on the same unique key lock or deadlock; MySQL deadlocks under concurrent sandbox transactions <https://hexdocs.pm/ecto_sql/Ecto.Adapters.SQL.Sandbox.html> | Generate unique columns with `System.unique_integer([:positive])`, disable `async: true` on MySQL, and run `Repo.query!("SET CONSTRAINTS ALL IMMEDIATE")` to verify deferred PostgreSQL constraints inside rolled-back tests |
| Writing `assert nil = expr()` or `refute {:ok, _} = expr()` | `assert` still requires a truthy match result (so `nil`/`false` fails), and `refute` does not catch `MatchError` from `=` <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.Assertions.html> | Write `assert expr() == nil` and `refute match?({:ok, _}, expr())` |
| Filtering away most values inside `StreamData` `gen all` / `check all` | Raises `StreamData.FilterTooNarrowError` and degrades shrinking <https://hexdocs.pm/stream_data/ExUnitProperties.html> | Construct valid inputs directly with `gen all` and `StreamData.map/2` instead of heavy filter predicates |

## Property test and async HTTP stub

```elixir
defmodule MyApp.Codec do
  def encode(map), do: JSON.encode!(map)
  def decode(text), do: JSON.decode(text)
end

defmodule MyApp.CodecTest do
  use ExUnit.Case, async: true
  use ExUnitProperties
  property "encode/1 and decode/1 round-trip string maps" do
    check all map <- map_of(string(:alphanumeric, min_length: 1), integer()) do
      assert {:ok, ^map} = MyApp.Codec.decode(MyApp.Codec.encode(map))
    end
  end
end
```

```elixir
defmodule MyApp.Weather do
  def rating(city) do
    %{"celsius" => celsius} = Req.get!("https://weather.example/#{city}", plug: {Req.Test, MyApp.Weather}).body

    cond do
      celsius < 18.0 -> :too_cold
      celsius < 30.0 -> :nice
      true -> :too_hot
    end
  end
end

defmodule MyApp.WeatherTest do
  use ExUnit.Case, async: true
  test "rates a 25 degree day as nice" do
    Req.Test.stub(MyApp.Weather, &Req.Test.json(&1, %{"celsius" => 25.0}))
    assert MyApp.Weather.rating("krakow") == :nice
  end
end
```

## Sources

- <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Test.html> (`FILE:LINE`, `--failed`, `--stale`, `--dry-run`, `-n`, `--repeat-until-failure`, `--max-failures`, `--seed`, `--slowest`, `--slowest-modules`, `--cover`, `--trace`)
- <https://hexdocs.pm/stream_data/ExUnitProperties.html> (`property`, `check all`, `gen all`, `max_runs`, `max_run_time`, `max_shrinking_steps`, `FilterTooNarrowError`, doctest usage)
- <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.Assertions.html> (`assert_receive/3` `100` ms default, `assert nil =` and `refute ... =` pitfalls)
- <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.Callbacks.html> (`start_supervised!/2`, `start_link_supervised!/2`, `$callers` since `1.17`)
- <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.CaptureIO.html> (`:stdio` async safety vs `:stderr` and foreign PIDs)
- <https://hexdocs.pm/ex_unit/1.20.5/ExUnit.CaptureLog.html> (`capture_log/2` cross-test capture under `async: true`, `Logger.level/0` race)
- <https://hexdocs.pm/mox/Mox.html> (`defmock/2`, `verify_on_exit!/1`, `$callers` and OTP 25+ `:parent` allowances)
- <https://hexdocs.pm/req/Req.Test.html> (`Req.Test.stub/2`, `expect/3`, `allow/3`, `json/2`)
- <https://hexdocs.pm/ecto_sql/Ecto.Adapters.SQL.Sandbox.html> (`System.unique_integer([:positive])`, MySQL concurrent sandbox deadlock, `SET CONSTRAINTS ALL IMMEDIATE`)
- <https://hexdocs.pm/elixir/1.20.5/GenServer.html> (`:name` registration, `:sys.get_state/1`)
