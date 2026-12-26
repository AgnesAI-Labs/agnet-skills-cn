---
name: "practice-ocaml"
name_zh: "《OCaml》开发实践"
description: "Use when writing, reviewing, or refactoring OCaml code, interfaces, tests, and build files. Not for Standard ML, Reason syntax, or JavaScript tooling."
description_zh: "适用于编写、审查或重构 OCaml 代码、接口、测试与构建文件。不适用于 Standard ML、Reason 语法或 JavaScript 工具。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "ocaml"
  - "development"
examples:
  - "Use practice ocaml for this task"
  - "Help me apply practice ocaml to my current project"
examples_zh:
  - "使用《OCaml》开发实践处理此任务"
  - "帮助我将《OCaml》开发实践应用到当前项目中"
---

# OCaml practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes how an agent writes OCaml against the 5.5 compiler and the current Jane Street, Eio, Cmdliner, Yojson, and QCheck APIs, and checks the result with dune.

## Before you write

Grounded on 2026-12-12 against OCaml 5.5.2 and dune 3.25.0.

Read `dune-project`, the generated `*.opam` files, `.ocamlformat`, the project `dune` files, and `dune-workspace` before changing versions or dependencies. The project compiler and library pins win over this skill. Do not raise a pin unless the task asks for the upgrade.

- `(lang dune X.Y)` must be at or below the installed dune. Formatting setup needs at least `(lang dune 2.0)`.
- `.ocamlformat` pins `version` (for example `version = 0.30.0`) and `profile`, so every contributor runs one formatter.
- Configure the `(lint ...)` field only with a real PPX linter; its default is `no_preprocessing`.
- Install dependencies with test extras: `opam install --deps-only --with-test .`.
- `dune fmt` is shorthand for `dune build @fmt --auto-promote`. `dune promote` accepts pending formatting.
- Eio 1.7 needs OCaml 5.4.0 or later.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter | `ocamlformat` `0.30.0` with `janestreet` profile | `default` profile | It fixes `margin` at `90` columns for Jane Street style code. |
| Linter | explicit `-w`, `-warn-error`, and `-alert` settings with `dune build @lint` where configured | style-only check after type checking | It rejects unsound constructs before formatting or tests run. |
| Type checker | `ocamlc` and `ocamlopt` through `dune build` | `utop` acceptance | It checks each `foo.ml` against `foo.mli` before code runs. |
| Build | `dune` `3.25.0` | handwritten `ocamlc` commands | It builds, tests, formats, and documents from one model. |
| Package manager | `opam` `2.6.1` with a project switch | untracked global installs | It isolates the compiler and dependency set for each project. |
| Unit tests | `alcotest` `1.10.2` with `dune runtest` | ad hoc test executables | It names cases, filters runs, and writes reports. |
| Property tests | `qcheck` `0.91` with the `QCheck_alcotest` runner | handwritten random loops | It shrinks failures and uses current generator names. |
| Portable library | `Base` `v0.17.3` | bare `Stdlib` plus helpers | It replaces polymorphic comparison with explicit `compare` functions. |
| System library | `Core` `v0.17.2`, plus `Core_unix` for Unix code | bare `Stdlib` plus `Unix` helpers | It keeps one maintained alternative across portable and Unix code. |
| Error handling | `result` with `Result.Syntax` and `Option.Syntax` | `Or_error` for expected failures | Closed error variants stay in the type and compose with `let*`. |
| Concurrency | `eio` `1.7` with explicit `env` | `lwt` and `async` for new code | Direct-style effects pass only the capabilities a function needs. |
| JSON | `Yojson.Safe` non-`std` functions, `3.0.0` | `std` variants and `Tuple` or `Variant` values | Version `3.0.0` removed nonstandard values and conforms float output. |
| CLI | `cmdliner` `2.1.2` with `Cmd.make`, `Cmd.info`, and `Cmd.eval'` | unambiguous prefix matching | Exact names replace prefixes removed in `2.0.0`. |
| Logging and printing | `logs` `0.10.0` with `Logs_fmt` and `Fmt` `0.11.0` | `print_endline` debugging and string-built messages | It separates log sources from reporters and formats values through `Fmt`. |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `Option.get` on a value that may be `None` | `Option.Syntax` with `let*`, or `Option.value ~default` | 5.5 |
| Hand loops for search and replace | `String.includes`, `String.replace_first`, `String.split_first` | 5.5 |
| `List.split (List.map f l)` | `List.split_map f l` | 5.5 |
| Shared `Array` values for fixed data | Store fixed data in an `'a iarray` after construction | 5.4 |
| `Stdlib.compare` on complex values in `Base` code | Explicit comparison functions, such as `List.compare String.compare x y` | Base `v0.17.3` |
| `Yojson` `Tuple` or `Variant` values, and `std` variants | `Yojson.Safe` non-`std` functions with standard objects, arrays, strings, and numbers | 3.0.0 |
| Abbreviated `Cmdliner` names, restored with `CMDLINER_LEGACY_PREFIXES` | Exact command and option names with `Cmd.make`, `Cmd.info`, and `Cmd.eval'` | 2.0.0 |
| `QCheck` names `pfloat`, `nfloat`, `pos_float`, `neg_float` | `float_pos`, `float_neg` | 0.90 |
| `QCheck.Gen.opt` and `QCheck2.Gen.opt` | `Gen.option` | 0.90 |
| New concurrent code on `Lwt` or `Async` | `Eio` with `Eio_main.run`, `Switch.run`, and explicit `Eio.Stdenv` capabilities | eio 1.7 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the project's `make`, `just`, or CI wrapper when one exists. Otherwise run these under `timeout`.

