# Nim common failures

Grounded on 2026-12-12.

## Compiler, runtime, and environment failures

| Symptom | Cause | Fix | Confirm | Source |
|---|---|---|---|---|
| `Error: '...' is not GC-safe` (or `can have side effects`) in a thread or callback | The proc reads or mutates a global `var` containing GC-managed memory (`string`, `seq`, `ref`, closure), or calls a non-`gcsafe` proc | Pass data as a parameter, move thread-local state to `{.threadvar.}` (note: threadvars cannot be initialized inline in the `var` section), or inspect inferred effects with `{.effects.}` before reaching for `{.cast(gcsafe).}` | Run `nim check src/main.nim` | <https://nim-lang.org/docs/manual.html> |
| `Error: cannot open file: <pkg>` under `nim check` or an editor LSP | `nim` does not read `.nimble` files and searches only `$HOME/.nimble` unless told about `nimbledeps` or a custom `$nimbleDir` | Run `nimble setup` (generates `nimble.paths` and includes it from `config.nims`), or add `nimblePath = "$project/nimbledeps/pkgs2"` to `nim.cfg` | Run `nim dump` to verify search paths, then `nim check src/main.nim` | <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/folder-structure.md>, <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md> |
| `Error: type mismatch` or `Undeclared identifier` inside a generic proc calling a caller-defined helper | In Nim generics, non-overloaded symbols are closed and bound at the generic's definition site rather than instantiation site | Add `mixin helperName` inside the generic proc or template so instantiation-site overloads participate in lookup; pass `--showAllMismatches:on` to inspect rejected candidates | Run `nim check --showAllMismatches:on src/main.nim` | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/nimc.html> |
| `Undeclared identifier: 'await'` or compile error on `var` param / `{.raises: [].}` in async proc | `await` was used outside `{.async.}`; `std/asyncdispatch` `{.async.}` procs do not support `var` parameters and do not support `{.raises: [].}` tracking | Mark the enclosing proc `{.async.}` (using `waitFor` from synchronous callers) and replace `var T` parameters with `ref T` | Run `nim check src/main.nim` | <https://nim-lang.org/docs/asyncdispatch.html>, <https://nim-lang.org/docs/httpclient.html> |
| `error: destructor for '...' called here before it was seen in this module` | Custom `=destroy` (or `=trace`) was declared after a `var`/`let` binding, assignment, call, or `sink` parameter triggered implicit hook generation | Move custom `=destroy` and related hooks directly after the `type` section; when defining both `=destroy` and `=trace`, forward-declare the second hook | Run `nim c src/main.nim` | <https://nim-lang.org/docs/destructors.html> |
| Unexpected identifier collision or redefinition between `foo_bar` and `fooBar` | Nim compares identifiers with partial case insensitivity: only the first byte is case-sensitive, while remaining ASCII letters ignore case and `_` | Rename colliding symbols and enforce consistent spellings with `--styleCheck:error` (or `--styleCheck:usages`) | Run `nim check --styleCheck:error src/main.nim` | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/nimc.html> |
| `fmt"{msg}\n"` outputs literal `\n` instead of a newline | `fmt"..."` is a generalized raw string literal, so backslash escapes are not interpreted | Use `&"{msg}\n"`, `fmt("{msg}\n")`, or `fmt"{msg}{'\n'}"` | Run unit test asserting expected newline bytes | <https://nim-lang.org/docs/strformat.html> |
| Runtime `KeyError`, `JsonKindError`, `UnpackDefect`, or `FieldDefect` | `jsonNode["k"]` raises on missing keys, `to(node, T)` raises `JsonKindError` on wrong kind, `Option.get()` raises `UnpackDefect` on `none`, and classic case objects raise `FieldDefect` on inactive branch fields | Use `jsonNode{"k"}.getStr()` for optional JSON keys, `Option.isSome`/`get(default)`, and Nim 2.4 sum-type pattern matching (`case x of Branch(f)`) to prevent `FieldDefect` | Run `nim c -r tests/tmain.nim` | <https://nim-lang.org/docs/json.html>, <https://nim-lang.org/docs/parsejson.html>, <https://nim-lang.org/docs/options.html>, <https://nim-lang.org/blog/2026/10/28/nim-240.html> |
| Closures created inside a `for` loop all observe the last iteration's value | Nested procs capture loop variables by reference rather than by value | Wrap the closure creation with `closureScope` (`system`) or `capture` (`std/sugar`) | Run unit test invoking stored closures | <https://nim-lang.org/docs/manual.html> |
| Stale C compiler or linker errors after switching `--cc` or build flags | `nimcache` (`~/.cache/nim/<project>_d` or `_r`) retained objects compiled by the previous backend compiler | Pass `-f` (`--forceBuild:on`) or remove the `nimcache` directory; inspect invoked commands with `--listCmd --hint:exec:on --hint:link:on` | Run `nim c -f src/main.nim` | <https://nim-lang.org/docs/nimc.html> |
| `nimble check` fails with `Package "..." has not synced working copy` | A dependency in `nimble.develop` is at a different revision than `nimble.lock` | Run `nimble sync` to match `nimble.lock`, or update `.nimble` and run `nimble lock` | Run `nimble check` | <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md> |
| Calling `poll()` or `drain()` raises `ValueError` | `std/asyncdispatch` `poll` and `drain` raise `ValueError` when no pending operations exist in the dispatcher | Guard with `hasPendingOperations()` before calling `poll()` or `drain()` | Run `nim c -r tests/tasync.nim` | <https://nim-lang.org/docs/asyncdispatch.html> |

