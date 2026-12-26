# Lean practices

Grounded on 2026-12-12.

Load this file when reviewing existing code, designing a public API, or confirming a lemma name, a projection path, or a planned intermediate lemma. Everyday writing defaults stay in `SKILL.md`.

## Confirm before a proof relies on it

Checked on 2026-12-14. Run each applicable check on the pinned toolchain. None requires Mathlib.

- For a lemma name, run `#check <name>` and compare the printed type with the statement you need. If the name is unknown, try `exact?` or `apply?` on the exact goal, or search Loogle. Then `#check` the candidate locally.
- For a projection, use `have projected : <expected type> := h.<path>` inside the proof. Alternatively, run `#check h.<path>` where `h` is in scope and compare the printed type with the expected type.
- State the planned intermediate lemma as an `example` with every hypothesis. If Plausible is imported, you may use `plausible` to search for counterexamples. Revise the statement if you find one. Prove the full `example` before relying on the lemma. For a closed goal with a computable decision procedure, try `by decide`.

## Public API, modules, and type classes

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| Using `def` for a transparent type alias that should inherit type classes, or `abbrev` for a distinct domain wrapper | Use `abbrev` (reducible, body exposed by default in `module` files) for transparent aliases, and `def` (semireducible) for distinct types | Instance synthesis does not unfold `def`, while `abbrev` leaks the underlying type into type-class search and downstream interfaces <https://lean-lang.org/doc/reference/4.36.0/Definitions/Definitions/> <https://lean-lang.org/doc/reference/4.36.0/Type-Classes/Instance-Synthesis/> |
| Transporting a type class across a `def` alias with `(inferInstance : Class Underlying)` | Use `inferInstanceAs (Class Underlying)` when transporting instances to a new `def` | Plain `inferInstance` leaks the right-hand side type at lower transparency; `inferInstanceAs` wraps fields and reuses target sub-instances to avoid non-defeq diamonds <https://lean-lang.org/doc/reference/4.36.0/Type-Classes/Instance-Synthesis/> |
| Leaving determined class parameters (such as element types in a container class) as plain inputs | Wrap determined parameters in `outParam` (or `semiOutParam`) in the `class` declaration | Instance search refuses to start when an input parameter is an unsolved metavariable, failing with `typeclass instance problem is stuck` <https://lean-lang.org/doc/reference/4.36.0/Type-Classes/Instance-Synthesis/> |
| Defining overlapping global instances or unchecked local instances | Keep global instances canonical, scope optional ones with `scoped instance`, and check resolution order with `#synth` | At equal priority, later declarations win and any local `let` variable of class type overrides global instances <https://lean-lang.org/doc/reference/4.36.0/Type-Classes/Instance-Synthesis/> |
| Wrapping an entire `module` file in `@[expose] public section` | Mark only the public interface `public`, add `@[expose]` only where downstream callers must unfold a body, and place private-access lemmas in a separate module using `import all` | Exposing private bodies forces downstream modules to rebuild whenever internal implementations change <https://lean-lang.org/doc/reference/4.36.0/Source-Files-and-Modules/> |
| Writing a proof as a `def` instead of a `theorem` | Declare propositional statements with `theorem` | `def` is semireducible and elaborates header and body together, so body edits can pull in section variables and alter the signature; `theorem` elaborates its header first and is irreducible <https://lean-lang.org/doc/reference/4.36.0/Definitions/Definitions/> <https://lean-lang.org/doc/reference/4.36.0/Definitions/Theorems/> |

