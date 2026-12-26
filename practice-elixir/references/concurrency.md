# Elixir concurrency

Grounded on 2026-12-12.

The BEAM runs lightweight preemptively scheduled processes with isolated heaps that share no mutable state and communicate by copying messages into per-process mailboxes (except refc binaries over 64 bytes and literals on the same node). Fault isolation and lifecycles are built from links, monitors, and OTP supervision trees (`Supervisor`, `DynamicSupervisor`, `Task.Supervisor`). When processes need fast shared concurrent state, they serialize writes through an owning `GenServer` or store tuples in `:ets` tables or read-mostly `:persistent_term` entries.

## Concurrency hazards

| Hazard | Unsafe form | Safe form | Detector |
| --- | --- | --- | --- |
| Unbounded mailbox growth (no backpressure) | Fast producers flooding a slow `GenServer` with `GenServer.cast/2` or `send/2` | Use synchronous `GenServer.call/3` for backpressure or bound parallelism with `Task.async_stream/3` (`max_concurrency:`) <https://hexdocs.pm/elixir/1.20.5/GenServer.html> <https://hexdocs.pm/elixir/1.20.5/Task.html> | `Process.info(pid, :message_queue_len)` and `:erlang.system_monitor/2` (`{:long_message_queue, ...}`) <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/erts/preloaded/src/erlang.erl> |
| Blocking `Supervisor` startup inside `GenServer.init/1` | Performing network or DB work inside `init/1` (`start_link/3` blocks the supervisor until `init/1` returns, stalling sibling children) | Return `{:ok, state, {:continue, :load}}` and run startup I/O inside `handle_continue/2` <https://hexdocs.pm/elixir/1.20.5/GenServer.html> | Slow application boot or `init` `{:error, :timeout}` |
| Blocking a `GenServer` with slow callbacks or `Task.await/2` | Calling slow I/O or `Task.await/2` inside `handle_call/3` (freezes every other caller to that server) | Spawn work via `Task.Supervisor.async_nolink/3`, return `{:noreply, state}`, match `{ref, res}` and `{:DOWN, ref, ...}` in `handle_info/2` (demonitor with `[:flush]`), and answer via `GenServer.reply(from, res)` <https://hexdocs.pm/elixir/1.20.5/Task.html> <https://hexdocs.pm/elixir/1.20.5/GenServer.html> | `:sys.statistics(pid, :get)` and mailbox depth metrics |
| `GenServer.call/3` deadlock and late-reply leaks | Mutual synchronous calls (`A` calls `B` while `B` calls `A`), self-calls, or catching a `call/3` timeout without discarding late `{ref, reply}` tuples | Break circular call graphs, expose read-only state through `:ets`, and handle late `{ref, _}` messages if a timeout exit is ever caught <https://hexdocs.pm/elixir/1.20.5/GenServer.html> | `:timeout` exits |
| Unsupervised `spawn/1` and unawaited `Task.async/1` | Spawning long-lived work with bare `spawn/1` (orphaned on shutdown), or calling `Task.async/1` without `await/2` or `yield/2` + `shutdown/2` | Start fire-and-forget work with `Task.Supervisor.start_child/2`; isolate fallible results with `Task.Supervisor.async_nolink/3` + `Task.yield/2` + `Task.shutdown/2` <https://hexdocs.pm/elixir/1.20.5/process-anti-patterns.html> <https://hexdocs.pm/elixir/1.20.5/Task.html> | `Supervisor.count_children/1` and `Process.info(self(), :messages)` |
| Lost cancellation and unreliable `terminate/2` cleanup | Relying on `GenServer.terminate/2` for critical cleanup (skipped on `:brutal_kill` or non-trapped exits), or exceeding the child `:shutdown` timeout (default `5_000` ms for `:worker`) | Tie critical cleanup to process links/monitors (ports and files auto-close on owner exit), size `:shutdown` to real drain time, and set `on_timeout: :kill_task` on `Task.async_stream/3` when a single timeout must not exit the caller <https://hexdocs.pm/elixir/1.20.5/GenServer.html> <https://hexdocs.pm/elixir/1.20.5/Supervisor.html> <https://hexdocs.pm/elixir/1.20.5/Task.html> | Shutdown logs and ExUnit exit tests |
| `Task.async_stream/3` head-of-line buffering and over-processing | Piping `Task.async_stream/3` into `Enum.take/2` without bounding input, or leaving `ordered: true` (default) when output order is unused | Apply `Stream.take/2` before `Task.async_stream/3` (or tune `max_concurrency:`), and set `ordered: false` when order is unneeded <https://hexdocs.pm/elixir/1.20.5/Task.html> | Memory and task-execution count under load |
| `:ets` read-modify-write race and unsafe traversal | Calling `:ets.lookup/2` then `:ets.insert/2` from multiple writers on a `:public` table, or iterating a `:set` table with `first/1`/`next/2` during concurrent deletes | Use atomic `:ets.update_counter/4` or `:ets.insert_new/2`, serialize multi-step writes in one owning `GenServer` (`:protected` table), and call `:ets.safe_fixtable/2` (or use `:ordered_set`) for multi-step traversals <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/ets.erl> | `mix test --repeat-until-failure` and `:badarg` traversal failures |
| Copying full structs into spawned closures (loss of sharing) | `spawn(fn -> report(conn.remote_ip) end)` captures the entire `conn` struct and copies it (expanding shared subterms) into the child process | Bind `ip = conn.remote_ip` outside the anonymous function before spawning or sending <https://hexdocs.pm/elixir/1.20.5/process-anti-patterns.html> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> | `:erlang.process_info(pid, :memory)` |

