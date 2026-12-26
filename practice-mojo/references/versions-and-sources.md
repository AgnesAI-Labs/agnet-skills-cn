# Mojo versions and sources

Grounded on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Mojo language and standard library | `1.3.0` | 2026-12-17 | No LTS line and no end-of-life record found | https://mojolang.org/releases/v1.3.0/ |
| MAX (ships with Mojo, numbered separately) | `26.8.0` | 2026-12-17 | No LTS line and no end-of-life record found | https://api.github.com/repos/modular/modular/releases |
| PyPI `mojo` | `1.3.0` | 2026-12-17 | No LTS line found | https://pypi.org/pypi/mojo/json |
| PyPI `modular` (MAX) | `26.8.0` | 2026-12-17 | No LTS line found | https://pypi.org/pypi/modular/json |
| `mojo format` (PyPI `mblack`, forked from `black`) | `26.8.0` | 2026-12-17 | No LTS line found | https://pypi.org/pypi/mblack/json |
| `pixi` | `0.87.0` | 2026-12-14 | Rolling release | https://api.github.com/repos/prefix-dev/pixi/releases/latest |
| `rattler-build` | `0.82.0` | 2026-12-21 | Rolling release | https://api.github.com/repos/prefix-dev/rattler-build/releases/latest |

`endoflife.date` has no Mojo product record (404 on 2026-12-12), and neither release notes nor the stability page set an end-of-support date. The stability page states semantic versioning for stable language features and library APIs; the Mojo ABI is not stable. The PyPI `mojo` package pulls matching `mojo-compiler`, `mblack`, and `mojo-lldb-libs`.

## Hosts and support notes

- Linux: glibc `2.34` or later (Ubuntu 22.04 LTS or later tested) on x86-64-v3 or ARM64 Neoverse N1 or newer, plus `gcc`.
- macOS: Sequoia 15 or later on Apple silicon M1 through M5, plus `xcode-select --install`.
- Windows: WSL2 only.
- Channels: stable conda `https://conda.modular.com/max/`; nightly conda `https://conda.modular.com/max-nightly/`; nightly wheels `https://whl.modular.com/nightly/simple/` (with `--prerelease allow` for `uv` or `--pre --extra-index-url` for `pip`).
- Community conda publishing: submit `recipes/<name>/recipe.yaml` to `modular/modular-community` (hosted on `https://repo.prefix.dev/modular-community`).
- Docs and editor tooling: `https://mojolang.org/llms.txt` (any docs URL serves Markdown via `.md`), MCP server `https://mojo-mcp.modular.com/mcp/`, Modular skills `npx skills add modular/skills`, VS Code extension `modular-mojotools.vscode-mojo`.

## Sources

- https://mojolang.org/releases/v1.3.0/
- https://mojolang.org/releases/v1.3.0.md
- https://mojolang.org/releases/v1.2.0.md
- https://mojolang.org/releases/v1.1.0.md
- https://mojolang.org/releases/v1.0.0.md
- https://mojolang.org/install.md
- https://mojolang.org/docs/requirements.md
- https://mojolang.org/docs/cli.md
- https://mojolang.org/docs/cli/run.md
- https://mojolang.org/docs/cli/build.md
- https://mojolang.org/docs/cli/precompile.md
- https://mojolang.org/docs/cli/format.md
- https://mojolang.org/docs/cli/doc.md
- https://mojolang.org/docs/tools/testing.md
- https://mojolang.org/docs/tools/packaging.md
- https://mojolang.org/docs/tools/skills.md
- https://mojolang.org/docs/tools/packages.md
- https://mojolang.org/docs/std.md
- https://mojolang.org/docs/std/random.md
- https://mojolang.org/docs/std/benchmark.md
- https://mojolang.org/docs/api-docs/stability.md
- https://mojolang.org/llms.txt
- https://max.modular.com/api/mojo/
- https://api.github.com/repos/modular/modular/releases
- https://pypi.org/pypi/mojo/json
- https://pypi.org/pypi/modular/json
- https://pypi.org/pypi/mblack/json
- https://api.github.com/repos/prefix-dev/pixi/releases/latest
- https://api.github.com/repos/prefix-dev/rattler-build/releases/latest
- https://raw.githubusercontent.com/modular/skills/main/new-modular-project/SKILL.md
- https://raw.githubusercontent.com/modular/skills/main/mojo-syntax/SKILL.md
- https://raw.githubusercontent.com/modular/skills/main/mojo-syntax/references/idiomatic-mojo.md
- https://raw.githubusercontent.com/modular/modular/main/Mojo/docs/contributing/stdlib/code-style.md
- https://docs.modular.com/mojo/tools/testing records the `mojo test` removal date (October 31, 2025)