## Diagnostic switches

```sh
# Print search paths and active defines as JSON
nim dump --dump.format:json

# Show every rejected overload candidate and full C compiler/linker commands
nim check --showAllMismatches:on src/main.nim
nim c -f --listCmd --hint:exec:on --hint:link:on src/main.nim
```

## Sources

- <https://nim-lang.org/docs/manual.html> (supports: `gcsafe` rules, `{.threadvar.}` init restriction, `{.effects.}` pragma, open/closed generic symbol lookup and `mixin`, partial case-insensitive identifier equality, loop closure capture with `closureScope` and `capture`)
- <https://nim-lang.org/docs/nimc.html> (supports: `nim dump --dump.format:json`, `--showAllMismatches:on`, `--styleCheck:usages`, `-f`/`--forceBuild:on`, `nimcache` paths, `--listCmd`)
- <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/folder-structure.md> (supports: `nim` ignoring `.nimble`, `Error: cannot open file:<pkg>`, `nimblePath` in `nim.cfg`)
- <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md> (supports: `nimble setup`, `nimble check` unsynced develop error, `nimble sync`)
- <https://nim-lang.org/docs/asyncdispatch.html> (supports: `var` param and `{.raises: [].}` limitations in `{.async.}`, `poll`/`drain` raising `ValueError` with no pending ops, `hasPendingOperations()`)
- <https://nim-lang.org/docs/httpclient.html> (supports: `Undeclared identifier: 'await'` outside async proc)
- <https://nim-lang.org/docs/destructors.html> (supports: `destructor for '...' called here before it was seen in this module` and `=destroy`/`=trace` forward declaration)
- <https://nim-lang.org/docs/strformat.html> (supports: `fmt"..."` raw string literal `\n` gotcha and `&"..."` alternative)
- <https://nim-lang.org/docs/json.html> (supports: `[]` raising on missing keys vs `{}`)
- <https://nim-lang.org/docs/parsejson.html> (supports: `JsonKindError` from `to` macro)
- <https://nim-lang.org/docs/options.html> (supports: `UnpackDefect` from `Option.get()`)
- <https://nim-lang.org/blog/2026/10/28/nim-240.html> (supports: Nim 2.4 sum types preventing `FieldDefect`)
