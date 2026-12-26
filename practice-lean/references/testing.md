# Lean testing

Grounded on 2026-12-12.

Load this file when writing or repairing tests.

## Tools and commands

- Lake test driver (`lakefile.toml` or `lakefile.lean`): set `testDriver = "<target>"` (or tag one target with `@[test_driver]` in `lakefile.lean`; setting both is an error; `<pkg>/<name>` points at a dependency target). Executable and script drivers receive `testDriverArgs` followed by arguments after `--`; library drivers accept no arguments and run by elaborating the library <https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/>.

```sh
lake test
lake test -- --filter Parser
lake check-test
```

- Diagnostic and panic guards (`Lean.Elab.GuardMsgs`): `#guard_msgs in <cmd>` compares emitted diagnostics against its preceding docstring (defaults: check all severities, `whitespace := normalized`, `ordering := exact`, `positions := false`, `substring := false`, and `guard_msgs.diff` defaults to `true`). Configure with `(whitespace := exact | normalized | lax)`, `(ordering := exact | sorted)`, `(positions := true)`, `(substring := true)`, or severity filters (`drop`, `check`, `pass`). Use `#guard_panic in <cmd>` to assert that `<cmd>` emits a `PANIC` message without pinning exact text <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Elab/GuardMsgs.lean>.
- Value and definitional-equality guards (`Init.Guard`): `#guard e` checks that a `Bool` (or `Decidable` `Prop`) evaluates to `true` via the untrusted evaluator (ignoring `variable` binders). `#guard_expr`, and tactic forms `guard_expr`, `guard_target`, and `guard_hyp`, test equality at explicit strictness: `=` reducible defeq, `=~` default defeq, `=ₛ` syntactic equality, `=ₐ` alpha-equivalence <https://github.com/leanprover/lean4/blob/v4.36.0/src/Init/Guard.lean>.
- Property-based testing (`Plausible`, `leanprover-community/plausible`): call the `plausible` tactic in a proof or `#eval Plausible.Testable.check <| ∀ ...` to generate and shrink counterexamples; custom types implement `Repr`, `Plausible.Shrinkable`, and `Plausible.SampleableExt` (or `deriving Arbitrary` / `deriving instance Arbitrary for T1, T2`) <https://github.com/leanprover-community/plausible/blob/main/README.md>.

## Lean test smells

| Smell | Why it breaks or hides bugs | Better form |
|---|---|---|
| Treating `#guard p` as a kernel proof | `#guard` runs the untrusted evaluator and can pass despite unsound `@[implemented_by]` overrides or axioms <https://github.com/leanprover/lean4/blob/v4.36.0/src/Init/Guard.lean> | Prove finite or computable theorems with `theorem ... := by decide` (or `bv_decide`) and reserve `#guard` for runtime smoke checks |
| Pinning exact line breaks, positions, or unordered diagnostic sequences in `#guard_msgs` | Pretty-printer wrapping changes, line edits, or parallel elaboration order break the test without a behavior change <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Elab/GuardMsgs.lean> | Keep `whitespace := normalized` (or `lax`) and `positions := false`, pass `ordering := sorted` for multi-message commands, and use `#guard_panic` for panic tests |
| Using `#guard_msgs (whitespace := exact)` with raw trailing spaces in the docstring | Editors strip trailing spaces on save, causing exact comparisons to fail <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Elab/GuardMsgs.lean> | Mark intentional trailing spaces with the `⏎` sentinel (which `#guard_msgs` strips before comparison) or use `whitespace := normalized` |
| Expecting `lake test` to run dependency tests, pass `--` args to a library driver, or relying on `lake check-test` to validate target existence | `lake test` runs only the root package's driver, errors if `testDriverArgs` or `--` args are given to a library driver, and `lake check-test` exits `0` without checking that the named target exists <https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/> | Run dependency suites from their own package (or `<pkg>/<name>`), and use an executable or script driver when CLI filters are needed |
| Using `guard_target =` when default unfolding is required, or `=ₛ` when binder names are irrelevant | `=` checks reducible defeq only (failing on semireducible `def`s), while `=ₛ` rejects alpha-equivalent binder renames <https://github.com/leanprover/lean4/blob/v4.36.0/src/Init/Guard.lean> | Pick the exact relation (`=` reducible, `=~` default, `=ₐ` alpha, `=ₛ` syntactic) that matches the tactic contract |

```lean
def clampPort (p : Nat) : Nat := min p 65535

/-- info: 65535 -/
#guard_msgs in
#eval clampPort 70000

#guard_expr clampPort 8080 =~ 8080

example (p : Nat) : clampPort p ≤ 65535 := by
  guard_target =ₛ clampPort p ≤ 65535
  unfold clampPort
  omega
```

## Sources

- https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/ (`testDriver`, `test_driver`, `testDriverArgs`, `<pkg>/<name>`, root-only `lake test`, library driver restrictions, `lake check-test`)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Elab/GuardMsgs.lean (`#guard_msgs` defaults, `whitespace`/`ordering`/`positions`/`substring`, `guard_msgs.diff`, `⏎` trailing-space sentinel, `#guard_panic`)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Init/Guard.lean (`#guard` untrusted evaluator, `#guard_expr`, `guard_expr`, `guard_target`, `guard_hyp` operators)
- https://github.com/leanprover-community/plausible/blob/main/README.md (`plausible` tactic, `Plausible.Testable.check`, `Shrinkable`, `SampleableExt`, `deriving Arbitrary`)