## Simplifier, recursion, and resources

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| Leaving non-terminal `simp` calls in committed proofs | Run `simp?` and commit the resulting `simp only [...]` call whenever `simp` does not close the goal | `simp` is not confluent, so new `@[simp]` lemmas upstream change intermediate goals and break downstream proof steps <https://lean-lang.org/doc/reference/4.36.0/The-Simplifier/Simp-Normal-Forms/> <https://lean-lang.org/doc/reference/4.36.0/The-Simplifier/Terminal-vs-Non-Terminal-Positions/> |
| Tagging `@[simp]` lemmas that mention no constant from your library, or whose RHS is not in simp normal form | Keep default `@[simp]` lemmas scoped to constants your library defines with one canonical normal form per concept; put foreign rules in a custom simp set | Importing your library silently alters `simp` behavior across unrelated code or creates non-terminating rewrite loops <https://lean-lang.org/doc/reference/4.36.0/The-Simplifier/Simp-Normal-Forms/> |
| Letting Lean silently fall back to well-founded recursion, or marking reasoned-about functions `partial` | Add `termination_by structural x` when structural recursion is intended, and use `partial_fixpoint` for monadic or tail-recursive functions that still need equational theorems | Unintended well-founded recursion slows elaboration and kernel reduction, while `partial` makes the function an opaque constant that proofs cannot unfold <https://lean-lang.org/doc/reference/4.36.0/Definitions/Recursive-Definitions/> |
| Waiting on `child.wait` while `IO.Process.Child` still owns a piped `stdin` | Extract `stdin` with `let (stdin, child) ← child.takeStdin`, write input, and let `stdin` go out of scope before calling `child.wait` | File handles close only when the last reference drops; keeping `stdin` inside `child` blocks EOF and hangs filters waiting on standard input <https://lean-lang.org/doc/reference/4.36.0/IO/Processes/> |
| Using `IO.Process.run` when nonzero exit codes are expected, or setting `SpawnArgs` stdio fields for `run` and `output` | Use `IO.Process.output` to inspect `exitCode`, `stdout`, and `stderr`, and `IO.Process.spawn` when streaming pipes are needed | `IO.Process.run` throws on any nonzero exit code, and both `run` and `output` ignore stdio handle settings in `SpawnArgs` <https://lean-lang.org/doc/reference/4.36.0/IO/Processes/> |

```lean
module

@[expose] public def UserId := Nat

public instance : BEq UserId := inferInstanceAs (BEq Nat)

public def half : Nat → Nat
  | 0 | 1 => 0
  | n + 2 => half n + 1
termination_by structural n => n
```

## Sources

- https://lean-lang.org/doc/reference/4.36.0/Definitions/Definitions/ (`def` semireducible, `abbrev` reducible and exposed in modules, header and body elaboration)
- https://lean-lang.org/doc/reference/4.36.0/Definitions/Theorems/ (`theorem` header-first elaboration, section variables, irreducibility)
- https://lean-lang.org/doc/reference/4.36.0/Type-Classes/Instance-Synthesis/ (`inferInstanceAs` vs `inferInstance`, `outParam`, `#synth`, priority and local instance precedence)
- https://lean-lang.org/doc/reference/4.36.0/Source-Files-and-Modules/ (`module`, `public`, `@[expose]`, `import all`, rebuild isolation)
- https://lean-lang.org/doc/reference/4.36.0/The-Simplifier/Simp-Normal-Forms/ (`simp` non-confluence, normal forms, library constant rule)
- https://lean-lang.org/doc/reference/4.36.0/The-Simplifier/Terminal-vs-Non-Terminal-Positions/ (non-terminal `simp`, `simp?`, `simp only`)
- https://lean-lang.org/doc/reference/4.36.0/Definitions/Recursive-Definitions/ (`termination_by structural`, well-founded fallback, `partial_fixpoint`, `partial` opacity)
- https://lean-lang.org/doc/reference/4.36.0/IO/Processes/ (`Child.takeStdin`, `IO.Process.run` vs `output` vs `spawn`, ignored stdio fields)
- https://lean-lang.org/doc/reference/latest/Interacting-with-Lean (`#check`, `#print`; opened 2026-12-14)
- https://lean-lang.org/doc/reference/latest/Definitions/Example-Declarations (`example`; opened 2026-12-14)
- https://lean-lang.org/doc/reference/latest/Tactic-Proofs/Tactic-Reference (`have`, `decide`; opened 2026-12-14)
- https://lean-lang.org/doc/api/Lean/Meta/Tactic/LibrarySearch.html (`exact?`, `apply?`; opened 2026-12-14)
- https://loogle.lean-lang.org/ (declaration search; opened 2026-12-14)
- https://github.com/leanprover-community/plausible/blob/main/README.md (`plausible` as a counterexample search; opened 2026-12-14)
