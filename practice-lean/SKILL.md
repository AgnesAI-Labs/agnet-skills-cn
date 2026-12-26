---
name: "practice-lean"
name_zh: "《Lean》开发实践"
description: "Use when writing, reviewing, or refactoring Lean 4 definitions, proofs, tactics, and Lake packages. Not for checking a TLA+ model with TLC or Apalache."
description_zh: "适用于编写、审查或重构 Lean 4 的定义、证明、策略与 Lake 包。不适用于用 TLC 或 Apalache 检查 TLA+ 模型。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "lean"
  - "development"
examples:
  - "Use practice lean for this task"
  - "Help me apply practice lean to my current project"
examples_zh:
  - "使用《Lean》开发实践处理此任务"
  - "帮助我将《Lean》开发实践应用到当前项目中"
---

# Lean practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill keeps Lean 4 code on the project's pinned toolchain, replaces deprecated `4.34.0` to `4.37.0` tactics and library forms, and gates completion on warning-free builds and kernel replay.

## Before you write

Grounded on 2026-12-22 against Lean `4.37.1`.

- Read `lean-toolchain`, `lakefile.toml` or `lakefile.lean`, `lake-manifest.json`, and the module header (`import` and `open` lines) before editing.
- Before a proof relies on a lemma name, a projection path, or a planned intermediate lemma, confirm it on the pinned toolchain with the corresponding check in `references/practices.md`.
- The project's pinned version and existing tools win; never raise a toolchain pin or migrate a project to a pick unless asked. Run `lake +<version> <command>` only when targeting an explicit toolchain.
- Keep proofs modular and split large developments across modules with explicit compute budgets (command timeouts and heartbeat limits) so proof elaboration stays bounded and fast.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter | `leanfmt` `v1.0.7` (`lake exe fmt --check -r <Pkg>`) | `lean-fmt`, hand formatting | parses with Lean's parser and checks token preservation; `lean-fmt` is pre-1.0 with changing output, and Lake `4.37.1` ships no formatter |
| Proof replay | `lake check --paranoid` | trusting `lake build` alone | replays the export through Lean's kernel and bundled external checkers (`lean4lean`, `nanoda`, `con-leche`, `con-ron`), rejecting non-standard axioms |
| Test driver | library test driver of `#guard_msgs`, run by `lake test` | executable printing test output | elaboration errors fail `lake test`, so changed messages cannot pass unnoticed |
| Finite and bit-vector claims | `decide`, and `bv_decide` for `BitVec` | `native_decide`, sampled property tests | kernel evaluation checks the full domain with standard axioms only; `native_decide` adds an axiom `lake check` rejects |
| Proof automation | `grind`, then `lia [facts]` | long `simp` chains and `omega`-era habits | `grind` ships in core and covers arithmetic, bit vectors, and `Fin` goals since `4.35.0` and `4.36.0` |
| Program verification | a `theorem` stating the postcondition of a `def` | `vcgen` (experimental), `mvcgen` (deprecated `4.35.0`) | `vcgen` needs `set_option experimental.vcgen true` and warns on each call; a plain `theorem` needs neither |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since | Why |
|---|---|---|---|
| `mvcgen`, `mvcgen?` | a `theorem` about the `def` | `4.35.0` | deprecated; warns on every call, failing `--wfail` |
| `mintro`, `mspec`, and other `Std.Do` proof mode tactics | a `theorem` about the `def` | `4.36.0` | deprecated; warns once per call |
| `requires`, `ensures`, `given`, `throws` contract clauses on `def` | a `theorem` with preconditions as hypotheses | `4.34.0` to `4.36.0` | experimental (`experimental.intrinsic`), warns on every use, and a contract without `throws` claims the `def` never throws (`4.36.0`) |
| `⦃ P ⦄ c ⦃ v, Q ⦄` | `⦃ P ⦄ c ⦃ fun v => Q ⦄` | `4.35.0` | old notation removed |
| `instance : Decidable p := isTrue h` (old inductive) | `decidable_of_bool` or `decidable_of_iff` | `4.35.0` | `Decidable p` is a structure over `Bool`; this form makes `decide` reduce by `rfl` |
| bare `constructor` on multi-constructor goals | `left`, `right`, `exact Or.inl _`, or `constructor!` | `4.35.0` | warns instead of silently picking the first constructor |
| `rwa [h] at h'` falling back on another assumption, or `rwa [h] at h₁ h₂` / `at *` | `rw [h] at h'; assumption`, or `rw [h] at h₁ h₂ <;> assumption` | `4.35.0` | `rwa [h] at h'` now closes the goal with `h'` only; multi-target `rwa` is deprecated |
| `have h := f_def x; lia` | `lia [f_def x]`, `grobner [f_def x]`, `grind [f_def x]` | `4.35.0` | `lia` and `grobner` accept inline facts like `grind` |
| `Lean.Grind.ToInt` instances for `Fin` or `UInt8` | `[grind hom]` and `[grind hom_pred]` theorems | `4.35.0` | `Lean.Grind.ToInt` hierarchy removed |
| `bv_decide` alone on a goal with an opaque function | `grind =>` then `bv_decide`, or `bv_decide +uf` | `4.34.0`, `+uf` in `4.36.0` | avoids spurious counterexamples from treating `f x` and `f y` as unrelated |
| `@[bv_normalize]` theorems in the old shape | theorems in the `Sym.simp` shape | `4.34.0` | old shape no longer fires |
| `if_pos`, `if_neg`, `dif_pos`, `dif_neg` | `ite_eq_left`, `ite_eq_right`, `dite_eq_left`, `dite_eq_right` | `4.34.0` | deprecated aliases |
| `Nat.div_eq`, `Nat.mod_eq` read as the old equations | `Nat.div_eq_ite`, `Nat.mod_eq_ite` | `4.34.0` | old names now hold different statements |
| `Bool.and'`, `Bool.or'`, `Bool.not'`, `eq_false_of_ne_true`, `letFun` | `Bool.and`, `Bool.or`, `Bool.not`, `Bool.eq_false_of_ne_true`, `have` | `4.34.0` | deprecated aliases or warnings |
| `Lean.reduceBool`, `Lean.reduceNat`, `Lean.ofReduceBool`, `Lean.trustCompiler` | `decide` or `bv_decide` for checked proofs; `native_decide` or `Lean.Meta.nativeEqTrue` in metaprograms | `4.35.0` | constants removed |
| `withPtrEq` in `unsafe` code on values holding types | `withPtrEqUnsafe` after checking values hold no types | `4.36.0` | compiler refuses `withPtrEq` unless it can verify no types are present |
| unfolding `String.toList` at reducible transparency | explicit rewrite through a `String.toList` lemma | `4.34.0` | avoids stuck definitional equality |
| unfolding `<` on `String` to character-list order | `String.toList_lt_toList_iff` | `4.36.0` | `<` on `String` is now UTF-8 byte order |
| `min` or `max` on `Float` expecting the non-`NaN` operand | `Float.minimumNumber` or `Float.maximumNumber` | `4.36.0` | `min` and `max` follow IEEE 754 and return `NaN` |
| `Lean.Json.parse` keeping the last duplicate key | input without duplicate keys | `4.36.0` | `parse` now rejects duplicate keys |
| `simp [← p]` where `p` is a simproc | `simp [p]` | `4.36.0` | `←` on a simproc is now an error instead of ignored |
| `leanArts` Lake facet | `elabArts` and `irArts` | `4.36.0` | `leanArts` is deprecated and now means `irArts` |
| manual termination proof for nested-inductive recursion through `List.map`, `List.any`, `List.all` | plain structural recursion | `4.36.0` | Lean proves termination automatically |
| `@[deprecated old]` without `since`, or pointing at a deprecated replacement | `@[deprecated new (since := "YYYY-MM-DD")]` | `4.31.0` (`since`), `4.35.0` (replacement), both unconfirmed on 2026-12-12 | triggers deprecation linter warnings |
| `recall` imported from Mathlib | built-in `recall` and `recall?` | `4.35.0` | available in core |
| computing `b ^ e % m` for large modular powers | `Nat.powMod b e m` | `4.35.0` | avoids computing `b ^ e` first |
| tab indentation in Verso docstrings | spaces only in Verso docstrings | `4.36.0` | tabs are rejected in Verso docstrings |
| `lake cache put-staged` without `--rev` | `lake cache put-staged --rev=<revision>` | `4.35.0` | `--rev` is required |
| `lake lint --code-quality` used as a failing gate | `lake lint --builtin-only` or `lake build --wfail` | `4.34.0` | `--code-quality` emits JSON metrics and exits `0` even on violations |
| environment linter missing a module | `lake shake --add-downstream <module>` | `4.36.0` | environment linters run only on modules that transitively import their defining module |
| `grind (splits := n)`, `grobner (splits := n)` | for `grind`, replace `splits := 0` with `branches := 0`; otherwise drop the option, or set `branches := m` when the default of 1024 total branches is too low; for `grobner`, set `branches := m` to turn case splitting on | `4.37.0` | `splits` is deprecated and every value except `0` is ignored; `branches` counts all case-split branches, not depth, so do not reuse the old `n` |
| checking for exit code `255` when `IO.Process.spawn` cannot start a command | catch the `IO` error | `4.37.0` | `spawn` now throws if the command cannot be run or the working directory does not exist |
| assigning an outer `mut` variable in a `finally` block | remove the assignment, or move it after the whole `try` block | `4.37.0` | such assignments were silently lost and are now an error |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under `timeout` from the package root, preferring the project's own `lakefile` targets and scripts. Report any failure with its first error, and a clean run with the command and exit code.

