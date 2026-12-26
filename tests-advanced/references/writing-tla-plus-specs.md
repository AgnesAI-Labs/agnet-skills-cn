# Writing TLA+ specs

Some designs can only be trusted after a model checker has tried to break them. This skill builds that check for a distributed protocol, concurrent algorithm, or system design, then reads whatever counterexample comes back. Each named invariant and temporal property ends the run either passing under a recorded bound and configuration, or mapped through its trace to a named design defect.

Writes stay local and reversible: `.tla`, `.cfg`, `.qnt`, and `.als` files plus the tool output directories they produce (TLC's `states`, Apalache's `_apalache-out`). Rollback deletes those files. No remote system is touched.

What you need before modeling: a description of the system, its state variables, the actions that change them, and the properties that must hold. The grounded tool set is `tla2tools.jar` v1.8.0 (stable; needs Java 11 or later; the old TLA+ Toolbox GUI is unmaintained, so work through the `tlaplus.vscode-ide` extension or the command line), Apalache v0.63.0 (fetch `apalache.zip` or `apalache.tgz` from GitHub Releases), Alloy v6.2.0 (standalone `.jar` from alloytools.org), and Quint 0.35.0 (install per https://quint-lang.org/docs/getting-started). TLC, Apalache, and Alloy all need a JVM; complete Alloy temporal checking optionally uses external NuSMV 2.7.1 or nuXmv 2.2.0 on `PATH`. Optional extras are a state-space bound, a `ConstInit` operator bounding constants for Apalache, and a Quint spec for authors who prefer its surface syntax.

## Pick the engine

TLC fits a small finite instance whose properties include liveness. Apalache fits unbounded constants or a state space too large for explicit enumeration, with safety invariants or bounded temporal checks. Alloy fits questions about data or relational structure rather than protocol steps; Alloy 6 adds `always`, `eventually`, `after`, `before`, `until`, and `releases` for temporal checks. Bounded checks (default 10 steps or `for M .. N steps`) run entirely within Alloy 6's embedded backend (SAT/SMT via Pardinus). External solvers on `PATH` are needed only for complete or unbounded model checking (`for 1.. steps`) or when chosen in Options: use either NuSMV 2.7.1 (release date unpublished; never use archive Last-Modified as release date) or nuXmv 2.2.0 (June 4, 2026). Preserve operator license and installation authority: never perform automatic downloads, as each external engine carries separate non-commercial or LGPL terms. Quint serves only as an alternate front end: it keeps TLA semantics and hands checking to Apalache, TLC or, since 0.35.0, Veil through `quint verify`. The Veil backend downloads and builds Veil on first use, so get installation authority before you select it. Name one engine with the reason.

## Design the check in modules, inside a budget

This step is mandatory. Plan the module split, the abstract forms, the checks, and the budget before any spec text; run the checks and the growth steps below once the skeleton, the properties, and the configuration exist. State counts multiply with every variable, so a spec that grows as one module soon outgrows any checker. The module split and the budget are design inputs, never repairs.

Split first. Give each protocol component or concern its own module, with its own variables, actions, invariants, and configuration file. Write an abstract form of each module: its interface behavior with the internals left out. Check each detailed module alone. Then check that it implements its abstract form: instantiate the abstract module with a substitution for each abstract variable, such as `Abs == INSTANCE AbstractQueue WITH count <- Len(queue)`, and list `Abs!Spec` as a property. Then check the composition of the abstract forms, never of the full detail. `INSTANCE` only imports definitions, so write the composed `Next` yourself: say which actions happen together, which variables each action leaves unchanged, and which fairness each component keeps. Check liveness on the smallest instance and safety on the larger ones, because liveness costs far more.

A budget the user states replaces the matching default. Write the budget down before the first run, and never raise a line yourself.

| Line | Default | What it bounds |
|---|---|---|
| State variables | 6 per module | Complexity: a module over the line is split or abstracted before it is checked |
| Actions | 8 per module | Complexity, the same way |
| Scaling constants | 3 per module | The constants that grow the instance: processes, values, queue length |
| State estimate | 1,000,000 | The product of the variable domain sizes at the chosen constants, computed before the first exhaustive run of each module; later runs answer to the lines below |
| Distinct states | 10,000,000 per run | The count TLC reports; stop the run when it passes the line |
| Wall time | 5 minutes per run | Enforced by a timeout on the checker command |
| Step length | 10 | The `--length` of an Apalache run and the step bound of an Alloy check |
| Memory | 4 GB | The JVM heap, set with `-Xmx` and recorded |
| Checker runs | 20 per module | Every checker invocation, reruns after a split or a shrink included |

Estimate before you run. Compute the product of the domain sizes with a calculator, never in your head, and write it beside the configuration. When it exceeds the state estimate line, cut before running. Smaller constants and a coarser data domain shrink the product itself. Model values under a `SYMMETRY` set (for safety only; symmetry can hide a liveness violation) and a `VIEW` reduce the states TLC stores without changing the product; use a `VIEW` only when the states it merges agree on every checked predicate and lead to matching successors; when you cannot show that, keep the full state. A `CONSTRAINT` bounds counters and queue lengths, and a run under one proves the property for the constrained model only, so record it beside the result.

Grow in steps. Take the random simulation pass, then check the smallest instance exhaustively, then raise one constant at a time. Record the states and the wall time of each step. When the next step, projected from the growth so far, would leave the budget, stop growing and record the bound reached.

The state estimate and the distinct-state line apply to TLC. For Apalache, bound every constant with `--cinit` and the steps with `--length`, and budget by wall time. For Alloy, split with `module` and `open`, bound each signature's scope and the steps, and budget by wall time. Record only the measurements the engine reports.

A run that hits a line is stopped and recorded as incomplete, with the states reached; it is not a verdict. Answer it by splitting the module, abstracting it, or shrinking the instance. Never weaken a property to fit the budget. When the checker runs of a module are spent, stop and report the last bound that completed and the properties still open. The planning is done when every module is inside its complexity lines and has its bounds written down: the domain product for TLC, the constant and step bounds for Apalache, or the signature scopes and step bound for Alloy. A Quint spec takes the bounds of the engine that checks it.

## Write the skeleton

A TLA+ spec declares `CONSTANTS` and `VARIABLES`, defines `Init`, one operator per action, `Next` as their disjunction, `Spec == Init /\ [][Next]_vars`, and a `TypeOK` invariant naming every variable's domain. Keep each action a conjunction of a guard with primed assignments. For Apalache, annotate declarations (`\* @type: T;` between `VARIABLE` or `CONSTANT` and the name, using `Bool`, `Int`, `Str`, `Set(T)`, `Seq(T)`, `<<T1, T2>>`, `T1 -> T2`, `{ f: T }`), not expressions, and annotate operators only where Snowcat asks; annotate PlusCal variables in a wrapper module that `INSTANCE`s the generated module, because `pcal.trans` erases comments and overwrites hand edits, then run `apalache-mc typecheck Spec.tla` until it prints `Type checker [OK]`. An Alloy spec declares `sig` and `fact` blocks, one `pred` per operation, and `run p for N` or `check a for N` commands, where `for` bounds each signature. The skeleton is ready when it parses and `TypeOK` holds in the initial state.

- Write `x' := e` for assignment in `Init` and in actions with `EXTENDS Apalache` (its body erases to `=` for TLC). Plain `=` is equality, so `x' = x + 1 => x' = 3` also admits every value except `x + 1`.
- Branch actions with `\/` joined by `/\` (`(c /\ a) \/ (~c /\ b)`), not `IF`; `IF` inside an action nests the transition relation and hides which action was enabled.
- Bound every quantifier (`\A i \in S: P(i)`). Apalache rejects unbounded `\A i: P(i)` and every `CHOOSE` form, and prefers `\E v \in S: x' := v` over `x' \in S` when the choice is the point.
- Do not use `Guess` in a module that TLC also checks: Apalache makes it nondeterministic, while its erasing body is `CHOOSE`, so TLC explores only one value.
- Express recursion with `ApaFoldSet` and `ApaFoldSeqLeft`, and give integer ranges constant bounds (`{x \in Nmin..Nmax: a <= x /\ x <= b}`). Recursive operators left the Apalache fragment in `0.23.1`, and `a..b` with a non-constant bound fails in every Apalache version.
- Never write `Any`, `\cdot`, or a parameterized instantiation. `Any` can make TLC verify a false module, and TLC implements neither `\cdot` nor parameterized `INSTANCE`; write `f[x \in Dom]`, the composed action, and `IM == INSTANCE M WITH x <- xbar`.

## State the properties

Put safety in invariants, one operator per claim, named for the claim (`NoDoubleSpend`, not `Inv1`). Put liveness in temporal formulas under a fairness assumption (`WF_vars(Action)` or `SF_vars(Action)`) in `Spec`; without fairness every liveness property fails on a stuttering behavior. Every property from the design brief needs its operator, and every liveness formula needs its fairness.

## Run TLC and read the trace

Write `Spec.cfg` with `SPECIFICATION Spec`, `CONSTANTS Name = Value` for each constant at a small instance (two or three processes first), `INVARIANTS TypeOK NoDoubleSpend`, and `PROPERTIES Liveness`. Run it under the wall-time and memory lines: `timeout -k 10 300 java -Xmx4g -jar tla2tools.jar -config Spec.cfg -workers auto Spec.tla`. Pass `-deadlock` only for a terminating system where deadlock is not a defect; otherwise TLC treats a successor-free state as an error. Take a quick random pass with `-simulate num=1000` before the exhaustive run, and use `-dfid N` for depth-first search of a deep space. TLC exits 0 with a recorded state count on success, or 11 (deadlock), 12 (invariant violation), or 13 (temporal property violation) with a trace.

Read that trace from the end. It opens with `Error: Invariant X is violated`, then `State 1:` through `State n:`, each listing every variable and the producing action. The violated invariant in the last state names the variable that went wrong; walking backward finds the first action whose guard was too weak. Use `-difftrace` to print only changed variables and `-dumpTrace json trace.json` to save the trace for diffing against the next run. Classify the cause as a spec bug (the action mis-models the system), a property bug (the invariant promises more than the design does), or a design defect. Only the third goes to the design owner as a finding.

## Scale with Apalache, or drive Quint

When TLC cannot finish, run `apalache-mc check --inv=NoDoubleSpend --length=10 Spec.tla`; `--length` bounds the step count and defaults to 10. Bound constants with `--cinit=ConstInit` where `ConstInit == N \in 2..5`. Prove an inductive invariant with two runs: `--init=IndInv --inv=IndInv --length=0` for the initial state, then `--init=IndInv --next=Next --inv=IndInv --length=1` for preservation across every step. Counterexamples land in `_apalache-out/` (overridable with `--out-dir`) as `counterexample1.tla`; `--max-error=N` collects up to N of them. Switch the backend with `--smt-solver=cvc5` when Z3 stalls. Apalache ignores `PROPERTY`, `SYMMETRY`, `VIEW`, and `CONSTRAINT` in a TLC `.cfg` file, so pass `--temporal` on the command line for temporal properties. The property holds at the recorded bound, or its counterexample gets the same classification as a TLC trace.

For a Quint spec, run `quint typecheck spec.qnt`, then `quint run spec.qnt --invariant=NoDoubleSpend --max-steps=20 --max-samples=10000` for random simulation, then `quint verify` with the engine you picked. For the bounded Apalache check, which is the default, run `quint verify spec.qnt --invariant=NoDoubleSpend --max-steps=10`. To check every reachable state instead, run `quint verify spec.qnt --invariant=NoDoubleSpend --backend=tlc`. On a supported platform, run `quint verify spec.qnt --invariant=NoDoubleSpend --backend=veil` once you have the authority to install Veil. On Windows, use TLC or run Quint in WSL for Veil. `quint run` prints `[violation]` with the trace on failure; `--out-itf` writes it as an ITF file. Record the same property classification.

Beside every property, record tool, version, configuration, bound, state count or step length, and wall time. A property checked at three processes and depth 10 is proven at that instance and nothing more, so write the bound next to the claim.

## When the check fails or stalls

TLC exits 150 for a spec parse error and 151 for a config error: fix the reported line and rerun. On state-space explosion (exit 152, or a run that hits a budget line), split or abstract the module, shrink the constants, add a `VIEW` operator abstracting state, or move to Apalache; never lower the property to make the run pass. On an Apalache `Type checker [FAILED]` line, fix the `@type` annotation at the reported file and line; an untyped operator is a spec defect, not a tool limit. On a liveness violation whose trace ends in a stuttering loop, add the missing fairness condition and rerun; a design with no fair action that makes progress is itself the finding. On an Alloy `check` counterexample, read the instance in the visualizer and shrink scope to the smallest failing instance. TLAPS (`tlapm`) is a proof checker, not a path this skill drives: last stable is 1.5.0 (2022-10-04) with 1.6.0-pre marked pre-release, so a required proof means saying so and handing off. When no useful bound can be checked, report the bound reached with the reason and leave the property at full strength.

## What you hand back
Spec files (`.tla` with `.cfg`, `.qnt`, or `.als`) on disk; the module split with each module's abstract form; the budget, with the state estimate, the states reached, and the wall time of every run; one result line per property naming engine, version, bound, and outcome; for each violation, the saved trace, its classification (spec bug, property bug, or design defect), and the fix applied or the defect handed to the design owner.
