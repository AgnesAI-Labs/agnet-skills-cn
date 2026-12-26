# Lua performance

Grounded on 2026-12-12.

## How to profile

- Wrap the hot section with `os.clock()` deltas for CPU seconds, and read `collectgarbage("count")` before and after for KiB (1024-byte units) held <https://www.lua.org/manual/5.5/manual.html#pdf-os.clock>.
- Pin the workload and the seed with `math.randomseed(x, y)` called with explicit arguments, so A and B runs draw the same sequence <https://www.lua.org/manual/5.5/manual.html#pdf-math.randomseed>.
- On LuaJIT only, sample with `luajit -jp` (`f`, `F`, and `l` views, depth, `i` interval in ms, `m` minimum percent, `a` and `A` annotation) or `require "jit.p"` start and stop; sampling covers interpreted and compiled code <https://luajit.org/ext_profiler.html>.

## Changes that matter

| Change | How to measure it |
|---|---|
| Move bulk copies to `table.move(a1, f, e, t, a2)` instead of an element loop; destination overlap is allowed | `os.clock` delta on the copy size; results match the equivalent multiple assignment <https://www.lua.org/manual/5.5/manual.html#pdf-table.move> |
| Join long lists with `table.concat(list, sep, i, j)` instead of `..` in a loop | `os.clock` delta on 10k plus elements; `i` defaults to 1 and `j` to `#list` <https://www.lua.org/manual/5.5/manual.html#pdf-table.concat> |
| Encode binary protocols with `string.pack` and `string.unpack` using explicit `<`, `>`, or `=` plus `!n` alignment | Bytes out against a manual byte loop; `string.packsize` rejects the variable options `s` and `z` <https://www.lua.org/manual/5.5/manual.html#pdf-string.pack> |
| Pass explicit bounds to `table.unpack(list, i, j)` instead of relying on `#` | Correctness on lists with `nil` values plus `os.clock` delta; `j` defaults to `#list` <https://www.lua.org/manual/5.5/manual.html#pdf-table.unpack> |
| Walk sequences with numeric `for` or `ipairs`, never `pairs` | Time on a long sequence; `next` order is unspecified and `next(t)` fits only an emptiness check <https://www.lua.org/manual/5.5/manual.html#pdf-next> |

## Sources

- `os.clock`: <https://www.lua.org/manual/5.5/manual.html#pdf-os.clock>
- `collectgarbage("count")`: <https://www.lua.org/manual/5.5/manual.html#pdf-collectgarbage>
- `math.randomseed`: <https://www.lua.org/manual/5.5/manual.html#pdf-math.randomseed>
- LuaJIT profiler: <https://luajit.org/ext_profiler.html>
- `table.move`: <https://www.lua.org/manual/5.5/manual.html#pdf-table.move>
- `table.concat`: <https://www.lua.org/manual/5.5/manual.html#pdf-table.concat>
- `string.pack` and format strings: <https://www.lua.org/manual/5.5/manual.html#pdf-string.pack>
- `table.unpack`: <https://www.lua.org/manual/5.5/manual.html#pdf-table.unpack>
- `next` traversal order: <https://www.lua.org/manual/5.5/manual.html#pdf-next>