```sh
timeout 900 lake build --wfail
timeout 120 lake lint --builtin-only
timeout 600 lake test
timeout 600 lake check --paranoid
timeout 120 lake exe fmt --check -r MyPkg
timeout 300 lake shake
```

- Pass `--fail-fast` (`4.35.0+`) to `lake build --wfail` when stopping on the first failing module is needed.
- `lake check --paranoid` fails on any axiom outside `propext`, `Quot.sound`, and `Classical.choice`. A proof that uses `sorry` reports `sorryAx`, which is not a standard axiom and also fails. A `native_decide` proof reports an axiom with `_native` in its name; inspect one theorem with `#print axioms <name>`.
- Run `lake exe fmt --check -r <Pkg>` only when the project uses `leanfmt`; do not reformat a tree without a formatter unless asked. Run `lake shake` without `--fix` unless the task asks for import edits.
- Line coverage: Lean `4.37.1` and Lake ship no line-coverage command (verified on the `4.37.0` and `4.37.1` release notes and the Lake CLI reference on 2026-12-22). When running under `proof-driven`, do not invent a coverage percentage; unless the project defines its own coverage harness, report that no Lean line-coverage command exists so exit `14` has an explicit outcome.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code, designs a public API, or needs to confirm a lemma name, a projection path, or a planned intermediate lemma |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task needs a pinned version, a release date, or a support status |
