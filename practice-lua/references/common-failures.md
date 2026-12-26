# Lua common failures

Grounded on 2026-12-12.

Each row names the symptom, the cause, the fix, and how to confirm. Everyday forms stay in `SKILL.md`.

## Failures

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| Runtime error on `global x = v` | Initializing a global variable in a `global` declaration raises a runtime error when the variable already holds a non-`nil` value in Lua 5.5 | Declare `global x` without an initializer if the host already sets it, or guard assignment with `if x == nil then x = v end` | Reload the chunk <https://www.lua.org/manual/5.5/manual.html#3.3.7> |
| Runtime error `'for' step is zero` | A numeric `for` loop evaluated a computed step of `0` | Validate computed step values are nonzero before entering the loop | Rerun the failing test <https://www.lua.org/manual/5.5/manual.html#3.3.5> |
| Runtime error chaining callable tables | Lua 5.5 limits a chain of `__call` metamethods to at most 15 objects | Flatten callable wrappers or invoke the underlying function directly | Rerun the failing call <https://www.lua.org/manual/5.5/manual.html#8.1> |
| `#t` returns a surprising length on a table with holes | A non-sequence has several borders and `#t` returns any one of them | Keep sequences hole-free; carry explicit counts with the `n` field of `table.pack` | Assert lengths in `busted` on a known list <https://www.lua.org/manual/5.5/manual.html#3.4.7> |
| `table.sort` misorders with a custom `comp` | `comp` must define a strict weak order, and unstable equal elements may swap | Compare one key with `<` and keep it transitive; never return true for equal elements | Rerun the sort test <https://www.lua.org/manual/5.5/manual.html#pdf-table.sort> |
| `require` loads the wrong copy or fails to find the module | `package.loaded` caches the first load, and `package.path` order decides the search | Inspect `package.searchpath(name, package.path)`; set `package.loaded[name] = nil` in tests that reload | Rerun with `LUA_PATH_5_5` set for the project layout <https://www.lua.org/manual/5.5/manual.html#pdf-require> |
| `selene` reports `undefined_variable` or `incorrect_standard_library_use` on Lua 5.4 or 5.5 code | `selene` 0.33.0 defaults to `lua51`, bundles only `lua51`, `lua52`, `lua53`, and `luau` builtins, and parses up to `lua54` (no Lua 5.5 `global` syntax) | Supply a custom YAML `std` file (extending `base: lua53` with `lua_versions: [lua54]` and newer globals) and chain with `+` in `selene.toml` | `selene .` is clean on Lua 5.4 and compatible 5.5 files <https://raw.githubusercontent.com/Kampfkarren/selene/0.33.0/selene-lib/src/standard_library/mod.rs> |

## Sources

- Global declaration initialization rule: <https://www.lua.org/manual/5.5/manual.html#3.3.7>
- Numeric `for` zero-step error: <https://www.lua.org/manual/5.5/manual.html#3.3.5>
- Lua 5.5 `__call` chain limit: <https://www.lua.org/manual/5.5/manual.html#8.1>
- Length operator borders: <https://www.lua.org/manual/5.5/manual.html#3.4.7>
- `table.sort` contract: <https://www.lua.org/manual/5.5/manual.html#pdf-table.sort>
- `require`, `package.path`, and `package.searchpath`: <https://www.lua.org/manual/5.5/manual.html#pdf-require>
- `selene` configuration and standard library format: <https://kampfkarren.github.io/selene/usage/configuration.html>
- `selene` 0.33.0 builtin standard libraries and Lua versions: <https://raw.githubusercontent.com/Kampfkarren/selene/0.33.0/selene-lib/src/standard_library/mod.rs>
