---
name: "practice-haskell"
name_zh: "《Haskell》开发实践"
description: "Use when writing, reviewing, or refactoring Haskell code with GHC and Cabal, and when settling picks for formatting, linting, testing, errors, or libraries. Not for other languages, nor for toolchain installation scripts."
description_zh: "适用于使用 GHC 与 Cabal 编写、审查或重构 Haskell 代码，以及确定格式化、lint、测试、错误处理或库的选择。不适用于其他语言，也不适用于工具链安装脚本。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "haskell"
  - "development"
examples:
  - "Use practice haskell for this task"
  - "Help me apply practice haskell to my current project"
examples_zh:
  - "使用《Haskell》开发实践处理此任务"
  - "帮助我将《Haskell》开发实践应用到当前项目中"
---

# Haskell practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Write and review Haskell against GHC `9.14` and `cabal-install` `3.18` changes instead of GHC `9.4` to `9.8` habits.

## Before you write

Read the project's pins and config first: `<name>.cabal` (`cabal-version`, `build-depends`, `default-extensions`, `ghc-options`), `cabal.project`, `cabal.project.freeze`, `cabal.project.local`, `hie.yaml`, and `fourmolu.yaml` or `.ormolu`. The project's pinned GHC and package versions win; never raise a pin or migrate tools unless asked. Resolve every imported module against `build-depends`, and put extensions and `-Wall -Wcompat` in the `.cabal` file or module `LANGUAGE` pragmas rather than CLI flags only so Fourmolu and GHC agree. Commit `cabal.project.freeze` for executables, not for libraries.

Grounded on 2026-12-22 against GHC `9.14.2` (`base` `4.22.1.0`) and `cabal-install` `3.18.2.0`.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| `cabal-install` | `Stack` | first-party tool, and `-jsem` with GHC `9.14.2` or `9.12.5` requires `cabal-install` `3.18` or later |
| `Fourmolu` | `Ormolu` | added GHC `9.14.2` and `Cabal-syntax-3.18` support seven days after release, and HLS formats with it |
| `HLint` | GHC warnings alone | flags refactorings that the compiler does not report |
| `Hspec` | `Tasty` | runs QuickCheck properties, parallel tests, and test discovery in one package |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `data Vec :: Nat -> Type -> Type` without extension | add `{-# LANGUAGE DataKinds #-}` | GHC `9.14.1`, now an error |
| Type application in a pattern (`Foo @t`) under `ScopedTypeVariables` + `TypeApplications` | add `{-# LANGUAGE TypeAbstractions #-}` | GHC `9.14.1` |
| `setField :: r -> a -> r` under `OverloadedRecordUpdate` with `RebindableSyntax` | `setField :: forall fld a r. a -> r -> r` (value first) | GHC `9.14.1` |
| Partial record selector accepted silently under `-Wall` | `-Wincomplete-record-selectors` is in `-Wall`; fix the selector | GHC `9.14.1` |
| `{-# SPECIALISE g :: Int -> Int, Float -> Float #-}` | one type per `SPECIALISE` pragma | deprecated in GHC `9.14.1` (`-Wdeprecated-pragmas`), removal planned for `9.18` |
| `SPECIALISE` restricted to identifiers | `{-# SPECIALISE f @Int False :: Int -> Char #-}` on expressions | GHC `9.14.1` |
| Text blocks joined with `++` | `{-# LANGUAGE MultilineStrings #-}` and `"""` literals | GHC `9.12.1` |
| Unusable `UNPACK` pragma always warned | controlled by `-Wunusable-unpack-pragmas` | GHC `9.14.1` |
| `RULES` with equalities on the LHS silently ignored | reported by `-Wrule-lhs-equalities`, rule dropped | GHC `9.14.1` |
| Static form over a nested `let` variable accepted | deprecation warning, error planned for GHC `10.0` | GHC `9.14.2` |
| `pattern` in import and export lists | deprecated under `-Wpattern-namespace-specifier` | GHC `9.14.1` |
| Named dummy parameter in type declarations | wildcard binder `type Const a _ = a` | GHC `9.12.1` |
| `import GHC.Pack` | removed from `base` | GHC `9.12.1` |
| `import GHC.Desugar` | deprecated (still in `base` `4.22.1.0` with GHC `9.14.2`) | GHC `9.12.1` |
| `GHC.TypeNats.Internal`, `GHC.TypeLits.Internal`, `GHC.ExecutionStack.Internal` | removed from `base` `4.22.0.0` (deprecated in `9.12.1`) | GHC `9.14.1` |
| Heap representation details in `GHC.Exts` | removed | GHC `9.14.1` |
| Comparing `length xs` against a bound | `compareLength xs n` in `Data.List` (stops at the bound) | GHC `9.12.1` |
| Non-empty prefixes and suffixes only in `Data.List.NonEmpty` | `inits1`, `tails1` in `Data.List` | GHC `9.12.1` |
| Rethrowing inside a handler adding `WhileHandling` context | `rethrowIO`, `catchNoPropagate`, `tryWithContext` | GHC `9.12.1` |
| Unlawful `Ord` instances under `Data.List.sort` | `Data.List.sort` uses `>` so `Ord` must be lawful | GHC `9.12.1` |
| Manually rebuilding exception context across `SomeException` `toException`, `catchSTM`, `modifyIOError`, `mapException`, `Handle` ops | exception context now propagates automatically | GHC `9.14.2` |
| `Data.List.head` and `Data.List.tail` without warning | carry the `x-partial` warning; replace with total functions | GHC `9.8.1` (`base` `4.19.0.0`) |
| `cabal run -- myapp` | `cabal run myapp -- arg` (target before `--`) | `cabal-install` `3.18` |
| `cabal-install` older than `3.18` with GHC `9.14.2` or `9.12.5` `-jsem` | `cabal-install` `3.18` or later (`semaphore-compat` version `2`; older Cabal falls back to sequential builds) | GHC `9.14.2`, GHC `9.12.5`, and `cabal-install` `3.18` |

- Cabal project invocation: pass `all` or `all:tests` (`cabal build all`, `cabal test all:tests`). Bare `cabal test` fails with `Cabal-7134` at a project root that has no `.cabal` file (unconfirmed on 2026-12-12). `cabal test` runs from the package directory while `cabal run` runs from the current directory, so tests reading relative paths work under `cabal test` only.
- GHC `9.14.2` fixes miscompilations in CorePrep, demand analysis, the specialiser, and strict fields; when an older `9.14` patch gives a wrong result, reproduce it under `9.14.2` before debugging the code, and change the project's pin only when asked.
- Fourmolu outputs LF line endings, fails `--mode check` on CRLF input, and exits `100` on unformatted files; CPP support is experimental.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under `timeout` from the project root. Prefer the project's own script or `Makefile` target when one exists. Add `timeout 300 cabal check` when editing `.cabal` metadata.

```sh
timeout 300 fourmolu --mode check app src test
timeout 300 hlint app src test
timeout 600 cabal build all
timeout 600 cabal test all:tests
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
| `references/versions-and-sources.md` | the task needs release dates, version floors, boot library versions, or the source behind a pin |
