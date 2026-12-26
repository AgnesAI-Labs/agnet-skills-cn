# Lua security

Grounded on 2026-12-12.

Each row names the hazard, the unsafe form, the safe form, and the detector.

## Hazards

| Hazard | Unsafe | Safe | Detector |
|---|---|---|---|
| Untrusted chunk executed with full powers | `load(chunk)` or `loadfile(path)` with default mode, mutating `_ENV` around `load`, or `dofile(path)` which propagates errors unprotected | `load(chunk, name, "t", env)` with text mode and an explicit environment, wrapped in `pcall` or `xpcall` | Review every `load`, `loadfile`, and `dofile` call; feed `"b"` bytes in a `busted` test and expect rejection <https://www.lua.org/manual/5.5/manual.html#pdf-load> |
| Binary chunk treated as portable and safe | Accept string.dump bytes from an untrusted or cross-boundary source | Regenerate from source; the manual warns that maliciously crafted binary chunks can crash the interpreter | `busted` test asserting `load(dumped, nil, "t")` fails <https://www.lua.org/manual/5.5/manual.html#pdf-string.dump> |
| Arbitrary native code via the loader | `package.loadlib(path, name)` on an unchecked library | Use `require` with `package.cpath` search; keep the exported name an exact `luaopen_*` match with a proper `lua_CFunction` prototype | No `loadlib` in application code; the manual calls it inherently insecure <https://www.lua.org/manual/5.5/manual.html#pdf-package.loadlib> |
| Shell injection through helpers | `os.execute(cmd .. user)` or `io.popen(user .. " 2>&1", "r")` | Use `os.remove`, `os.rename`, and `io.open` for files; keep commands fixed and check the `"exit"` or `"signal"` reason beside the status | Review every `os.execute` and `io.popen` call <https://www.lua.org/manual/5.5/manual.html#pdf-os.execute> |
| Debug library in shipped code | `require "debug"` with `debug.setmetatable`, `debug.getregistry`, or `debug.sethook` in releases | Keep `debug` for development and tests; the manual warns it breaks sandbox assumptions and can be slow | Review `debug` uses and the rockspec file list <https://www.lua.org/manual/5.5/manual.html#6.11> |
| File mode confusion destroys data | `io.open(path, "w")` on a path that holds data, or `"r+"` where `"a"` was meant | Pick the mode deliberately: `"r"`, `"w"`, `"a"`, `"r+"`, `"w+"`, `"a+"`, with `"b"` for binary; handle `fail` plus message and code | `busted` test on missing and locked paths <https://www.lua.org/manual/5.5/manual.html#pdf-io.open> |
| Memory exhaustion via `string.rep` | Pass an untrusted repeat count or unbounded string to `string.rep(s, n, sep)` | Cap `n` and the resulting byte length before calling `string.rep`; the manual warns a single call can exhaust machine memory | `busted` test rejecting oversized counts before `string.rep` runs <https://www.lua.org/manual/5.5/manual.html#pdf-string.rep> |
| Temporary file race and leak via `os.tmpname` | Generate a path with `os.tmpname()` and leave open or removal races on non-POSIX systems | Prefer `io.tmpfile()`, which returns an open handle and removes the file automatically when the program ends | Review `os.tmpname` calls and confirm cleanup on error paths <https://www.lua.org/manual/5.5/manual.html#pdf-os.tmpname> |

## Sources

- `load`, modes, environments, and `pcall`: <https://www.lua.org/manual/5.5/manual.html#pdf-load>
- `dofile` propagation: <https://www.lua.org/manual/5.5/manual.html#pdf-dofile>
- Binary chunks and `string.dump`: <https://www.lua.org/manual/5.5/manual.html#pdf-string.dump>
- `package.loadlib` warning: <https://www.lua.org/manual/5.5/manual.html#pdf-package.loadlib>
- `os.execute` results: <https://www.lua.org/manual/5.5/manual.html#pdf-os.execute>
- `io.popen` availability: <https://www.lua.org/manual/5.5/manual.html#pdf-io.popen>
- Debug library cautions: <https://www.lua.org/manual/5.5/manual.html#6.11>
- `io.open` modes: <https://www.lua.org/manual/5.5/manual.html#pdf-io.open>
- `string.rep` memory exhaustion warning: <https://www.lua.org/manual/5.5/manual.html#pdf-string.rep>
- `os.tmpname` risks and `io.tmpfile`: <https://www.lua.org/manual/5.5/manual.html#pdf-os.tmpname>
