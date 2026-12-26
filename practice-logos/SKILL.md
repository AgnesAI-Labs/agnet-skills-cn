---
name: "practice-logos"
name_zh: "《LoGOs》开发实践"
description: "Use when writing, reviewing, or refactoring LoGOs code in .lgo files, when a logos.toml sits beside go.mod, or when a Go module is migrated to LoGOs or ejected back to Go. Not for plain Go work that never mentions logos."
description_zh: "适用于编写、审查或重构 `.lgo` 文件中的 LoGOs 代码，在 `logos.toml` 与 `go.mod` 并存时使用，或把 Go 模块迁移到 LoGOs 或迁回 Go 时。不适用于从未提及 logos 的普通 Go 工作。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "practice"
  - "logos"
  - "creative"
examples:
  - "Use practice logos for this task"
  - "Help me apply practice logos to my current project"
examples_zh:
  - "使用《LoGOs》开发实践处理此任务"
  - "帮助我将《LoGOs》开发实践应用到当前项目中"
---

# LoGOs practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill makes an agent write `.lgo` code in the shipped forms, keep module and package kinds pure, and prove the result with `logos` commands. LoGOs is a fork of the Go toolchain: one binary runs as `go` or `logos`, and every valid Go program keeps its Go meaning.

## Before you write

Read the project's pins and configuration first: the `go` line in `go.mod` and `go.work`, `logos.toml` beside `go.mod`, and any `AGENTS.md` in the tree. The project's pins win. When the tree reports another baseline than the one grounded here, work inside the tree and say so. Never raise a pin, add a `logos.toml`, convert a Go module to LoGOs, or eject a copy unless the task asks.

Only `logos` selects the `.lgo` language. Plain `go` ignores `.lgo` files, so `go build` and `go test` do not check LoGOs code. The standard library, the module model, `gofmt`, `gopls`, and `go vet` on Go source stay Go.

`logos.toml` is the project's settings file. Its keys an agent must respect:

- `[build] cgo` defaults to `forbid` in a LoGOs main module. `import "C"` fails until `cgo_allowlist` names the package with a path glob.
- `[build] opt_level` defaults to `O2` under `logos` and `O1` under `go`. `target_cpu` defaults to `deterministic`, which sets GOAMD64 v3 and GOARM64 v8.2.
- `[lints]` sets one severity per group. Defaults: `correctness` and `concurrency` are `forbid`; `slop` and `complexity` are `deny`; `perf`, `style`, `suspicious`, and `portability` are `warn`; `pedantic` is `allow`.
- `[lints.thresholds]` defaults: nesting depth 3, cognitive complexity 15, function lines 60, parameters 4, `max_ctfe_steps` 100000.

`forbid` cannot be lowered by configuration, and an allow directive on it is itself `correctness::allow_forbidden_rule`. `deny` fails the build unless `//logos:allow(<rule>)` precedes the statement or declaration.

Grounded on 2026-12-12 against LoGOs go1.27.5.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter | `gofmt` on `.go` files; hand-kept layout in `.lgo` | a `logos fmt` command | no `.lgo` formatter exists, and `logos-doc/SPEC.md` Sec 1.3 forbids one |
| Linter | `logos lint` | `golangci-lint` on `.lgo` files | golangci-lint loads `.go` files only, so it reports no LoGOs rule |
| Type checker | `logos build` | `go build` | plain `go` ignores `.lgo` files, so only `logos` checks LoGOs types |
| Test runner | `logos test` over `_test.lgo` files with `testing` | `go test` with `testify` | the runner and the library ship with the toolchain |
| Property testing | `testing.F` fuzz targets in `_test.lgo` files | `gopter`, `rapid` | first-party in `testing`, so the project adds no dependency |
| Concurrency | `go group` with `logos/sync.Locked[T]` and `Hot[T]` | `sync.WaitGroup`, `x/sync/errgroup` | a bare `go` outside a group is a compile error |
| Project tools | `tool` directives in `go.mod` | a checked-in tools package | `logos-doc/SPEC.md` Sec 0.1 names the `tool` directive for project tools |

Support packages: `logos/rt`, `logos/sync`, `logos/arena`, `logos/io`, `logos/enum`, `logos/json`, and the virtual `comptime` package. The lowered forms call them, so no wrapper layer is needed.

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Each row is a form an agent writes from Go or older LoGOs memory, the form to write instead, and the milestone that shipped it (`logos-doc/IMPLEMENTATION.md` milestone index) or `current` when no milestone applies.