## Non-blocking `GenServer` init and offloaded reply

```elixir
def init(arg), do: {:ok, %{arg: arg, pending: %{}}, {:continue, :warm_cache}}

def handle_continue(:warm_cache, state) do
  {:noreply, warm_cache(state)}
end
```

```elixir
def handle_call({:fetch, key}, from, state) do
  task = Task.Supervisor.async_nolink(MyApp.Tasks, fn -> fetch_remote(key) end)
  {:noreply, put_in(state.pending[task.ref], from)}
end
def handle_info({ref, result}, state) do
  Process.demonitor(ref, [:flush]); {from, state} = pop_in(state.pending[ref])
  GenServer.reply(from, {:ok, result})
  {:noreply, state}
end
def handle_info({:DOWN, ref, :process, _pid, reason}, state) do
  {from, state} = pop_in(state.pending[ref])
  GenServer.reply(from, {:error, reason})
  {:noreply, state}
end
```

## Sources

- <https://hexdocs.pm/elixir/1.20.5/GenServer.html> (`init/1` blocking `start_link/3`, `handle_continue/2`, `call/3` late replies, `reply/2`, `terminate/2` guarantees, `:sys.statistics/3`)
- <https://hexdocs.pm/elixir/1.20.5/Task.html> (`async/1` linking, `Task.Supervisor.async_nolink/3` + `handle_info/2` pattern with separate result and `:DOWN` clauses, `async_stream/3` defaults `ordered: true`, `timeout: 5000`, `on_timeout: :exit | :kill_task`, `Enum.take` over-processing)
- <https://hexdocs.pm/elixir/1.20.5/Supervisor.html> (`:shutdown` default `5_000` ms for `:worker` and `:infinity` for `:supervisor`, `:brutal_kill`)
- <https://hexdocs.pm/elixir/1.20.5/process-anti-patterns.html> (unsupervised processes, sending unnecessary data via captured closures)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/eff_guide_processes.md> (message copying, refc binaries, literals, loss of sharing)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> (accidental closure copying and loss of sharing)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/ets.erl> (single-object atomicity vs multi-step races, `update_counter`, `insert_new`, `safe_fixtable/2`, `ordered_set`)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/erts/preloaded/src/erlang.erl> (`system_monitor` `{:long_message_queue, ...}`)
