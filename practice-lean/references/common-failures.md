# Lean common failures

Grounded on 2026-12-12.

Load this file when a Lean build, test, or run fails and the cause is not yet known.

## Elaboration, type class, and tactic errors

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `(deterministic) timeout at \`<module>\`, maximum number of heartbeats (200000) has been reached` | Command exceeded `maxHeartbeats` (default `200000`, counted in thousands of small allocations) or type class search exceeded `synthInstance.maxHeartbeats` (default `20000`) <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/CoreM.lean> <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/SynthInstance.lean> | Inspect slow steps with `set_option diagnostics true` or `set_option trace.profiler true`, narrow `simp`/`grind` facts, and split large lemmas before raising `maxHeartbeats` | File builds cleanly without increasing the default heartbeat budget |
| `failed to synthesize` followed by the indented class type (error code `lean.synthInstanceFailed`) or `typeclass instance problem is stuck` | Wrong operator (`+` instead of `++` on `String`), missing `deriving` instance (`Repr`, `BEq`, `Inhabited`), or an unsolved metavariable in an input parameter (`synthInstance.maxSize` default is `128`) <https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--synthInstanceFailed/> <https://lean-lang.org/doc/reference/4.36.0/Type-Classes/Instance-Synthesis/> | Trace with `set_option trace.Meta.synthInstance true`, annotate ambiguous terms `(x : T)`, or add `deriving` / an explicit instance | `#synth <Class> <Args>` prints the expected instance |
| `failed to compile definition, consider marking it as 'noncomputable' because it depends on '<x>', which is 'noncomputable'` (`lean.dependsOnNoncomputable`) | Transitive use of an `axiom`, a `noncomputable` def, `Classical.choice`, or `open Classical`'s `propDecidable` instance <https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--dependsOnNoncomputable/> | Mark the definition `noncomputable`, or replace `Nonempty`/`Classical` dependencies with computable `Inhabited`/`Decidable` instances | `lake build` compiles the module without `dependsOnNoncomputable` |
| `recursor \`X.casesOn\` can only eliminate into \`Prop\`` (`lean.propRecLargeElim`) or `Invalid projection: Cannot project a value of non-propositional type` (`lean.projNonPropFromProp`) | Eliminating or projecting data (`.1`) out of a `Prop` such as `Exists` or `Nonempty` into a `Type` term, including inside a `let` inside a proof <https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--propRecLargeElim/> <https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--projNonPropFromProp/> | Move `match` or `let ⟨w, hw⟩ := h` / `cases h` outward so the motive is `Prop`, or change the data-carrying input from `∃` (`Prop`) to `PSigma` (`Type`) | Definition or theorem elaborates cleanly |
| `fail to show termination for <fn>` | Recursive call uses subtraction or `==` instead of structural pattern matching, or the default `decreasing_tactic` cannot discharge the measure goal <https://lean-lang.org/doc/reference/4.36.0/Definitions/Recursive-Definitions/> | Pattern-match on constructors (such as `n' + 1`), provide an explicit `termination_by` and `decreasing_by`, or inspect inference with `termination_by?` and `set_option trace.Elab.definition.wf true` | Function elaborates without `partial` |
| `motive is not type correct` or `Motive is dependent` on `rw` | `rw` abstracts all occurrences of the LHS into a motive `fun _a => ...`, breaking a dependent type or proof term in the target <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/Tactic/Rewrite.lean> | Limit occurrences with `rw (occs := ...)`, use `simp` or `conv =>`, or `revert`/`generalize` the dependent hypothesis first | Tactic step closes or advances the goal without a motive error |
| `Invalid simp theorem \`<name>\`: Expected a definition with an exposed body` or `Unknown identifier` in a `module` file | In a `module` file, `def` bodies are private by default and private declarations are invisible to importers; compile-time `#eval` or metaprograms also require `meta import` (or `public meta import`) <https://lean-lang.org/doc/reference/4.36.0/Source-Files-and-Modules/> | Add `public` / `@[expose]` to the exported definition, use `import all` in a dedicated lemma module, or add `public meta import` for compile-time helpers | `lake build` succeeds in batch mode (not only in the language server) |

