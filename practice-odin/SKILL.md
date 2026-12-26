---
name: "practice-odin"
name_zh: "《Odin》开发实践"
description: "Use when writing, reviewing, or refactoring Odin code, or settling a design question about allocators, error handling, #soa layouts, or tests. Not for other languages or repository and CI setup."
description_zh: "适用于编写、审查或重构 Odin 代码，或确定关于分配器、错误处理、#soa 布局或测试的设计问题。不适用于其他语言或仓库与 CI 配置。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "odin"
  - "development"
examples:
  - "Use practice odin for this task"
  - "Help me apply practice odin to my current project"
examples_zh:
  - "使用《Odin》开发实践处理此任务"
  - "帮助我将《Odin》开发实践应用到当前项目中"
---

# Odin practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes how an agent writes Odin for the dev-2026-12 compiler: the current `core:os`, reflection, container, and sort APIs, and the vet gate that checks the result.

## Before you write

Grounded on 2026-12-12 against Odin dev-2026-12.

Read `ols.json`, `odinfmt.json`, the build scripts (`Makefile`, `justfile`, `build.sh`, `build.bat`), CI workflows, and file-level `#+build`, `#+feature`, and `#+vet` tags. Check `odin version` before editing. The project version and style flags win over this skill: never raise a toolchain pin, change `-collection` paths, or emit an API newer than the pinned Odin release unasked.

