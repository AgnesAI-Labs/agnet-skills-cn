---
name: "practice-nim"
name_zh: "《Nim》开发实践"
description: "Use when writing, reviewing, or refactoring Nim code and toolchain setup. Not for edits to compiler internals."
description_zh: "适用于编写、审查或重构 Nim 代码及配置工具链。不适用于修改编译器内部实现。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "nim"
  - "development"
examples:
  - "Use practice nim for this task"
  - "Help me apply practice nim to my current project"
examples_zh:
  - "使用《Nim》开发实践处理此任务"
  - "帮助我将《Nim》开发实践应用到当前项目中"
---

# Nim practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes how an agent writes Nim for the 2.4 compiler: the 2.4 string and thread APIs, explicit import cycles, and the compiler gates that prove the result.

## Before you write

Grounded on 2026-12-12 against Nim 2.4.2.

Read `.nimble`, `nim.cfg`, `config.nims`, the lock file, and `tests/` before changing flags or dependencies. The project pin wins over this skill.

- Refresh pins with `nimble lock --refresh`. `nimble upgrade` is a deprecated alias of it. Synchronize development checkouts with `nimble sync`.
- Install with `choosenim update self`, then `choosenim update stable`. Check `nim --version` before trusting a gate.
- Enable SSL socket support with `-d:ssl` only when the deployment needs it.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter | `nimpretty` | `nph` | It ships with the compiler, so CI needs no extra formatter. It has no check mode, so the gate diffs its output. |
| Linter | `nim check --styleCheck:error` | `nimalyzer` | `nimalyzer` documents itself as beta. |
| Package manager | `nimble` with `nimble lock` | `atlas` | `nimble lock` records resolved dependencies for reproducible installs. |
| Expected errors | `Result[T, E]` from `results` | exceptions alone | The signature carries the failure; exceptions leave `Defect` untracked. |
| CLI parsing | `cligen` `dispatch` | `std/parseopt` | Typed proc parameters generate parsing and help at compile time. |
| Property testing | seeded `std/random` loops in `std/unittest` | `npbt`, `proptest` | No new dependency; `npbt` is work in progress and `proptest` has little adoption. |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `case shape.kind of ...` with a separate kind enum | `case shape of Circle(r)` on branch constructors; classic case objects still work and are not deprecated | 2.4 |
| `addr s[i]` to read a string byte | `readRawData(s, i)` | 2.4 |
| `addr s[0]` cached across mutation | `readRawDataStable` when a pointer must survive a move | 2.4 |
| `setLen` plus `addr s[oldLen]` for bulk output | `copyMem(beginStore(s, newLen, start), buf, buflen)`, then `endStore(s)` | 2.4 |
| `prepareMutation` before indexed assignment | Direct `s[i] = c`, lowered with copy-on-write handling | 2.4 |
| Assume `refc` is the default memory manager | `--mm:orc` is the default | 2.4.2 docs |
| Share cyclic graphs across threads under `ORC` | `--mm:yrc`; the release notes measure about twice the time and memory of `ORC` | 2.4 |
| Silent mutual imports | `import b {.cyclic.}` on both sides of an intentional cycle; compile with `--warning:ImplicitCyclicImport:on` to find the rest | 2.4 |
| Unannotated `proc` that mutates through `ref` | `func` plus `{.experimental: "strictFuncs".}` in new pure modules, which rejects heap stores through `ref` and `ptr` | experimental since 1.4 |
| Shared mutable `ref` graph across threads | Send `Isolated[T]` through `Channel[T]`; mark a container `.sendable` only when it encapsulates its references | 2.4 |
| Catch `Exception` broadly | Catch `CatchableError` and let `Defect` fail fast | 2.4.2 docs |
| `std/random` for secrets | `std/sysrand` with `urandom`, mindful of its unaudited-code warning | 2.4.2 docs |
| Follow cross-origin redirects with credentials | Use `2.2.14` or later, which drops `Authorization`, `Cookie`, and `Host` on an origin change | 2.2.14 |
| Accept any CA-valid certificate for an IP host | Use `2.2.14` or later for `asyncnet` hostname verification | 2.2.14 |
| Parse untrusted XML without depth limits | Respect `xmlMaxDepth` and `htmlMaxDepth` | 2.2.14 |

`Defect` stays outside `{.raises.}` tracking, so `{.raises: [].}` does not stop a `Defect`. `unsafeIsolate` performs no checks; treat it like a cast.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the project's scripts first when they exist. Otherwise run these under `timeout`.

- `timeout 60 nimpretty --out:/tmp/practice-nim-fmt.nim src/main.nim && diff -u src/main.nim /tmp/practice-nim-fmt.nim`
- `timeout 120 nim check --styleCheck:error src/main.nim`
- `timeout 300 nim c --styleCheck:error --warningAsError:Deprecated:on src/main.nim`
- `timeout 300 nim c -r tests/tmain.nim`

Never use `-d:danger` in a gate: it disables every runtime check. After changing the requirements in `.nimble`, run `timeout 120 nimble lock`. To move existing pins to newer releases, run `timeout 120 nimble lock --refresh`. Update dependencies in no other way, and review the lock file after either command.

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
