# Lua testing

Grounded on 2026-12-12.

Run the base gates in `SKILL.md` first. This file adds selection, doubles, and diagnosis for tests.

## Test tools

| Tool | Command | Note |
|---|---|---|
| List tests | `busted -l` | Prints discovered test names without running them <https://lunarmodules.github.io/busted/> |
| Filter tests | `busted --exclude-tags="slow"`, `busted --filter="login"`, `busted --filter-out="wip"` | `--exclude-tags` wins over `--tags`; `--filter` and `--filter-out` match test names by Lua pattern <https://lunarmodules.github.io/busted/> |
| Select files | `busted --pattern="unit_"`, `busted --exclude-pattern="slow"`, `busted --no-recursive`, `busted -C dir` | `--pattern` overrides the default pattern; `--exclude-pattern` wins over `--pattern`; recursion is on by default; `-C` changes directory first <https://lunarmodules.github.io/busted/> |
| Outputs | `busted --output=junit`, `busted --defer-print` | `junit` emits JUnit XML; `--defer-print` holds prints until the suite ends <https://github.com/lunarmodules/busted/releases/tag/v2.3.0>, <https://lunarmodules.github.io/busted/> |
| Repeat and order | `busted --repeat=3`, `busted --shuffle --seed=7` | `--repeat` reruns the suite; `--seed` reproduces a shuffled order <https://lunarmodules.github.io/busted/> |
| Saved runs | `busted --run=apiUnit` with a `.busted` file | `_all` keys apply to every task; named keys hold per-task `tags`, `ROOT`, and long-name flags <https://lunarmodules.github.io/busted/> |
| Standalone specs | `require "busted.runner"()` at the top, then `lua test.lua -t "tag"` | Same CLI flags work without the `busted` runner binary <https://lunarmodules.github.io/busted/> |
| Doubles | `spy.on(t, "greet")`, `stub(t, "greet")`, `mock(t)`, `mock(t, true)` | Spies call through; stubs do not; `mock(t)` wraps a table recursively in spies (or stubs with `true`); call `s:revert()` / `s:clear()` on spies and stubs, and `mock.revert(m)` / `mock.clear(m)` on mocked tables <https://raw.githubusercontent.com/lunarmodules/luassert/master/src/mock.lua> |
| Cleanup | `finally(f)` inside `it` | Runs `f` after the test finishes regardless of pass, failure, or error (async() and done() do not appear in the 2.3.0 busted/init.lua) <https://raw.githubusercontent.com/lunarmodules/busted/v2.3.0/busted/init.lua> |
| Fuzzing | `luzer.Fuzz(TestOneInput)` (`luarocks --local install luzer` with Clang) | Coverage-guided libFuzzer engine tested on Lua 5.1 through 5.5.1 and LuaJIT 2.1 <https://github.com/ligurio/luzer> |

## Test smells

- `expose` at a file root leaks `_G` and `package.loaded` into later files; prefer `insulate` and revert every double <https://lunarmodules.github.io/busted/>.
- Unreverted doubles leak across tests: call `s:revert()` on spies and stubs, and `mock.revert(m)` in `teardown` for mocked tables (`m:revert()` fails because `mock(t)` returns `t` directly) <https://raw.githubusercontent.com/lunarmodules/luassert/master/src/mock.lua>.
- Asserting `was_called_with(t)` on a spy whose function mutates `t` or `self` compares mutated contents; pass `match.is_ref(t)` from `require "luassert.match"` instead <https://lunarmodules.github.io/busted/>.
- Chaining Lua keywords (`true`, `false`, `nil`, `function`, `not`) with `.` in assertions fails to parse; chain with `_` (`assert.is_true`, `assert.is_nil`) or capital letters (`assert.True`) <https://lunarmodules.github.io/busted/>.
- Order-dependent suite under `--shuffle`; reproduce with the printed `--seed` and fix the shared state <https://lunarmodules.github.io/busted/>.
- `assert.are.equal` checks identity while `assert.are.same` checks deep shape; pick per intent <https://lunarmodules.github.io/busted/>.

## Sources

- `busted` CLI flags, tasks, matchers, and assertions: <https://lunarmodules.github.io/busted/>
- `busted` 2.3.0 release and `init.lua` (`finally`, no `async`/`done`): <https://github.com/lunarmodules/busted/releases/tag/v2.3.0>, <https://raw.githubusercontent.com/lunarmodules/busted/v2.3.0/busted/init.lua>, <https://github.com/lunarmodules/busted/issues/318>
- `luassert` `mock.revert` and `mock.clear`: <https://raw.githubusercontent.com/lunarmodules/luassert/master/src/mock.lua>
- `luzer` coverage-guided Lua fuzzer: <https://github.com/ligurio/luzer>, <https://raw.githubusercontent.com/ligurio/luzer/master/.github/workflows/test.yaml>