- Every `.odin` file in a directory shares one `package` declaration. Compile a standalone file with `odin run main.odin -file`.
- `base:`, `core:`, and `vendor:` live beside the `odin` binary; `ODIN_ROOT` overrides that. Register other libraries with `-collection:<name>=<path>`, which works for `import` and `foreign import` since `dev-2026-08`.
- Prefer platform file suffixes (`foo_linux.odin`) to `#+build` tags when suffixes cover the target matrix.
- Confined builds: `-sandbox-root:<dir>` restricts imports to declared roots, and `-path-prefix-map:<old>=<new>` rewrites `#file`, `#directory`, `ODIN_ROOT`, and debug paths (`dev-2026-12`).
- `ols` reads `collections`, `profiles`, and `checker_args` from `ols.json`. Its `builtin/` folder must sit beside the `ols` binary or be named by `OLS_BUILTIN_FOLDER`.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatting | `odinfmt` from `DanielGavin/ols` | manual formatting | It is the AST formatter that ships with `ols`; `-w` rewrites files in place. |
| Linting | `odin check -vet` with the flags in Check the work | `olt` tree-sitter linter (pre-1.0) | The compiler's type, escape, and atomic analyses use the real checker. |
| Dependencies | Vendored directories wired with `-collection:<name>=<path>` | third-party package managers | Odin ships no official package manager by design. |
| Compression | `core:compress/deflate` with `compress.Options` caps | `core:compress/zlib`, `core:compress/gzip` | The zlib and gzip packages are deprecated in `dev-2026-11`; `deflate` bounds output. |
| Property testing | `core:testing` loops with runner seed replay | third-party property libraries | No stable, maintained third-party library exists; `ODIN_TEST_RANDOM_SEED` replays a failure. |
| TLS and async I/O | `core:crypto/tls` with `core:crypto/cert_store`; `core:nbio` | C TLS shims and raw sockets | First-party TLS 1.3 client (`dev-2026-12`); `nbio` wraps IOCP, `io_uring`, and `kqueue`. |
| Error handling | Typed `enum` or `union #shared_nil` with `or_return` and `@(require_results)` | `bool` status returns | The compiler checks exhaustive switches and flags discarded errors. |
| Arena allocation | `core:mem/virtual` `Arena`, with `.Single_Thread` when unshared | ad hoc `new` and `free` pairs | Bulk `free_all` per subsystem or frame. |
| Logging | `core:log` through `context.logger` | `core:fmt` prints in libraries | Callers control the sink and level; `log.error` fails a test. |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `data, ok := os.read_entire_file(path)` | `data, err := os.read_entire_file(path, context.allocator)` | dev-2026-03 |
| `os.Handle`, `os.Errno`, `os.get_last_error()`, `err == 0` | `^os.File`, `os.Error`, `err == nil`, `os.General_Error.Is_Dir` | dev-2026-03; `== 0` removed in dev-2026-09; `Is_Dir` in dev-2026-12 |
| `import "core:os/os2"` or `import "core:os/old"` | `import "core:os"`; `core:os/old` was removed | dev-2026-03; dev-2026-09 |
| `case runtime.Type_Info_Struct:` in a reflection switch | `case ^runtime.Type_Info_Struct:`; the value form warns | dev-2026-12 |
| `info.usings[i]` | `info.field_flags[i]` with `.Using`, `.Subtype`, `.Soa_Split` | dev-2026-12 |
| `using x` statement or `proc(using x: ^T)` | Explicit field access, or `using` or `#subtype` on struct fields; a `using` statement needs `#+feature using-stmt` | dev-2026-02 |
| Assign a derived value to a `using` subtype value | Pass by pointer or copy fields; the cut-down assignment is a compile error | dev-2026-12 |
| `core:container/small_array` `Small_Array(N, T)` | `[dynamic; N]T` and `#soa[dynamic; N]T`; check `n := append(&buf, v)`, because a full buffer returns `0` | dev-2026-04; dev-2026-12 |
| Treat `soa.field` as a multi-pointer `[^]T` | `soa.field` is a bounds-checked slice `[]T` | dev-2026-12 |
| `slice.sort_by` as a value, or an `a <= b` comparator | `slice.sort_by` is a procedure group over a stable in-place sort; the comparator is strict `a < b`; use `slice.cold_sort*` on cold paths | dev-2026-12 |
| `core:compress/zlib`, `core:compress/gzip`, `max_output_size` | `core:compress/deflate` with `compress.Options`, for example `deflate.compress_zlib` and `deflate.decompress_gzip` | dev-2026-11; dev-2026-12 |
| Allocating `core:bytes` procedures used as a single return | They return an `#optional_allocator_error` result | dev-2026-12 |
| `arena.total_used` or `arena.curr_block.used` | `virtual.arena_total_used(&arena)`; the fields stay stale until a block switch | dev-2026-12 |
| `base64.decode` with `dst`; `csv` `multiline_fields`; `ok` bools in `hex`, `hxa`, `ini`, `pem` | Strict RFC decoding with typed errors; `base64.decode` drops `dst`; `csv` drops `multiline_fields`; a failed `cbor` unmarshal leaves allocations for the caller | dev-2026-12 |
| Ignoring `core:strconv` unquote errors or short writes | Unquote returns errors; writers report short buffers | dev-2026-12 |
| Unguarded `linalg.normalize`; vector `eta` in `refract`; mutating reads in `big` | `normalize` guards zero; `refract` takes a scalar `eta`; `big` reads never write | dev-2026-12 |
| Reading `core:sys/info` globals filled in `@(init)` | Call the accessor procedures | dev-2026-03 |
| Assuming zero padding or byte widths in `core:fmt` | Space-padded unless the `0` flag is given; width counts runes | dev-2026-11 |
| Assuming PCG64 output from the default generator | `core:math/rand` defaults to `chacha8rand`, seeded from system entropy | dev-2026-02 |
| `mem.DEFAULT_PAGE_SIZE` | `mem.PAGE_SIZE` | dev-2026-07 |
| `import "vendor:libc"` | `import "vendor:libc-shim"` | dev-2026-02 |
| `-define:NAME="val"` expecting quote stripping | `-define:NAME=val`; the `#config` default type parses it and quotes stay literal | dev-2026-12 |
| Raw backtick multi-line strings with manual trimming | `"""` or triple-backtick strings normalized to the closing delimiter's indent | dev-2026-09 |
| `expand_values(x)` only | `**x` shorthand or `expand_values(x)` | dev-2026-06 |
| `auto_cast` in production code | `T(x)` or `cast(T)x`; `T(x)` also works for polymorphic `T` | dev-2026-12 |
| `i++`, `i--`, `while cond {}` | `i += 1`, `for cond {}` | always |
| `defer` runs at procedure exit, as in Go | `defer` runs at lexical block exit in LIFO order, after return values are captured; it does not run on `assert` failure or `panic` | always |
| Mutating `context` fields inside a loop | `context` is copy-on-write per scope; bind a pointer in `context.user_ptr` before the loop; in `proc "c"` callbacks, assign `context = runtime.default_context()` first | always |
| Casting through `rawptr`, `uintptr`, or `transmute` to silence a warning | Those casts opt out of escape tracking and `-vet-nil-deref`; fix the flow instead | always |
| Stack memory returned or stored past its frame | Flow-based escape analysis rejects it | dev-2026-11; faster in dev-2026-12 |
| Element pointers kept across `[dynamic]T` appends | Appends move the buffer; use `core:container/xar` for stable addresses or `core:container/handle_map` for generational handles | dev-2026-02 |
| `#no_alias` on any parameter | Only on pointer, `[]T`, `string`, `[dynamic]T`, `#soa[]T`, or `#soa[dynamic]T` parameters that cannot alias | dev-2026-12 |
| Bare `union` as a sum type that must hold a variant | `union #no_nil` with two or more variants; `union #shared_nil` for error unions, where each enum's `.None` equals `nil` | always |
| Fallible procedure without `@(require_results)`; `or_return` with unnamed returns | Mark fallible procedures `@(require_results)`; name every return value when using `or_return` | always |
| `#soa` storage with plain parallel arrays | `#soa[N]T`, `#soa[]T`, `#soa[dynamic]T`, `#soa[dynamic; N]T`; add `#soa_split` on fields that should become columns | dev-2026-12 |
| Unpaired atomic memory orderings | Odin analyses orderings by default; `-vet-atomic-access` flags plain access to atomic locations outside locks | dev-2026-11 |
| `core:thread` pools without teardown | Destroy pools with `thread.pool_destroy` | always |
| Inline `asm` that touches the stack pointer | Add `#align_stack`; `asm` calls reject `"odin"` callees; templates are experimental on amd64, arm64, and riscv64 | dev-2026-09; dev-2026-12 |
| `:=` that shadows a parameter | `n := n` makes a mutable local copy without tripping `-vet-shadowing` | always |
| Exported helpers in a package | `#+private` (package) or `#+private file` above `package`; or `@(private)` or `@(private="file")` on one item | always |
| Virtual arena in a single-threaded program | `arena.flags += {.Single_Thread}` skips the atomic operations | dev-2026-12 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the project's build and test scripts first when they exist. Otherwise run these under `timeout`.

- Format check, failing on any file whose formatted output differs: `timeout 120 sh -c 'for f in $(find src -name "*.odin"); do odinfmt -stdin < "$f" | diff -q - "$f" >/dev/null || { echo "unformatted: $f"; exit 1; }; done'`. Replace `src` with the source directories. `odinfmt -w` rewrites files in place and reports no drift.
- `timeout 120 odin check . -vet -vet-nil-deref -vet-uninitialized -vet-atomic-access -vet-style -vet-tabs -disallow-do -warnings-as-errors`
- `timeout 300 odin test . -all-packages -define:ODIN_TEST_FANCY=false`
- `timeout 300 odin test . -all-packages -sanitize:address -define:ODIN_TEST_FANCY=false`
- `timeout 300 odin build . -debug`

Notes: `-sanitize:` takes one value per invocation, and `#must_tail` can interfere with `-sanitize:address`. Replay a failing random test with `-define:ODIN_TEST_RANDOM_SEED=<seed>`. `ODIN_TEST_INLINE=true` runs tests on the main thread. The Odin CI script runs `-vet -vet-tabs -strict-style -vet-style -warnings-as-errors -disallow-do`; add `-strict-style` when the project follows it.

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
