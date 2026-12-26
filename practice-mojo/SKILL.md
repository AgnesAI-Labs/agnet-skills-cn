---
name: "practice-mojo"
name_zh: "《Mojo》开发实践"
description: "Use when writing, reviewing, or refactoring Mojo code, including GPU kernels, standard library calls, and Python interop, against the Mojo 1.3 toolchain. Not for MAX model serving or Python-only work."
description_zh: "适用于基于 Mojo 1.3 工具链编写、审查或重构 Mojo 代码，包括 GPU kernel、标准库调用与 Python 互操作。不适用于 MAX 模型服务或纯 Python 工作。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "mojo"
  - "development"
examples:
  - "Use practice mojo for this task"
  - "Help me apply practice mojo to my current project"
examples_zh:
  - "使用《Mojo》开发实践处理此任务"
  - "帮助我将《Mojo》开发实践应用到当前项目中"
---

# Mojo practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Write and review Mojo against the `1.3` syntax, standard library paths, and CLI instead of removed pre-`1.0` spellings.

## Before you write

Read the project's pins and config first: `pixi.toml`, `pixi.lock`, `conda.recipe/recipe.yaml` (`mojo-compiler` pin), `uv.lock` or `requirements.txt`, plus any `justfile`, `Makefile`, or `.pre-commit-config.yaml`. The project's pinned version and existing tools win; a project on Mojo `1.0` keeps `1.0` rules where a later release changed them, and you never raise a pin or migrate tools unless asked.

- Keep MAX and Mojo aligned by installing `max-all` (`pixi` or `conda`) or `max[all]` (`uv` or `pip`); MAX and Mojo use separate version numbers.
- For nightly PyPI installs, pass `--extra-index-url https://whl.modular.com/nightly/simple/` (never `--index-url`, which drops PyPI third-party dependencies).
- `__init__.mojo` makes a directory an importable package and does not support top-level code; re-export with `from .utils import *`.

