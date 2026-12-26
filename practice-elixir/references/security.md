# Elixir security

Grounded on 2026-12-12.

Security hazards specific to Elixir `1.20`, Erlang/OTP `29`, Ecto, and Plug/Phoenix. Dependency auditing (`mix hex.audit`) is already in `SKILL.md`.

## Runtime and framework security hazards

| Hazard | Unsafe form | Safe form | Detector |
| --- | --- | --- | --- |
| Atom table exhaustion DoS (BEAM atoms are never garbage-collected; default limit `1_048_576` terminates the VM) | `String.to_atom(input)`, `List.to_atom(input)`, `Module.concat(Mod, input)`, or `Jason.decode!(body, keys: :atoms)` on untrusted data | Keep string keys (`JSON.decode/1`), match explicit strings in function clauses, or use `String.to_existing_atom/1` <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> | `mix sobelow --only DOS.StringToAtom,DOS.ListToAtom,DOS.BinToAtom,DOS.DecodeAtoms,DOS.ModuleConcat` <https://hexdocs.pm/sobelow/Mix.Tasks.Sobelow.html> |
| Unsafe Erlang External Term Format deserialization | `:erlang.binary_to_term(untrusted_bin)` (allocates arbitrary atoms, remote refs, and executable function terms) | Avoid ETF on untrusted inputs (use `JSON.decode/1`); if ETF is required, authenticate first (`Plug.Crypto.verify/4` or `decrypt/4`) and decode with `Plug.Crypto.non_executable_binary_to_term(bin, [:safe])` or `:erlang.binary_to_term(bin, [:safe])` <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/erts/preloaded/src/erlang.erl> <https://hexdocs.pm/plug_crypto/Plug.Crypto.html> | `mix sobelow --only Misc.BinToTerm` <https://hexdocs.pm/sobelow/Mix.Tasks.Sobelow.html> |
| Arbitrary code execution | `Code.eval_string(user_input)`, `Code.eval_quoted(ast)`, or `Code.compile_string(user_input)` (executes with full BEAM VM privileges) | Parse structured data and dispatch over an allowlist of functions <https://hexdocs.pm/elixir/1.20.5/Code.html> | `mix sobelow --only RCE.CodeModule,RCE.Compile,RCE.EEx,RCE.File` <https://hexdocs.pm/sobelow/Mix.Tasks.Sobelow.html> |
| OS command injection and secret env inheritance | `:os.cmd(~c"convert #{arg}")` or `System.shell("convert #{arg}")` (runs through the OS shell) | Call `System.cmd("convert", [arg])` with an executable and argument list (no shell expansion; on Windows avoid `.bat`/`.com` with untrusted args; clear secret env vars via `env: [{"API_KEY", nil}]`) <https://hexdocs.pm/elixir/1.20.5/System.html> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/kernel/src/os.erl> | `mix sobelow --only CI.OS,CI.System` <https://hexdocs.pm/sobelow/Mix.Tasks.Sobelow.html> |
| SQL injection in Ecto queries | Interpolating variables into SQL strings passed to `Ecto.Adapters.SQL.query/3` or raw `fragment/1` | Use Ecto query bindings (`^val`), parameterized `fragment("lower(?) = ?", p.title, ^val)`, `identifier(^col)` for dynamic SQL identifiers, and `$1` params in `Repo.query/3` <https://hexdocs.pm/ecto/3.15.0/Ecto.Query.API.html> | `mix sobelow --only SQL.Query,SQL.Stream` <https://hexdocs.pm/sobelow/Mix.Tasks.Sobelow.html> |
| LIKE-pattern injection in Ecto `like`/`ilike` | Passing user input with `%` or `_` wildcards into `like(p.title, ^input)` | Escape LIKE wildcards in the input or use `==` for exact matches <https://hexdocs.pm/ecto/3.15.0/Ecto.Query.API.html#like/2> | Code review for `like`/`ilike` with `^` interpolated input |
| Path traversal and symlink escape | `Path.join(base_dir, user_path)` without checking `..` segments, absolute paths, or symlinks | Validate with `Path.safe_relative(user_path, base_dir)` (returns `{:ok, safe}` or `:error`, rejecting absolute paths, `..` traversal, and symlinks above `base_dir`; do not use deprecated `Path.safe_relative_to/2`) <https://hexdocs.pm/elixir/1.20.5/Path.html> | `mix sobelow --only Traversal` <https://hexdocs.pm/sobelow/Mix.Tasks.Sobelow.html> |
| Timing side channel on secret comparison | Comparing tokens or HMAC digests with `==` (short-circuits on first differing byte) | Use `Plug.Crypto.secure_compare/2` for arbitrary binaries, or `:crypto.hash_equals/2` (OTP `25+`) when lengths are guaranteed equal (`hash_equals/2` raises `:badarg` on mismatched lengths) <https://hexdocs.pm/plug_crypto/Plug.Crypto.html> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/crypto/src/crypto.erl> | Code review for `==` on tokens, secrets, and MACs |
| Predictable tokens from non-cryptographic PRNG | Using `:rand.uniform/1` or `:rand.bytes/1` for session IDs, reset tokens, or keys | Use `:crypto.strong_rand_bytes/1`, `:crypto.strong_rand_range/1` (OTP `28.3+`), or seed `rand` from `:crypto.rand_seed_s/0` (states from it make `rand` calls raise `error:low_entropy` without OS entropy) <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/rand.erl> <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/crypto/src/crypto.erl> | Code review for `:rand` in auth or crypto modules |
| Secret exposure in `inspect`, stacktraces, and `GenServer` crash logs | Storing credentials in plain structs or unredacted `GenServer` state (OTP logs process state on abnormal exit) | Add `@derive {Inspect, except: [:password, :token]}` (or `:only`), implement `GenServer.format_status/1` (replaces deprecated `format_status/2`) to redact state/messages, and prune sensitive frames with `Plug.Crypto.prune_args_from_stacktrace/1` <https://hexdocs.pm/elixir/1.20.5/Inspect.html> <https://hexdocs.pm/elixir/1.20.5/GenServer.html> <https://hexdocs.pm/plug_crypto/Plug.Crypto.html> | `mix sobelow --only Config.Secrets` and crash-report review |
| Hardcoded Erlang distribution cookie or unintended distribution exposure | Committing a static cookie in `vm.args` or leaving distribution open on nodes that do not cluster | Inject a long random `RELEASE_COOKIE` at runtime (such as `Base.encode32(:crypto.strong_rand_bytes(40))`) and set `RELEASE_DISTRIBUTION=none` when clustering is unused <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Release.html> | Release config audit (`rel/env.sh.eex`, `rel/vm.args.eex`) |