| Form an agent writes | Write instead | Since |
|---|---|---|
| `if err != nil { return ..., err }` after each call | `x := f()?`, or `f()?` for a call whose only result is `error` | M1 |
| `f(g()?)`, which fails with `correctness::misplaced_try` | `v := g()?` on its own statement, then `f(v)` | current |
| `?` after a call whose last result is a named type whose underlying type is `error` | `?` needs the last result to be exactly `error`; the named type does not qualify. The enclosing function's last result must also be exactly `error`, or the statement fails to compile | current |
| `defer f()` for cleanup whose error must reach the caller | `defer f()?` joins a non-nil cleanup error into the error result | current |
| `defer tx.Rollback()` that also runs on success | `errdefer tx.Rollback()?`, which runs on an error return, a panic, or `runtime.Goexit` only | M1 |
| relying on `errdefer` after a later deferred named function panics or calls `runtime.Goexit` | known limit: the `errdefer` is skipped after a successful return | current |
| reading the results of an `.lgo` callee before the error check | read them after the `err == nil` proof, or the code fails with `correctness::result_before_error_check` | current |
| `var p *T`, `new(S)`, `var s S`, or `S{}` where `S` has a non-nil pointer field | an optional pointer: `var u *User?`, read with `u?.Name ?? "anon"`; the zero forms report `correctness::nonnil_uninitialized` | M3 |
| `nil` assigned to `*T` | `T?` for absence, and non-nil `*T` otherwise; `correctness::nil_to_nonnil` denies it | M3 |
| `make([]*T, n)` with a non-constant `n` or a constant above 0 | `make([]*T, 0, n)` | current |
| `if v, ok := m[k]; !ok` for every map read | `v := m[k] ?? d`; `m[k]` has type `V?`. Keep the two-value form only where Go's meaning is wanted | M3 |
| a nil test on a struct field to narrow a pointer | copy the field to a local first; a nil test on a field does not narrow | current |
| `&x` or a `goto` in the function, expecting narrowing to hold | both disable narrowing; a later assignment ends it | current |
| a Go pointer stored into a `*T` location | compare with `nil` first; the store wraps `logos/rt.MustNonNil` and panics with `logos: nil from Go value stored into non-nil *T at <file>:<line>` | current |
| `a ?? b \|\| c` assuming `\|\|` binds tighter | `??` binds less tightly than `\|\|` and groups to the right; it evaluates its right side only when the left is none | current |
| a closed union used as a value with a `~` term | a closed union is a finite list of terms without `~`; a `~` union stays a constraint, and as a value it fails with `correctness::open_union_value` | M2 |
| assigning a non-member to a closed union | `correctness::union_nonmember`; assign only a listed member | M2 |
| an exhaustive `switch x.(type)` that skips a member | cover every member and `nil`, or add `default`; a type switch expression needs full coverage, a value switch expression needs `default`; a miss reports `correctness::nonexhaustive_switch` | M2 |
| a single-value assertion of a non-member | it panics with `interface conversion: <T> is not a member of <pkg>.<U>`; the comma-ok form yields `false` | current |
| a struct with the property's fields but no `: I` clause | `correctness::property_requires_conformance`; add `: I`, which generates `Logos_GetF` and `Logos_SetF`; a read-write property needs a pointer receiver; a missing property reports `correctness::property_unsatisfied` | current |
| `&c.HP` on a property | `correctness::property_address` | current |
| `type S struct { ... }` with no interface assertion | `type S struct : I, J { ... }` asserts that `*S` implements each listed interface; a missing method reports `correctness::assertion_failed` | current |
| identifiers starting with `_logos_` or `Logos_`, or containing `_logosct` | reserved; they report `correctness::reserved_identifier` | current |
| a hand-written filter or map loop | `xs.filter(x => x > 0).map(x => 2 * x)`; chain methods are `filter`, `map`, `find`, `any`, `all`, `sortBy`, `first`, `last`, `get`, `take`, `drop`, `sum`, and `count`; `find`, `first`, `last`, and `get` return `T?` | M6 |
| a chain lambda that writes its parameter or the receiver | `correctness::const_view_mutation`; a lambda also needs a target function type or it reports `correctness::lambda_needs_target` | M6 |
| `fmt.Sprintf` to build a message | `$"User {name} has {n} items"`; operands are never read as a format string; `{{` and `}}` give literal braces | M6 |
| `t.0` tuple access | `t.name` or `host, port := api` | M6 |
| `f(x = 1)` named arguments | `correctness::named_argument`; the only `name = value` argument is `limit = N` in a group or a chain stage | current |
| a closure literal with a closing `return` that produces an `iter.Seq` or `iter.Seq2` | `yield` writes the generator with no closure literal and no closing `return`; a `return` with values in it reports `correctness::generator_return_value` | current |
| `defer` that must run at the end of each loop iteration | `scope defer f()` runs at block exit, including each loop iteration | current |
| `const []T`, `const *T`, or `const map[K]V` that the code later mutates | a const view: `append`, `copy`, `delete`, `clear`, an index assignment, or a pointer method without `const` reports `correctness::const_view_mutation`; `logos/rt.Freeze` deep-copies into a view | current |
| a struct field default expected on `var x T` or `new(T)` | a field default has the form `F T = constExpr`; `var x T` and `new(T)` report `suspicious::unapplied_struct_default`; a Go struct literal gets zero values and no defaults | current |
| `T{A: 1, ..src()}` expecting a conflicting field to win | the spread copies same-named same-typed fields, and an explicit field wins | current |
| element-wise arithmetic on arrays of any shape | element-wise `+ - * / & \| ^`, `.sum()`, `.min()`, `.max()`, and `.dot()` need a power-of-two array of at most 64 bytes; other shapes report `correctness::simd_array_shape` or `correctness::simd_array_too_large` | current |
| `&expr` on a non-addressable value expecting one shared variable | each evaluation yields a fresh variable | current |
| `const if` expected to type-check the branch it does not select | the unselected branch is never type-checked | current |
| `const for _, f := range comptime.Fields[T]()` over a `reflect` walk | `const for` visits fields in declaration order, including unexported fields of a type in the same package; `val.[f]` reads or writes the field | M7 |
| `unsafe.Sizeof` for a layout constant | `comptime.SizeOf[T]()` | M7 |
| `const switch T` matched like a value switch | cases match an exact type, a `~` underlying type, or an interface method set; first match wins, and `default` matches every type at its position | current |
| a `comptime` dot import, or a run-time `comptime` call | `comptime::dot_import` and `comptime::runtime_use` deny both; import `comptime` by name | current |
| `comptime` vocabulary guessed from `reflect` | the whole vocabulary is `IsStruct`, `IsArray`, `IsInterface`, `Len`, `Elem`, `SizeOf`, `AlignOf`, `HasPointers`, `HasUnexported`, `TypeOf`, `Error`, `Fields`, and `ViewAs` | M7 |
| an unbounded compile-time run | `max_ctfe_steps` defaults to 100000; a constant above 1 MB fails; a comptime instance chain above 4096 nodes reports `comptime::node_limit` | M7 |
| `comptime.ViewAs[T](b)` on a non-POD struct or a short input | it needs a POD struct, panics with `logos: ViewAs: need <N> bytes, have <M>` on a short input, and reads multi-byte fields in host byte order | M7 |
| `go func() { ... }()` | `go group (ctx) { go { ... } }`; `go group (ctx, limit = 8)` caps parallelism; a child error or panic cancels siblings, and the block joins before it exits | M8 |
| `errgroup.Group` or `sync.WaitGroup` for fan-out | `go group` with `limit` | M8 |
| a bare `go f()` outside a group | `concurrency::unsupervised_goroutine`; give every goroutine a group | current |
| `return` inside a group child | `correctness::return_in_group_child`; a group in a function with no `error` result reports `correctness::group_needs_error_result` | current |
| a child panic expected to crash the process | it becomes `*logos/rt.PanicError` with the value and a stack; a child blocked in network I/O wakes within 100 ms with a timeout error in a `logos` build | current |
| a mutex held around a plain value | `logos/sync.Locked[T]` with `WithLock(func(*T))`; a relock inside the closure reports `concurrency::reentrant_withlock_deadlock`, and returning or storing the argument reports `correctness::withlock_leak` | M8 |
| an atomic pointer for a read-mostly value | `logos/sync.Hot[T]` with `Load`, `Store`, and a CAS `Update` | current |
| a send, receive, or range outside a `select` | `correctness::unbounded_channel_op` denies it unless a done, default, or timeout case is in the `select`; a bare `<-ctx.Done()` receive is exempt | current |
| a `reflect` or `unsafe` layout check | `//logos:sizeof T`, `//logos:offsetof T.f`, `//logos:alignof T`, and `//logos:zeroalloc` are checked by `logos build` and ignored by `go build` | current |
| a lock rule kept only in a comment | `//logos:guardedby <mu>`, `//logos:atomic`, `//logos:requires <p.mu>`, `//logos:acquires`, `//logos:releases`, `//logos:rodata` | current |
| a concurrency bug found only at run time | run `logos conc run` or `logos conc test`; they report lock-order inversions, stalled group children, goroutine leaks, long lock holds, and unbounded groups | current |
| `if err != nil` dropped silently, or `fmt.Errorf("%v", err)` | `slop::discarded_error` denies a dropped `error`; `slop::err_chain_reset` denies `%v` and a wrapped `err.Error()`; write `fmt.Errorf("open %s: %w", path, err)` | current |
| generated `.go` files inside a LoGOs package | `correctness::mixed_package` fails it, and a module holding both kinds fails with `correctness::mixed_module`; put generated Go in a package the LoGOs code imports | current |
| `logos fmt` or a formatter for `.lgo` | hand-format `.lgo`; `gofmt` covers the `.go` files | SPEC Sec 1.3 |
| `go build` or `go test` on a LoGOs module | `logos build` and `logos test` | M0 |
| a Go caller reading a LoGOs union, option, or property as plain Go | a Go importer sees a closed union as its methods-only interface, `*T?` as a bare pointer, a non-nil `*T` as `*T`, a property as its `Logos_GetF` and `Logos_SetF` accessors, and a const view as its plain type | current |
| a Go write through a const view, or a Go store of a non-member into a closed union, expected to be checked | neither is checked; the Go side has no nil check on a call through a function value, an interface, or a nil receiver | current |
| a union used both as a type constraint and as a value type | no Go form exists for this import | current |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the project's own targets when they exist. Otherwise run each under a timeout:

