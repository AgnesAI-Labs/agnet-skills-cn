# Elixir performance

Grounded on 2026-12-12.

Profiling tools and high-impact optimizations for Elixir `1.20` on Erlang/OTP `29`.

## How to profile on Elixir

```bash
mix profile.tprof -e "MyApp.HotPath.run()" --type time
mix profile.tprof -e "MyApp.HotPath.run()" --type memory --matching MyApp.HotPath
mix profile.tprof -e "MyApp.HotPath.run()" --type calls --report total
ERL_COMPILER_OPTIONS=recv_opt_info mix compile --force
```

- `mix profile.tprof` wraps OTP `27+` `:tprof` to measure `time`, `memory` (words), and `calls` with considerably lower performance impact than `Mix.Tasks.Profile.Fprof` (and replaces `:eprof`/`:cprof`); pass `--matching Module.fun/arity` to narrow tracing <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Profile.Tprof.html>.
- Compare candidate implementations with `Benchee.run(%{"a" => ..., "b" => ...}, warmup: 2, time: 3)` so JIT warmup and variance are accounted for <https://hexdocs.pm/benchee/Benchee.html>.
- Inspect selective `receive` optimization with `ERL_COMPILER_OPTIONS=recv_opt_info` and process/binary memory with `:erlang.process_info(pid, :memory)` and `:binary.referenced_byte_size/1` <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/eff_guide_processes.md> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/binary.erl>.

## Changes that reliably matter

| Change | Why it matters | How to measure |
| --- | --- | --- |
| Build text and wire payloads as `iodata` / `iolist` instead of concatenating binaries with `<>` or `"#{...}"` | Binary concatenation copies operands; `IO`, `File`, `:gen_tcp`, and Plug accept `iodata` directly, and `JSON.encode_to_iodata!/1` produces it without flattening <https://hexdocs.pm/elixir/1.20.5/IO.html> | `Benchee` throughput and `mix profile.tprof --type memory` |
| Prepend list accumulators (`[h \| acc]` then `Enum.reverse/1`) instead of appending (`acc ++ [h]`) | `++` copies its entire left-hand operand on each step, turning loops quadratic <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> | `Benchee` scaling across list sizes and `mix profile.tprof --type memory` |
| Keep the growing binary first when appending (`<<acc::binary, byte>>`) instead of prepending (`<<byte, acc::binary>>`) | BEAM reserves growth space and appends in place only when the growing binary is the first segment and unshared <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/binaryhandling.md> | `Benchee` and `mix profile.tprof --type memory` |
| Replace `length(list) >= k` guards with pattern matching (`[_, _, _ \| _]`) | `length/1` traverses the list in O(n), while pattern matching, `tuple_size/1`, and `byte_size/1` are O(1) <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> | `Benchee` on long lists |
| Call `:binary.copy/1` on small sub-binaries retained from huge (> 64 byte) refc binaries | A small slice of a refc binary keeps the entire parent binary alive in the off-heap binary allocator until all references are collected <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/binaryhandling.md> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/binary.erl> | Compare `byte_size(slice)` to `:binary.referenced_byte_size(slice)` and `:erlang.memory(:binary)` |
| Choose `Stream` for large or infinite pipelines and `Enum` / single-pass `Enum.reduce/3` for small collections | `Stream` eliminates intermediate lists on large inputs, while `Enum` avoids lazy dispatch overhead on small lists <https://hexdocs.pm/elixir/1.20.5/Stream.html> | `Benchee` at real input sizes and `mix profile.tprof --type memory` |
| Match `:ets` concurrency options (`read_concurrency: true`, `write_concurrency: :auto`, `decentralized_counters: true`) to the workload, and use `:persistent_term` only for rarely updated data | `read_concurrency: true` hurts workloads with interleaved reads and writes; `:persistent_term.get/1` is lock-free zero-copy, whereas `put/2` or `erase/1` of multi-word terms triggers a global GC scan across every process <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/ets.erl> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/erts/preloaded/src/persistent_term.erl> | `Benchee` under concurrent tasks and `:erlang.system_monitor/2` (`{:long_gc, ms}`) |
| Use `Process.send_after/4` instead of `:timer` for high-volume timers, and set `:hibernate_after` on idle long-lived `GenServer` processes | `:timer` routes timers through one central server process; `:hibernate_after` compacts idle heaps without aggressive per-message GC pauses <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> <https://hexdocs.pm/elixir/1.20.5/GenServer.html> | `:erlang.process_info(pid, :memory)` |
| Match a freshly created `make_ref()` or `Process.monitor/1` ref in selective `receive` loops | Lets the BEAM skip messages that arrived before the ref instead of scanning the full mailbox <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/eff_guide_processes.md> | Compile with `ERL_COMPILER_OPTIONS=recv_opt_info` and confirm `OPTIMIZED` |

## Sources

- <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Profile.Tprof.html> (`mix profile.tprof` flags `--type`, `--matching`, `--report`)
- <https://hexdocs.pm/benchee/Benchee.html> (`Benchee.run/2` microbenchmarking)
- <https://hexdocs.pm/elixir/1.20.5/IO.html> (`iodata` vs binary concatenation)
- <https://hexdocs.pm/elixir/1.20.5/Stream.html> (`Stream` vs `Enum` eager/lazy trade-off)
- <https://hexdocs.pm/elixir/1.20.5/GenServer.html> (`:hibernate_after`, hibernation GC trade-off)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> (`++`, `:timer`, `length/1` vs pattern match)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/binaryhandling.md> (refc binaries > 64 bytes, sub-binaries, append optimization)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/eff_guide_processes.md> (selective receive optimization and `recv_opt_info`, tail-recursive process loops)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/binary.erl> (`:binary.copy/1`, `:binary.referenced_byte_size/1`)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/ets.erl> (`read_concurrency`, `write_concurrency: :auto`, `decentralized_counters`)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/erts/preloaded/src/persistent_term.erl> (`:persistent_term` zero-copy reads vs global GC on `put/2`/`erase/1`)