- `timeout 120s opam exec -- dune build`
- `timeout 120s opam exec -- dune build @fmt` (checks formatting; it does not rewrite)
- `timeout 120s opam exec -- dune build @check`
- `timeout 300s opam exec -- dune test --force`

Name the `dune` alias under test, such as `dune runtest test`, instead of running test binaries by hand. Keep one `Alcotest.run` case per behavior and one `QCheck` property per invariant.

## Diagnose a workspace failure

Start in the affected checkout and read `dune-project`, the workspace, relevant stanzas, hook commands and formatter pin, locating current declarations and registered case names rather than trusting old line numbers. Use `opam exec --switch="$sw" -- dune build --root . <target>` with the selected switch; for subprocesses and hooks that call bare tools or nested `opam exec`, apply `eval "$(opam env --switch="$sw" --set-switch)"` in their launching shell because `PATH` alone does not select the inner switch. Check `opam switch show`, `ocamlc -vnum`, `dune --version`, `ocamlformat --version` and the editor's `ocamllsp` origin; a `.cmi` version mismatch calls for matching the editor sandbox to the build compiler before rebuilding. Never change a pinned switch to fix discovery, and check native headers, pkg-config, link and runtime library paths separately. If the task requires the newest stable default compiler, verify `opam switch invariant`, installed `ocaml-base-compiler` and active `ocamlc` agree, excluding prereleases and disallowed variants.

Run one Dune operation per build directory. Wait for a live owner or use a private `--build-dir` consistently, including for generated files and tests; never remove a live lock. A cold build rebuilds dependencies but does not isolate the source from concurrent edits. For `ENOSPC`, check free blocks, inodes and quotas separately on the source, temporary and build volumes, and set a writable, adequately sized `TMPDIR` before invoking opam. For stale copied sources or restored interfaces, compare against a fresh build directory before attributing errors to source. Capture each command's complete output and own exit status before filtering, stop on a failed build rather than running an old binary, and during an incomplete migration target the module's `.cmi` and `.cmo` under the library's `.objs/byte` directory, deriving wrapped names from Dune's actual targets.

Use the pinned formatter and actual alias (`@fmt` or `@lint`). An ignored file with a syntax error did not pass; inspect proposed diffs before promoting only intended paths. Where `dune promote` rejects `--root`, use `dune build --root . --auto-promote @fmt` with the actual alias in a checkout containing only reviewed corrections. Promotion is an edit, not a successful check: it can print `Promoting` and exit `1`; if copying formatted files back, require unchanged original bytes first, then rerun without auto-promotion and require zero status and no pending corrections. Run the required build and test targets in the hook's profile and order; Dune can reuse completed tests after interruption, so force the relevant alias with `--force` or run the rebuilt test binary directly and match suite names and counts against this run's output. For Alcotest, include each case module, its required interface (`val cases : unit Alcotest.test_case list`) and runner registration together, do not invent exports for pure runners, and check expected against actual after each action. Create unique per-case directories beneath `Filename.get_temp_dir_name ()`, isolate HOME and XDG state, clean up with `Fun.protect`, and run the binary twice outside Dune's sandbox to expose working-directory leaks. Report the checkout, versions, commands, statuses, observed cases, changed products and any blocked checks; never count a missing prerequisite as a pass.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/testing.md` | the task writes or repairs tests |
