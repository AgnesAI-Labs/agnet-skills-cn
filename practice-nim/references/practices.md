# Nim practices

Grounded on 2026-12-12.

## Idioms, API design, and resource handling

| Bad practice | Best practice | Failure caused | Source |
|---|---|---|---|
| Taking `seq[T]` or `string` for read-only collection parameters | Take `openArray[T]` (or `openArray[char]` / `openArray[byte]`) | Forces callers holding fixed `array`s or stack buffers to allocate copies | <https://nim-lang.org/docs/manual.html> |
| Taking plain `T` in container-storing procs or returning copies from getters | Annotate consuming parameters with `sink T` and read-only container accessors with `lent T`; declare `proc `=copy`(dest: var T; src: T) {.error.}` on non-copyable handles | Triggers avoidable `=copy`/`=destroy` cycles or permits accidental handle duplication | <https://nim-lang.org/docs/destructors.html> |
| Closing files, sockets, or HTTP clients manually before every return | Use `defer: close(res)` immediately after acquisition inside a proc or block (top-level `defer` is unsupported) | Early returns or raised `CatchableError`s leak file descriptors and sockets | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/httpclient.html> |
| Calling `osproc.close(p)` before the child finishes, or manually closing `p.outputStream` / `p.inputHandle` | Call `waitForExit(p)` before `close(p)`, and let `close(p)` close child handles and streams | Closing a running `Process` forcibly kills it and can leak zombies or ptys; closing handles twice corrupts descriptors | <https://nim-lang.org/docs/osproc.html> |
| Writing a custom `=destroy` for a raw-pointer container without `=wasMoved` and `=trace` | Pair custom `=destroy` with `=wasMoved` (setting pointer fields to `nil`) and `=trace` (forwarding `env` to element `=trace`), keeping `=destroy` non-raising (it is implicitly `{.raises: [].}`) | Moves double-free memory, cyclic graphs inside the container leak under `--mm:orc`, and raising destructors invoke implementation-defined behavior | <https://nim-lang.org/docs/destructors.html> |
| Returning sentinel `-1`, `""`, or `nil` for absence, or inheriting custom errors from `Exception` | Return `Option[T]` (`std/options`) or `Result[T, E]` (`results`, re-exporting `results` from wrapper modules); inherit domain errors from `CatchableError` with an `Error` suffix | Sentinels collide with valid values and `Exception` subclasses bypass `except CatchableError` | <https://nim-lang.org/docs/options.html>, <https://nim-lang.org/docs/nep1.html>, <https://raw.githubusercontent.com/arnetheduck/nim-results/master/README.md> |
| Passing bare `string` or `int` for distinct domain values (paths, IDs, currencies, SQL) | Wrap domain primitives in `distinct` types such as `std/paths.Path` (`distinct string`) and borrow only needed operators | Compiler silently accepts swapped arguments or unvalidated raw strings | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/paths.html> |
| Bare stdlib imports (`import os, tables`) or sharing code via `include` | Qualify standard library imports with `std/` (`import std/[paths, tables]`) and share modules with `import` / `export` | Third-party Nimble packages can shadow bare stdlib names; `include` duplicates declarations across compilation units | <https://nim-lang.org/docs/nep1.html>, <https://nim-lang.org/docs/manual.html> |
| Omitting `{.effectsOf: cb.}` on callback-taking procs or `{.raises: [...].}` on proc types and forward declarations | Annotate callback parameters with `{.effectsOf: cb.}` and write explicit `{.raises: [...].}` on proc types, methods, and forward declarations | Unannotated indirect calls and forward declarations default to raising `Exception`, breaking `{.raises: [].}` callers | <https://nim-lang.org/docs/manual.html> |
| Using `Table` assuming shared reference semantics or indexing `t[k]` without presence checks | Use `Table` for value copies and `TableRef` (`newTable`) for shared mutation; read optional keys via `getOrDefault` or `withValue` | Assigning a `Table` copies the whole table; missing keys in `t[k]` raise `KeyError` | <https://nim-lang.org/docs/tables.html> |
| Storing cross-module macro state in global `{.compileTime.}` variables | Use `std/macrocache` (`CacheTable`, `CacheSeq`, `CacheCounter`), remembering that `CacheTable` keys must be unique | Global `{.compileTime.}` variables break Nim 2.4 parallel incremental builds (`--ic:on`) | <https://nim-lang.org/docs/macrocache.html>, <https://nim-lang.org/blog/2026/10/28/nim-240.html> |
| Breaking NEP-1 API naming (`getLen`, `verbSubject`, unprefixed non-pure enums, `var` for immutable locals, needless macros) | Use `initT` for value types, `newT` for refs, `len` for O(1) getters (`getFoo` when O(n) or side-effecting), `m`-prefix for mutating iterators (`mitems`), past participle for copying transforms (`sorted` vs `sort`), `subjectVerb` (`fileExists`), `{.pure.}` PascalCase or prefixed camelCase enums, `let` over `var`, and `proc` before templates/macros | Breaks caller expectations and triggers `--styleCheck:error` failures | <https://nim-lang.org/docs/nep1.html>, <https://nim-lang.org/docs/apis.html> |
| Committing `nimble.paths` or `nimble.develop` and never testing lower dependency bounds | Commit only `nimble.lock` (let `nimble setup` gitignore `nimble.paths` and `nimble.develop`) and verify lower bounds with `nimble build --resolver:min` | Machine-local paths break other checkouts; untested minimum bounds fail downstream users | <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md>, <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/nimble-reference.md> |

