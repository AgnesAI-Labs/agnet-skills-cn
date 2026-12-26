# Elixir versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Elixir | `1.20.5` | 2026-10-29 | Bug fixes until `1.21.0` ships; `1.16` to `1.19` get security patches only | https://endoflife.date/api/v1/products/elixir/ |
| Erlang/OTP | `29.2` | 2026-12-09 | Security support until 2029-05-11 | https://endoflife.date/api/v1/products/erlang/ |
| Mix | `1.20.5` | 2026-10-29 | Ships with Elixir `1.20.5` | https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Compile.html |
| Hex | `2.8.0` | 2026-12-07 | Rolling archive line (`mix local.hex`) | https://github.com/hexpm/hex/releases |
| ExUnit | `1.20.5` | 2026-10-29 | Ships with Elixir `1.20.5` | https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Test.html |
| Logger | `1.20.5` | 2026-10-29 | Ships with Elixir `1.20.5`; backends deprecated in `1.20` | https://hexdocs.pm/logger/Logger.html |

Elixir `1.20` requires Erlang/OTP `27` or later and is compatible with OTP `29`. Elixir ships no LTS line.

## Pick maintenance checks

| Package | Version | Released | Role and pick note | Advisories at pin |
|---|---|---|---|---|
| `phoenix` with `phoenix_live_view` | `1.8.19` with `1.2.18` (LiveView `1.2.17` is the security floor) | 2026-12-14 with 2026-12-15 | Web framework and realtime UI; scopes and `mix phx.gen.auth` | none in OSV |
| `bandit` | `1.16.0` | 2026-12-11 | Plug HTTP server with HTTP/2; `mix phx.new` default over `Cowboy` | none in OSV |
| `ecto` with `ecto_sql` | `3.15.0` | 2026-11-30 | Data mapping, changesets, migrations, `DataCase` sandbox | none in OSV |
| `oban` | `2.24.2` | 2026-10-14 | Database-backed background jobs | none in OSV |
| `req` | `0.7.5` | 2026-10-06 | HTTP client with `Req.Test` plugs; stable over `0.8.0-rc.0` | none in OSV |
| `stream_data` | `1.4.0` | 2026-07-14 | Property testing (`ExUnitProperties`); 39.5M vs 1.7M Hex downloads over `PropCheck` | none in OSV |
| `telemetry` | `1.4.3` | 2026-11-16 | Event bus emitted by `Ecto` and `Oban` | none in OSV |
| `swoosh` | `1.31.1` | 2026-12-11 | Mailer; `mix phx.new` default | none in OSV |
| `credo` | `1.7.19` | 2026-06-05 | Consistency linter (`only: [:dev, :test], runtime: false`) | none in OSV |
| `dialyxir` | `1.4.9` | 2026-11-11 | `mix dialyzer` PLT wrapper | none in OSV |
| `ex_doc` | `0.40.5` | 2026-11-20 | Package documentation; doctests run via `ExUnit.DocTest` | none in OSV |
| `jason` | `1.4.5` | 2026-05-05 | JSON only for projects already pinned to it | none in OSV |

Checked on 2026-12-12 against Hex release records: none retired, none with a security advisory at the pinned version, and none a pre-release. The `phoenix` and `phoenix_live_view` row was updated on 2026-12-22, because CVE-2026-134907 (high) affects `phoenix_live_view` from `0.15.0`. The fixed versions are `1.0.22`, `1.1.36`, and `1.2.17`. Rival status checked the same day: `ESpec` was last updated 2025-06-02.

## Sources

- https://endoflife.date/api/v1/products/elixir/
- https://endoflife.date/api/v1/products/erlang/
- https://github.com/elixir-lang/elixir/blob/v1.18/CHANGELOG.md
- https://github.com/elixir-lang/elixir/blob/v1.19/CHANGELOG.md
- https://github.com/elixir-lang/elixir/blob/v1.20/CHANGELOG.md
- https://github.com/elixir-lang/elixir/releases/tag/v1.20.5
- https://github.com/erlang/otp/releases/tag/OTP-29.2
- https://github.com/hexpm/hex/releases
- https://hexdocs.pm/elixir/gradual-set-theoretic-types.html
- https://hexdocs.pm/elixir/compatibility-and-deprecations.html
- https://hexdocs.pm/elixir/1.20.5/JSON.html
- https://hexdocs.pm/elixir/1.20.5/typespecs.html
- https://hexdocs.pm/elixir/1.20.5/File.html
- https://hexdocs.pm/elixir/1.20.5/Kernel.ParallelCompiler.html
- https://hexdocs.pm/elixir/1.20.5/Task.Supervisor.html
- https://hexdocs.pm/elixir/1.20.5/Kernel.html
- https://hexdocs.pm/elixir/1.20.5/Enum.html
- https://hexdocs.pm/elixir/1.20.5/String.html
- https://hexdocs.pm/elixir/1.20.5/Atom.html
- https://hexdocs.pm/elixir/1.20.5/Task.html
- https://hexdocs.pm/elixir/1.20.5/GenServer.html
- https://hexdocs.pm/elixir/1.20.5/Config.html
- https://hexdocs.pm/logger/Logger.html
- https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Compile.html
- https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Format.html
- https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Test.html
- https://hexdocs.pm/mix/1.20.5/Mix.Tasks.New.html
- https://hexdocs.pm/mix/1.20.5/Mix.Project.html
- https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Deps.Unlock.html
- https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Deps.Get.html
- https://hexdocs.pm/mix/1.20.5/Mix.Tasks.Local.Hex.html
- https://hexdocs.pm/hex/Mix.Tasks.Hex.Audit.html
- https://hexdocs.pm/hex/Mix.Tasks.Hex.Outdated.html
- https://hexdocs.pm/ex_unit/1.20.5/ExUnit.DocTest.html
- https://hexdocs.pm/ecto/3.15.0/Ecto.Changeset.html
- https://hexdocs.pm/phoenix/Mix.Tasks.Phx.Gen.Auth.html
- https://hexdocs.pm/dialyxir/readme.html
- https://github.com/phoenixframework/phoenix/blob/v1.8/CHANGELOG.md
- https://github.com/phoenixframework/phoenix/blob/v1.8/installer/lib/mix/tasks/phx.new.ex
- https://github.com/mtrudel/bandit/blob/main/README.md
- https://github.com/wojtekmach/req/blob/main/README.md
- https://github.com/whatyouhide/stream_data/blob/main/README.md
- https://github.com/rrrene/credo/blob/master/README.md
- https://github.com/elixir-ecto/ecto/blob/master/README.md
- https://github.com/oban-bg/oban/blob/main/README.md
- https://hex.pm/api/packages/credo
- https://hex.pm/api/packages/dialyxir
- https://hex.pm/api/packages/ecto
- https://hex.pm/api/packages/ecto_sql
- https://hex.pm/api/packages/phoenix
- https://hex.pm/api/packages/phoenix_live_view
- https://hex.pm/api/packages/bandit
- https://hex.pm/api/packages/req
- https://hex.pm/api/packages/stream_data
- https://hex.pm/api/packages/oban
- https://hex.pm/api/packages/swoosh
- https://hex.pm/api/packages/ex_doc
- https://hex.pm/api/packages/telemetry
- https://hex.pm/api/packages/jason
- https://hex.pm/api/packages/propcheck
- https://hex.pm/api/packages/dogma
- https://hex.pm/api/packages/plug
- https://api.osv.dev/v1/query
