# Nim testing

Grounded on 2026-12-12.

## Unit, integration, property, and fuzz tools

- `std/unittest`: built-in test DSL with `suite`, `test`, `setup`, `teardown`, `check`, `require`, `expect`, and `checkpoint`; exits `0` on pass and `1` on failure (<https://nim-lang.org/docs/unittest.html>).
- `testament`: official process-isolated test runner shipped with Nim, supporting compile-failure (`action: "reject"`), inline diagnostics (`#[tt.Error ... ]#`), flag matrices, multi-target runs (`c`, `cpp`, `js`, `objc`), and Linux x86_64 Valgrind checks (`valgrind: true`) (<https://nim-lang.org/docs/testament.html>).
- Property testing: follow `SKILL.md` with seeded `std/random` (`initRand(seed)`) loops inside `std/unittest`, logging the seed via `checkpoint` so every failure reproduces (<https://nim-lang.org/docs/random.html>, <https://nim-lang.org/docs/unittest.html>).
- Structured coverage-guided fuzzing: `drchaos` binds Nim types to Clang/LLVM libFuzzer via `defaultMutator` / `customMutator` (<https://raw.githubusercontent.com/status-im/nim-drchaos/master/README.md>).
- Doctests: `nim doc` compiles and runs `runnableExamples:` blocks by default (pass `--docCmd:skip` only when skipping execution) (<https://nim-lang.org/docs/nimc.html>).

```sh
# std/unittest: single test, suite, glob filter, and fail-fast mode
timeout 300 nim c -r tests/tparser.nim "parser::decode*"
timeout 300 nim c -r -d:nimUnittestAbortOnError:on tests/tparser.nim

# testament: single test, flat/nested directory globs, and HTML report
timeout 300 testament run tests/category/tparser.nim
timeout 300 testament pattern "tests/*.nim"
testament html

# drchaos structured fuzz target (Clang libFuzzer + ASan + UBSan)
nim c --cc:clang --mm:orc -d:useMalloc \
  -t:"-fsanitize=fuzzer,address,undefined" \
  -l:"-fsanitize=fuzzer,address,undefined" \
  -d:nosignalhandler --nomain:on -g fuzz/fparser.nim
```

To reproduce a `drchaos` crash, recompile the fuzz target with `-d:debug` and pass the crashing input file path as an argument (<https://raw.githubusercontent.com/status-im/nim-drchaos/master/README.md>). When emitting CI reports with `std/unittest.newJUnitOutputFormatter(stream)`, call `formatter.close()` explicitly so the XML report finalizes (<https://nim-lang.org/docs/unittest.html>).

## Seeded property test and Testament compile-reject spec

```nim
import std/[random, strutils, unittest]

proc encodeDecimal(n: int): string = $n
proc decodeDecimal(s: string): int = parseInt(s)

test "round-trip property":
  let seed = 0x5EED_1234'i64
  var rng = initRand(seed)
  checkpoint("seed=" & $seed)
  for _ in 0..<500:
    let n = rng.rand(-10_000..10_000)
    check decodeDecimal(encodeDecimal(n)) == n
```

```nim
discard """
  action: "reject"
  errormsg: "type mismatch"
  matrix: "--mm:orc; --mm:orc --strings:sso"
"""
type Port* = distinct uint16

proc listenOn*(port: Port) = discard port

listenOn(8080)
```

## Nim-specific test smells

| Smell | Failure caused | Fix | Source |
|---|---|---|---|
| Using `assert` inside `std/unittest` or under `-d:danger` / `--assertions:off` | `assert` generates no code under `--assertions:off` or `-d:danger`, and aborts via `AssertionDefect` instead of recording checkpoints and running `teardown` | Use `check` (continues test), `require` (stops current test cleanly), or `doAssert` / `doAssertRaises` (remains active even under `--assertions:off` and `-d:danger`) | <https://nim-lang.org/docs/assertions.html>, <https://nim-lang.org/docs/unittest.html> |
| Passing mixed numeric literals to `check` (such as `check 4.0 == 2 + 2`) | The `check` macro rewrites subexpressions into temporaries for checkpoints, breaking implicit literal conversions that `doAssert` accepts | Match operand types explicitly (`check 4.0 == float(2 + 2)`) | <https://nim-lang.org/docs/unittest.html> |
| Nesting `test` blocks expecting parent failure propagation | A failing nested `test` does not mark the parent `test` as failed | Keep `test` blocks flat inside `suite` | <https://nim-lang.org/docs/unittest.html> |
| Relying on global `randomize()` or top-level mutable state outside `setup:` | Unrecorded seeds cannot be replayed and shared state makes test outcomes depend on execution order or CLI filters | Initialize per-test fixtures in `setup:`/`teardown:` and use a local `var rng = initRand(seed)` logged with `checkpoint` | <https://nim-lang.org/docs/unittest.html>, <https://nim-lang.org/docs/random.html> |
| Skipping `--strings:sso` when testing low-level string code | Pointer or CoW assumptions that accidentally pass on default strings crash or corrupt memory under `--strings:sso` | Run tests both without and with `--strings:sso` (for example via Testament `matrix:`) | <https://nim-lang.org/blog/2026/10/28/nim-240.html>, <https://nim-lang.org/docs/testament.html> |
| Mutating the input parameter or calling `echo` inside a `drchaos` fuzz target | Mutating fuzz input breaks `drchaos` invariants; `echo` collapses fuzzing throughput | Keep fuzz input read-only (enforce with `func` + `{.experimental: "strictFuncs".}` for `ref` types) and use `debugEcho` only while reproducing a crash | <https://raw.githubusercontent.com/status-im/nim-drchaos/master/README.md> |
| Assuming `testament all` runs files placed directly under `tests/*.nim` | `testament all` only runs `tests/<category>/*.nim` and skips top-level `tests/*.nim` | Place tests in category subdirectories or invoke `testament pattern "tests/*.nim"` | <https://nim-lang.org/docs/testament.html> |

## Sources

- <https://nim-lang.org/docs/unittest.html> (supports: `suite`/`test`/`setup`/`teardown`/`check`/`require`/`expect`/`checkpoint`, CLI pattern filters `suite::test*`, `-d:nimUnittestAbortOnError:on`, `JUnitOutputFormatter.close()`, mixed-type `check` limitation, nested-test failure caveat)
- <https://nim-lang.org/docs/testament.html> (supports: `testament run`, `testament pattern`, `testament all` category-dir rule, `testament html`, `discard """ ... """` spec keys `action`, `matrix`, `targets`, `valgrind`, inline `#[tt.Error]#`)
- <https://nim-lang.org/docs/assertions.html> (supports: `assert` disabled under `--assertions:off` / `-d:danger`, `doAssert` and `doAssertRaises` always active)
- <https://nim-lang.org/docs/random.html> (supports: `initRand(seed)` deterministic state vs global `randomize()`)
- <https://nim-lang.org/docs/nimc.html> (supports: `nim doc` running `runnableExamples` and `--docCmd:skip`)
- <https://nim-lang.org/blog/2026/10/28/nim-240.html> (supports: testing both with and without `--strings:sso`)
- <https://raw.githubusercontent.com/status-im/nim-drchaos/master/README.md> (supports: `drchaos` `defaultMutator`/`customMutator`, Clang libFuzzer + ASan + UBSan compile flags, `-d:debug` crash repro, no input mutation, no `echo` in fuzz target)