```sh
timeout 30 logos version
timeout 300 logos build ./...
timeout 300 logos lint ./...
timeout 120 logos vet ./...
timeout 600 logos test ./...
timeout 60 sh -c 'test -z "$(gofmt -l .)"'
d=$(mktemp -d) && timeout 600 logos eject -o "$d/out" && (cd "$d/out" && timeout 600 go build ./...)
```

`logos version` prints `logos version go1.27.5`. `logos lint` is the cheap gate before `logos build`. `logos eject -o DIR` needs a directory that does not exist or is empty; the ejected copy must build with upstream Go 1.27.2 or newer, not with the LoGOs binary. Go 1.27.2 is only the compatibility floor: build anything you ship with Go 1.27.5 or newer, which fixes high-severity denial-of-service holes in `net/http`, `mime/multipart`, and `encoding/json`. No command formats a `.lgo` file, so match the surrounding layout by hand. Run `timeout 600 logos test -race ./...` for data races. For code that uses `go group` or `Locked`, add `timeout 600 logos conc test ./...`.

Toolchain repository only, where `src/` holds the fork. Rebuild after every compiler, runtime, or `cmd/go` change, because tests use the installed binaries:

```sh
unset GOROOT GOTOOLCHAIN
upstream_go=$(command -v go)
bootstrap_root=$(env -u GOROOT GOTOOLCHAIN=local "$upstream_go" env GOROOT)
(cd src && timeout 3600 env GOROOT_BOOTSTRAP="$bootstrap_root" ./make.bash)
export GOROOT="$PWD" PATH="$PWD/bin:$PATH" GOTOOLCHAIN=local
logos version
timeout 3600 ./run.bash --no-rebuild
```

`./make.bash` installs `bin/go` and `bin/logos`. When `command -v go` finds a LoGOs build, set `upstream_go` to the path of an upstream Go binary instead, because the bootstrap line uses the GOROOT of whichever `go` it is given. A cached `go test` result is not evidence; run a single script test with `go test -count=1 cmd/go -run 'Script/^logos_<name>$'`, a compiler run with `go test -count=1 cmd/internal/testdir -run 'Test/logos/'`, and one package with `go test -count=1 -short <pkg>`.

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
| `references/versions-and-sources.md` | the task refreshes the skill's pins or checks where a fact came from |