Grounded on 2026-12-22 against Mojo `1.3.0` (MAX `26.8.0`).

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| `pixi` on `https://conda.modular.com/max/` | `magic` (retired), `pip`, bare `conda`, `uv` | `magic` is retired and Modular's packaging path is conda-native |
| `mojo` at `-Werror` plus `mojo doc --diagnose-missing-doc-strings` | standalone linter (not published) | static checks live inside compiler elaboration and doc validation |
| `TestSuite.discover_tests[__functions_in_module()]()` under `mojo run` | `mojo test` (removed before `1.0`), `pytest` | only test runner shipped with the language |
| Seeded loops over `std.random` Philox with `assert_*` | `Hypothesis`, `proptest` | seeded `std.random` loops with `assert_*` (plus `std.testing` `PropTest` strategies) need no third-party package; `std.random` is not cryptographic |
| Typed error structs with `raises ParseError` | bare `raises` (`Error` message strings) | callers match the type instead of parsing text |
| `mojo precompile` to `$PREFIX/lib/mojo/<name>.mojoc` via `rattler-build` | `.mojopkg`, wheels, source-only delivery | `.mojopkg` was removed in `1.1` and `.mojoc` is compiler-locked to a conda pin |
| `std.benchmark.run()` and the `max` package (`TileTensor`) | hand-rolled timing loops, `std.gpu.*` | `std.benchmark` handles statistics and accelerator APIs left `std` in `26.5` |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `fn` | `def` | `1.1.0`, parse error |
| `alias X = ...` | `comptime X = ...` | `1.1.0` |
| `@parameter if` / `@parameter for` | `comptime if` / `comptime for` | `1.1.0` |
| `@parameter` on a closure | declare captures in `{}` and pass the closure as a value | `1.3`, `@parameter` and `@__parameter` are errors |
| Bare assignment introducing a name in a branch | declare `var x: Int` before the branches | `1.1.0`, compile error |
| `let x = ...` | `var x = ...` | no `let` keyword in any `1.x` release |
| `borrowed` | `imm` | `1.0` |
| `read` | `imm` | deprecated in `1.0`, hard error since `1.1.0` |
| `inout` | `mut` | `1.0` |
| `owned` (argument convention) | `var` | `1.0` |
| `inout self` in `__init__` | `out self` | `1.0` |
| `__copyinit__(inout self, existing: Self)` | `__init__(out self, *, copy: Self)` | `1.0` |
| `__moveinit__(inout self, owned existing: Self)` | `__init__(out self, *, deinit move: Self)` | `1.0` |
| `__del__(deinit self)` | `__deinit__(deinit self)` | `1.0` |
| `@value` | `@fieldwise_init` plus explicit trait conformance | `1.0` |
| `@register_passable` | `RegisterPassable` trait | `1.0` |
| `Stringable`, `__str__` | `Writable`, `write_to` | `1.0` |
| `escaping`, `capturing`, `@__copy_capture` | unified closures, capture list in `{}`; a function passed as a compile-time parameter must be `thin` | `1.3`, `capturing` and `@__copy_capture` removed |
| `constrained(cond, msg)` | `comptime assert cond, msg` | current in `1.2` |
| `Trait where False` to opt out | `struct H(not Trait):` | `1.2`, old spelling still works |
| `where (cond, "msg")` | `where cond else "msg"` | `1.2`, old spelling planned for deprecation |
| `async def` / `await`, unstable | `__async def` / `__await` (do not use yet; runtime unfinished and private) | `1.2`, bare form warns |
| `()` as a type | `Tuple[]`, because `()` is now a value | `1.2` |
| `DynamicVector[T]` | `List[T]` | before `1.x` |
| `InlineArray[T, N]` | `Array[T, N]` | `1.0` |
| `[1, 2, 3]` assumed to be `List` | unannotated `[1, 2, 3]` is `Array[Int, 3]` (no `append`); annotate `List[Int]` or use a comprehension | `1.0` |
| `StringSlice` | `StringSpan` | `1.0` |
| `size` in type and member names | `length` | `1.0` |
| `UnsafePointer[T, O]` | `Pointer[T, O]` | `1.0` |
| `MutUnsafePointer` / `ImmUnsafePointer` | `MutPointer` / `ImmPointer` | `1.0` |
| `OptionalPointer`, `OptionalUnsafePointer` | `Optional[Pointer[T, origin]]` | `1.0` |
| `from collections import ...` | `from std.collections import ...` | `1.0` |
| `std.hashlib` | `std.hash` | `1.2` |
| `hash(text.ptr(), text.byte_length())` | `hash_bytes(text.as_bytes())` | `1.2` |
| `String.isspace()` | `String.is_ascii_whitespace()` | deprecated in `1.2`, removed in `1.3` |
| `MutStringSpan`, `MutStringSlice`, `StringSpan[mut=True]` | immutable `StringSpan` | `1.2`, removed |
| `UInt16.from_bytes[big_endian=True](b)` | `UInt16.from_bytes[endian=.big](b)` | `1.2` |
| `is_big_endian()` / `is_little_endian()` | compare `Endian.native()` with `.big` | deprecated in `1.2`, removed in `1.3` |
| `v.reduce[add]()` | `v.reduce(add)`, `v.reduce[2](add)` | `1.2` |
| `t^.consume_elements[handler]()` | `t^.consume_elements(handler)` | `1.2` |
| `has_nvidia_gpu_accelerator()` | `default_accelerator().is_nvidia_gpu()`, with `from max.gpu.host import default_accelerator` | `1.2`, removed; `default_accelerator()` left `std.sys` in `1.3` |
| `CoordLike.sum()`, `Coord.inner_product()` | `product()`, or iterate and add | `1.2`, removed |
| `mojo test` | `mojo run` on a `TestSuite` file | before `1.0` |
| `.mojopkg` package files | `.mojoc` from `mojo precompile` | `1.1`, removed |
| `std.gpu.{compute,host,memory,sync}` | the `max` package | `26.5` |
| `magic` CLI | `pixi` CLI | retired |
| `case .Some(x)`, `case .None` on `Optional` | `case .some(x)`, `case .none` | `1.3`, no deprecated alias |
| `s.find(x) == -1`, `s.find(x) != -1`, `if s.find(x):` | `x not in s`, `x in s`, or `if case .some(i) = s.find(x):` for the offset | `1.3`; `find()` and `rfind()` return `Optional[Int]`, and the old forms compile but give the wrong answer |
| `Int.MAX`, `UInt8.MIN`, `Float32.MAX_FINITE`, `Ordering.SEQUENTIAL` | `Int.max`, `UInt8.min`, `Float32.max_finite`, `Ordering.sequential` | `1.3`, old names deprecated |
| a pointer or span from `List`, `String`, or `Optional` used after its owner is mutated | take it again after the mutation; leave its origin unbound (`Span[Byte, _]`) | `1.3`, compile error |