## Code shapes

Non-copyable RAII handle with `=destroy`, `=wasMoved`, and disabled `=copy`:

```nim
import std/posix

type FileHandleBox* = object
  fd: cint = -1

proc `=copy`*(dest: var FileHandleBox; src: FileHandleBox) {.error.}

proc `=wasMoved`*(x: var FileHandleBox) =
  x.fd = -1

proc `=destroy`*(x: var FileHandleBox) =
  if x.fd >= 0: discard close(x.fd)
```

Effect-polymorphic callback API:

```nim
proc applyAll*[T](xs: openArray[T]; cb: proc(x: T)) {.effectsOf: cb.} =
  for x in xs:
    cb(x)
```

## Sources

- <https://nim-lang.org/docs/manual.html> (supports: `openArray`, `defer` scoping and top-level restriction, `distinct` types, `import` vs `include`, `{.raises.}` inference rules on proc types/methods/forward declarations, `{.effectsOf.}`)
- <https://nim-lang.org/docs/destructors.html> (supports: `sink`, `lent`, `=copy` `{.error.}`, `=destroy`, `=wasMoved`, `=trace`, implicit `{.raises: [].}` on `=destroy`)
- <https://nim-lang.org/docs/httpclient.html> (supports: closing `HttpClient` in `try`/`finally` or `defer`)
- <https://nim-lang.org/docs/osproc.html> (supports: `close(p)` warning on running processes causing zombies/pty leaks and not closing returned handles/streams manually)
- <https://nim-lang.org/docs/options.html> (supports: `Option[T]` representing optional values)
- <https://nim-lang.org/docs/nep1.html> (supports: `std/` import prefix, `Error`/`Defect` suffix, `initT`/`newT`, `m`-prefix, past participle, `subjectVerb`, `{.pure.}` enums, `let` over `var`, `proc` before macros)
- <https://nim-lang.org/docs/apis.html> (supports: stdlib API naming table)
- <https://raw.githubusercontent.com/arnetheduck/nim-results/master/README.md> (supports: `Result[T, E]`, `?` propagation, `export results`)
- <https://nim-lang.org/docs/paths.html> (supports: `std/paths.Path = distinct string`)
- <https://nim-lang.org/docs/tables.html> (supports: `Table` value semantics vs `TableRef`, `getOrDefault`, `withValue`)
- <https://nim-lang.org/docs/macrocache.html> (supports: `CacheTable`, `CacheSeq`, `CacheCounter` and unique-key rule)
- <https://nim-lang.org/blog/2026/10/28/nim-240.html> (supports: `--ic:on` multi-process builds incompatible with global `{.compileTime.}` vars)
- <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md> (supports: `nimble setup`, `nimble.lock` committed, `nimble.paths` and `nimble.develop` ignored)
- <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/nimble-reference.md> (supports: `nimble build --resolver:min`)
