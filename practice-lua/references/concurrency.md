# Lua concurrency

Grounded on 2026-12-12.

## Concurrency model

Lua threads are coroutines, not operating system threads: one coroutine runs until it yields or returns, so switches happen only at yields <https://www.lua.org/manual/5.5/manual.html#2.6>. `coroutine.resume` returns `true` plus the yielded or returned values, or `false` plus the error object without unwinding the coroutine, so the stack stays readable after an error <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.resume>. `coroutine.wrap` returns a function that propagates errors and closes the coroutine instead of returning a status code <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.wrap>.

## Hazards

| Unsafe | Safe | Detector |
|---|---|---|
| Treat `pcall` and `xpcall` as yield barriers and guard every yield inside them | `pcall` and `xpcall` are yieldable: the yield propagates to the resumer with its values, and the next `resume` arguments become the yield results; reserve `coroutine.isyieldable()` checks for unknown C boundaries | `busted` test asserting the `resume` value tuple <https://www.lua.org/manual/5.5/manual.html#4.5> |
| Abandon a yielded coroutine, or one that stopped with an error, while it holds `<close>` variables | Call `coroutine.close(co)` and handle `false` plus the error object; `coroutine.wrap` closes on error by itself | `busted` test asserting `coroutine.status(co) == "dead"` and close ran <https://www.lua.org/manual/5.5/manual.html#3.3.8> |
| Call `coroutine.close(co)` on a `"normal"` coroutine, or expect `coroutine.close()` on the running coroutine to return | Check `coroutine.status(co)` is `"suspended"` or `"dead"` before closing from outside; closing the running coroutine returns straight to its `resume` | `busted` test checking status before `coroutine.close` <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.close> |
| Treat coroutines as parallel and skip rechecks after `resume` | Treat `yield` and `resume` as the only switch points, and recheck shared tables after each resume | Deterministic `busted` test with a fixed resume order <https://www.lua.org/manual/5.5/manual.html#2.6> |
| Drop `resume` arguments and assume values arrive | Thread values explicitly through each `resume` and `yield` pair; extra args adjust with `nil` like other calls | `busted` equality check on round-tripped values <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.resume> |
| Use a `coroutine.wrap` function where the caller needs a status code | Use `coroutine.create` plus `coroutine.resume` when the caller handles errors; use `coroutine.wrap` only when abort on error is intended | `busted` test with `has_error` on the failing path <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.wrap> |
| Yield out of a generic `for` loop whose iterator returns a 4th closing value (such as `io.lines(path)`) and never finish or close the coroutine | Finish the loop or call `coroutine.close(co)` so the loop's closing value runs its `__close` metamethod | `busted` test asserting the closing metamethod ran after `coroutine.close(co)` <https://www.lua.org/manual/5.5/manual.html#3.3.5> |

```lua
local co = coroutine.create(worker)
local ok, first = coroutine.resume(co, job)
if not ok then
  log(first)
  coroutine.close(co)
end
```

## Sources

- Coroutine basics and yields: <https://www.lua.org/manual/5.5/manual.html#2.6>
- `coroutine.resume` results: <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.resume>
- `coroutine.wrap` behavior: <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.wrap>
- `coroutine.close` and `coroutine.status`: <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.close>
- `coroutine.isyieldable`: <https://www.lua.org/manual/5.5/manual.html#pdf-coroutine.isyieldable>
- Yieldable protected calls and non-yieldable C boundaries: <https://www.lua.org/manual/5.5/manual.html#4.5>
- To-be-closed variables: <https://www.lua.org/manual/5.5/manual.html#3.3.8>
- Generic `for` closing value: <https://www.lua.org/manual/5.5/manual.html#3.3.5>