## Safe path validation and `GenServer` secret redaction

```elixir
def read_upload(base_dir, user_path) do
  case Path.safe_relative(user_path, base_dir) do
    {:ok, safe} -> File.read(Path.join(base_dir, safe))
    :error -> {:error, :invalid_path}
  end
end
```

```elixir
@impl GenServer
def format_status(status) do
  Map.new(status, fn
    {:state, %{} = state} -> {:state, Map.delete(state, :api_secret)}
    key_value -> key_value
  end)
end
```

## Sources

- <https://hexdocs.pm/elixir/1.20.5/code-anti-patterns.html> (dynamic atom creation, `String.to_existing_atom/1`)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/system/doc/efficiency_guide/commoncaveats.md> (`1,048,576` atom limit; `list_to_atom` / `binary_to_atom` VM termination)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/erts/preloaded/src/erlang.erl> (`binary_to_term/2` `[:safe]` option)
- <https://hexdocs.pm/plug_crypto/Plug.Crypto.html> (`non_executable_binary_to_term/2`, `secure_compare/2`, `sign/4`, `verify/4`, `encrypt/4`, `decrypt/4`, `prune_args_from_stacktrace/1`)
- <https://hexdocs.pm/elixir/1.20.5/Code.html> (`Code.eval_string/3` and `Code.compile_string/2` untrusted input warning)
- <https://hexdocs.pm/elixir/1.20.5/System.html> (`System.cmd/3` argument array safety, Windows `.bat`/`.com` note, clearing `env` with `nil`)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/kernel/src/os.erl> (`os:cmd/1,2` shell execution)
- <https://hexdocs.pm/ecto/3.15.0/Ecto.Query.API.html> (parameterized `fragment/1`, `identifier/1`)
- <https://hexdocs.pm/elixir/1.20.5/Path.html> (`Path.safe_relative/2`, deprecated `Path.safe_relative_to/2`)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/crypto/src/crypto.erl> (`strong_rand_bytes/1`, `strong_rand_range/1`, `rand_seed_s/0`, `hash_equals/2`)
- <https://raw.githubusercontent.com/erlang/otp/OTP-29.2/lib/stdlib/src/rand.erl> (`:rand` non-cryptographic warning)
- <https://hexdocs.pm/elixir/1.20.5/Inspect.html> (`@derive {Inspect, except: [...]}` / `only: [...]`)
- <https://hexdocs.pm/elixir/1.20.5/GenServer.html> (`format_status/1` redaction)
- <https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Release.html> (`RELEASE_COOKIE`, `RELEASE_DISTRIBUTION=none`)
- <https://hexdocs.pm/sobelow/Mix.Tasks.Sobelow.html> (`mix sobelow` v0.19.0 check modules and `--only` flag)