## Evaluation, build, and sandbox failures

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `#eval` refuses to evaluate an expression referencing `sorry` (even indirectly) | `#eval` rejects terms depending on `sorry` to prevent runtime crashes <https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Reference-Counting/> | Discharge or remove the `sorry`; use `#eval!` only for temporary local inspection | `#eval` runs without `!` |
| `#eval` fails on an `@[extern]` declaration defined in the same file or without a loaded dynlib | The interpreter needs a compiled shared library emitted for the module containing `@[extern]` and cannot interpret an `@[extern]` declaration in the same file <https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Foreign-Function-Interface/> | Move the `@[extern]` declaration to an imported module and set `precompileModules = true` in Lake (or pass `lean --load-dynlib=...`) | `#eval` succeeds in the importing module |
| Stale `.olean` or cross-package build artifacts fail after switching branches or renaming modules | Cached build outputs remain under `.lake/build` <https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/> | Run `lake clean <pkg>` (or `lake clean` for every workspace package) and rebuild | `lake build --wfail` passes cleanly from scratch |
| `lake check` or `lake comparator` exits with code `2` | Exit code 2 means the check could not run at all; the sandbox model is in `references/security.md` <https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/> | Run on Linux with `bubblewrap` available, or pass a prebuilt `leanexport` file via `--from-export=FILE` / `--solution-from-export=FILE` (never use `--inadvisably-no-sandbox` for untrusted code) | Command returns exit code `0` (or `1` on a genuine proof rejection) |

```lean
def clampPort (p : Nat) : Nat := min p 65535

set_option trace.Meta.synthInstance true in
#synth Nonempty (Nat ⊕ Empty)

set_option diagnostics true in
example (p : Nat) : clampPort p ≤ 65535 := by
  unfold clampPort; omega
```

## Sources

- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/CoreM.lean (`maxHeartbeats` default `200000`, `(deterministic) timeout`, `diagnostics` and `diagnostics.threshold` default `20`)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/SynthInstance.lean (`synthInstance.maxHeartbeats` default `20000`, `synthInstance.maxSize` default `128`, `trace.Meta.synthInstance`)
- https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--synthInstanceFailed/ (error code and title)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/SynthInstance.lean (`failed to synthesize` message text)
- https://lean-lang.org/doc/reference/4.36.0/Type-Classes/Instance-Synthesis/ (`typeclass instance problem is stuck`, `#synth`)
- https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--dependsOnNoncomputable/ (`dependsOnNoncomputable` error texts, `Classical.propDecidable`)
- https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--propRecLargeElim/ (`propRecLargeElim`, `PSigma` alternative)
- https://lean-lang.org/doc/reference/4.36.0/Error-Explanations/About___--projNonPropFromProp/ (`projNonPropFromProp`)
- https://lean-lang.org/doc/reference/4.36.0/Definitions/Recursive-Definitions/ (`fail to show termination for`, `termination_by?`, `trace.Elab.definition.wf`)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/Tactic/Rewrite.lean (`motive is not type correct`, `Motive is dependent`, `occs`)
- https://lean-lang.org/doc/reference/4.36.0/Source-Files-and-Modules/ (`Invalid simp theorem`, `Unknown identifier`, `public`, `@[expose]`, `import all`, `public meta import`)
- https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Reference-Counting/ (`#eval` refusing `sorry` unless `#eval!`)
- https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Foreign-Function-Interface/ (`@[extern]` in interpreter, `precompileModules`, `--load-dynlib`)
- https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/ (`lake clean`, `lake check`, `lake comparator` exit code `2` and Linux `bubblewrap` requirement)
