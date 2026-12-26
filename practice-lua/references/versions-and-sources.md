# Lua versions and sources

Grounded on 2026-12-12. Rows with a later release date were checked on 2026-12-22.

## Interpreter and runtime

Lua publishes no LTS line, and versions share no ABI: C modules built for one version need a rebuild for the next.

| Piece | Version | Released | Notes |
|---|---|---|---|
| Lua | 5.5.1 | 2026-08-03 | current stable; adds `global` declarations, read-only `for` variables, `table.create`, and the incremental major GC |
| Lua 5.4 | 5.4.9 | 2026-08-25 | EOL; no further 5.4 releases; port to 5.5 |
| LuaJIT | rolling git release, no version | not applicable | no tarballs; fully upwards-compatible with 5.1; use the distro package or the git mirror |
| Teal compiler `tl` | 0.24.8 | 2025-10-13 | typed dialect that emits plain Lua |

Build Lua from source with `make`, then `make test` and `make install`, or take a binary from LuaBinaries.

## Dated versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Lua | 5.5.1 | 2026-08-03 | current stable | https://www.lua.org/versions.html |
| LuaRocks | 3.13.0 | 2026-01-28 (GitHub tag; CHANGELOG says 2025-12-28) | current release, no EOL policy | https://github.com/luarocks/luarocks/blob/main/CHANGELOG.md |
| StyLua | 2.7.0 | 2026-12-13 | current release, no EOL policy | https://github.com/JohnnyMorganz/StyLua/releases/tag/v2.7.0 |
| lua-language-server | 3.19.2 | 2026-10-13 | current release, no EOL policy | https://github.com/LuaLS/lua-language-server/releases/tag/3.19.2 |
| selene | 0.33.0 | 2026-11-30 | current release, no EOL policy | https://github.com/Kampfkarren/selene/releases/tag/0.33.0 |
| busted | 2.3.0 | 2026-01-07 | current release, no EOL policy | https://github.com/lunarmodules/busted/releases/tag/v2.3.0 |
| Teal compiler | 0.24.8 | 2025-10-13 | current release, no EOL policy | https://github.com/teal-language/tl/blob/main/CHANGELOG.md |
| luacheck | 1.2.0 | 2024-05-24 | reference only | https://github.com/lunarmodules/luacheck/releases/tag/v1.2.0 |

## Package manager and libraries

`luarocks` 3.13.0 is the only registry and solver; it adds Lua 5.5 support. The 3.12 line moved the implementation from Lua to Teal; its 3.12.0 notes add luarocks upload support for .src.rock files.

| Library | Version | Released | Notes |
|---|---|---|---|
| `penlight` | 1.15.0 | 2026-01-04 | adds Lua 5.5 support; `pl.text` and `pl.xml` are deprecated |
| `lpeg` | 1.1.0 | 2023-06-27 (archive entry date in lpeg-1.1.0.tar.gz) | PEG grammars with captures |
| `luasocket` | 3.1.0 | 2022-07-27 | TCP and UDP core plus Lua protocol modules |
| `lua-quickcheck` | no release | last commit 2022-01-30 | dormant; not a pick |

## Maintenance checks

Before each refresh, check each pick for archive status, open advisories, and release cadence, then record the date of the check. The picks are `stylua`, `selene`, `tl`, `busted`, and `lua-language-server`. Check whether StyLua now documents Lua 5.5 syntax; the SKILL.md row stays marked unconfirmed until it does.

## Sources

- https://www.lua.org/versions.html
- https://endoflife.date/api/v1/products/lua/
- https://www.lua.org/manual/5.5/readme.html
- https://www.lua.org/manual/5.4/readme.html
- https://www.lua.org/manual/5.5/manual.html#8
- https://luajit.org/download.html
- https://github.com/luarocks/luarocks/releases/tag/v3.13.0
- https://raw.githubusercontent.com/luarocks/luarocks/main/CHANGELOG.md
- https://raw.githubusercontent.com/JohnnyMorganz/StyLua/main/README.md
- https://github.com/LuaLS/lua-language-server/releases/tag/3.19.2
- https://luals.github.io/wiki/usage
- https://kampfkarren.github.io/selene
- https://kampfkarren.github.io/selene/cli/index.html
- https://kampfkarren.github.io/selene/usage/configuration.html
- https://raw.githubusercontent.com/Kampfkarren/selene/main/docs/src/luacheck.md
- https://lunarmodules.github.io/busted
- https://github.com/lunarmodules/busted/releases/tag/v2.3.0
- https://github.com/teal-language/tl/blob/main/CHANGELOG.md
- https://teal-language.org/book/latest/using_tl_with_lua.html
- https://www.inf.puc-rio.br/~roberto/lpeg
- https://luarocks.org/modules/gvvaughan/lpeg
- https://github.com/lunarmodules/luasocket/releases/tag/v3.1.0
- https://raw.githubusercontent.com/lunarmodules/Penlight/master/CHANGELOG.md
- https://github.com/luc-tielen/lua-quickcheck/commits/master
- https://api.github.com/repos/luc-tielen/lua-quickcheck/commits?per_page=1 (committer date 2022-01-30)
- https://www.inf.puc-rio.br/~roberto/lpeg/lpeg-1.1.0.tar.gz (LPeg 1.1.0 archive)