- Declarations and keywords: `var` and `ref` are hard keywords; `imm`, `mut`, `out`, and `deinit` are soft keywords valid as local names but invalid as argument names (`def cmp(got: T, imm: T)` fails). The walrus operator only assigns to an existing variable (`if var id := map.get("k"):` fails; declare `var id: Optional[Int]` first).
- Compile-time work: Use `comptime assert` to check parameters where they are in scope. Passing a `comptime` value where a runtime `Int` is expected erases it.
- Structs: qualify struct parameters with `Self` inside the struct body (`var data: Self.T`). Types without `ImplicitlyCopyable` (such as `Dict`) require `.copy()` or transfer `^`.
- Pattern matching (stabilized in `1.2`): unwrap `Optional` with `if case .some(x) = opt:` plus an `else` branch for the empty case, or with `opt.or_else(default)`; avoid `.value()`, which aborts on an empty `Optional`. In `match`, a bare name binds (`case == W:` or `case == (e + 1):` to compare; dotted paths like `case .float32:` compare without `==`). Guards do not count toward exhaustiveness. `comptime match` binds parameters and rejects `var` and `ref`.
- Strings: UTF-8 byte indexing uses `s[byte=i]` (`s[i]` and `s[0:10]` do not compile); `len(s)` is deprecated in favor of `s.byte_length()`, and `s.count_codepoints()` differs for non-ASCII. `split`, `removeprefix`, and `removesuffix` return `StringSpan` views (wrap in `String(...)` to own). Use t-strings (`t"x={x}"`).
- Collections and memory: `List` has no variadic positional constructor (`List[Int](1, 2, 3)` fails) and rejects negative indices at compile time; `Dict` iteration yields entries directly (`entry.key`, not `entry[].key`). Default to `List[Float32](length=n, fill=0)` for owned buffers; `alloc` takes a `Layout` (`alloc(Layout[Int32](length=4))`, after `from std.memory import Layout, alloc, dealloc`) and returns a linear `Allocation` that must be consumed by `dealloc(allocation^)` on every path (or stored on a struct and freed in `__deinit__`). Write no `unsafe_alloc`, `unsafe_free`, or `Pointer.free()`.
- Pointers, origins, and lifetimes: `Pointer` is non-nullable; use `ImmPointer[T, _]` for reads and `MutPointer[T, _]` for writes, and never write `AnyOrigin`, `UnsafeAnyOrigin`, or `.as_unsafe_any_origin()`. GPU kernel entry points are the exception (`enqueue_function` rejects `_` and takes `ImmUnsafeUntrackedOrigin`/`MutUnsafeUntrackedOrigin`, named without `Unsafe` before `1.3`; keep helpers on `_`). Mojo destroys values after last use, not at end of scope; keep async-read buffers alive with `_ = buf^`.
- Numeric, SIMD, and FP: no implicit conversion between numeric variables (`Float32(my_int)`), while literals adapt to context. Write `SIMD[.float32, 4]` where the expected type is known. `min` and `max` are free functions in `std.math`; use `v.gt(0.0)` and `mask.select(a, b)` for lane masks, and `v.reduce_add()`, `v.reduce_max()`, `v.reduce_min()`. `--fp-mode contract=fast` is the default and fuses FMA across statements; pass `--fp-mode contract=off` for strict IEEE behavior. Use `WARP_SIZE` instead of hard-coded `32` and `std.math` helpers (`ceildiv`, `align_up`, `divmod`; `sigmoid` lives in `nn.activations`); avoid redundant `rebind` or cross-layout `rebind`.
- Errors, interop, and tooling: raise typed error structs in libraries (`def parse(s: String) raises ParseError -> Int:`) and keep plain `raises` for `main` and tests. `.mojoc` files are compiler-version locked; recompile to rename a package. Treat `--experimental-fixit` as unsafe.
- Testing and packaging: mirror `src/` with `test/test_<module>.mojo`. Pass at most one filter flag per invocation (`--skip`, `--only`, `--skip-all`; unmatched names exit non-zero). In `conda.recipe/recipe.yaml`, `source.rev` must be a full 40-character commit SHA, write to `$PREFIX/lib/mojo/<name>.mojoc`, pin `mojo-compiler` in `requirements.build`, and use `${{ pin_compatible('mojo-compiler') }}` in `requirements.run`.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under `timeout` from the project root inside `pixi shell`. Prefer the project's own recipe, `justfile`, or pre-commit hook when one exists. `mojo format` documents no check-only flag, so format a temporary copy and diff it against the tree.

```bash
timeout 120 bash -c 'tmp=$(mktemp -d) && trap "rm -rf -- \"\${tmp:?}\"" EXIT && cp -a src test "$tmp/" && mojo format -l 80 "$tmp/src" "$tmp/test" && diff -ru src "$tmp/src" && diff -ru test "$tmp/test"'
timeout 300 mojo precompile src/<package> -o /tmp/<package>.mojoc -Werror
timeout 300 mojo doc --diagnose-missing-doc-strings -Werror -o /dev/null src/<package>
timeout 300 mojo run -I src test/test_<module>.mojo --skip-all
timeout 600 mojo run -I src test/test_<module>.mojo
timeout 900 mojo build --sanitize address -g src/main.mojo -o /tmp/app
```

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
