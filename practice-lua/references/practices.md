# Lua practices

Grounded on 2026-12-12.

These rows guide review of existing code and design of public API. Everyday forms stay in `SKILL.md`.

## Bad then best

| Bad | Best | Failure the bad form causes |
|---|---|---|
| Write a module as a script with bare globals, such as `count = 0` plus a global `next` function | Build a table and return it: `local M = {}`, add fields and functions, end with `return M`, and load it with `require` | Every file shares one namespace, so two modules stomp the same name <https://www.lua.org/manual/5.5/manual.html#2.2> |
| Point `__index` at the same table, or chain without `rawget` | Point `__index` at a parent table, or use a function that reads the backing store with `rawget` | A self-referential table `__index` raises `'__index' chain too long; possible loop` after `MAXTAGLOOP` (2000) steps, and a function `__index` that indexes `t[k]` without `rawget` recurses until stack overflow <https://www.lua.org/manual/5.5/manual.html#2.4> |
| Open a file and close it on each return path by hand | Bind a to-be-closed variable: `local f <close> = assert(io.open(path, "r"))` | An early `return`, a `break`, or an error skips the manual close and leaks the handle; block exit closes `<close>` values in reverse order <https://www.lua.org/manual/5.5/manual.html#3.3.8> |
| Keep array elements and named fields in one table | Keep sequences and maps in separate tables | Non-positive-integer keys do not affect borders, so `#`, `ipairs`, and `table.sort` silently ignore named fields while `pairs` visits both; `selene` flags mixed table literals with `mixed_table` <https://www.lua.org/manual/5.5/manual.html#3.4.7> |
| Build Lua source by concatenating quotes by hand | Format embedded values with `string.format("%q", s)` | An embedded quote or newline produces code that no longer parses <https://www.lua.org/manual/5.5/manual.html#pdf-string.format> |
| Mutate the table that `require` returned | Treat the required table as shared: copy before changing it | `package.loaded` holds one copy, so the mutation hits every importer <https://www.lua.org/manual/5.5/manual.html#pdf-require> |

```lua
local M = {}

function M.next(state)
  state.count = state.count + 1
  return state.count
end

return M
```

```lua
local f <close> = assert(io.open(path, "r"))
for line in f:lines() do
  process(line)
end
```

## Sources

- Global and local scoping: <https://www.lua.org/manual/5.5/manual.html#2.2>
- Metatables and `__index`: <https://www.lua.org/manual/5.5/manual.html#2.4>
- VM `__index` chain limit (`MAXTAGLOOP`): <https://www.lua.org/source/5.5/lvm.c.html>
- To-be-closed variables: <https://www.lua.org/manual/5.5/manual.html#3.3.8>
- Length operator borders: <https://www.lua.org/manual/5.5/manual.html#3.4.7>
- `mixed_table` lint: <https://kampfkarren.github.io/selene/lints/mixed_table.html>
- `string.format` `%q`: <https://www.lua.org/manual/5.5/manual.html#pdf-string.format>
- `require` and `package.loaded`: <https://www.lua.org/manual/5.5/manual.html#pdf-require>
