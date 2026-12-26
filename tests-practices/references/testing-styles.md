# Testing styles

A style is a way to turn one clause into a check. Pick the cheapest style whose oracle can catch the fault the clause names. When two styles can catch it, take the one that runs in the faster tier. One clause may need two styles; one fault never needs two tests.

The admission rules in `SKILL.md` bind every style: an independent oracle, one named fault, a negative control, and the public seam only.

## Styles that run in the inner loop

| Style | Fits a clause that | Oracle |
|---|---|---|
| Type-level check | The type system can enforce: an invalid state or call must not compile | The compiler rejects the invalid program, in a compile-fail test |
| Worked example | Names one boundary or one documented case | A literal worked out by hand from the requirement; kept only as a member of a stated property |
| Table-driven | States one behavior over many named inputs | One hand-derived expected value per named row |
| Property-based | Quantifies over inputs: for all valid inputs a relation holds | A postcondition, an invariant, a round trip, idempotence, or commutativity, checked on generated inputs that shrink on failure |
| Stateful model | Governs sequences of operations on state | A small reference model run beside the system on generated command sequences |
| Metamorphic | Has no expected value for a single input | A relation the requirement puts between the outputs of related inputs |
| Scenario | States a business rule in domain words | The outcome the requirement gives for a starting state and one action |
| Negative path | Promises a rejection or a recovery | The result the clause promises: the specific error class or the recovered value, and exactly the state change the contract allows (none for an atomic rejection), with entry into the guarded path witnessed |

## Styles that run in the slow tier

Mark these with the runner's slow tag. They run at the slice gate and in the full suite. Each slow test of the clause in hand also runs alone, by name, for its red run, its green run, and its mutation probe; routine reruns skip it.

| Style | Fits a clause that | Oracle |
|---|---|---|
| Integration with a real dependency | Depends on the real behavior of a database, queue, or filesystem | The state the requirement predicts, compared with what the public interface returns from the real engine in a local container |
| Schema conformance | Crosses a service boundary with a published interface | The published schema, checked against both the producer's output and the consumer's input |
| Differential | Has a second implementation of the same behavior | The reference implementation's output on the same input, after a written normalization |
| Concurrency stress | Must hold under interleaving | An invariant checked under the race detector over repeated runs, or under a deterministic scheduler |
| Fuzz | Parses or decodes untrusted bytes | No crash and no sanitizer report, plus a check from the format specification: a round trip, or agreement with an independent decoder |
| End-to-end journey | Promises a user outcome across the whole stack | The outcome the requirement predicts, compared with what a second interface of the running system shows |
| Cost bound | Limits latency, allocations, or size | A measured value against a stated threshold with a stated noise margin |

## Styles that prove the tests or the design

| Style | What it settles |
|---|---|
| Mutation probe | Whether the suite catches a planted fault; step 5 of the slice |
| Model check | Whether the stated properties hold for the checked model at its bounds, before the design is built |
| Deterministic simulation | Whether named invariants hold on the seeds and fault schedules that ran |
| Fault injection | Whether a running system keeps its steady state under a real fault |
| Exploratory session | What nobody predicted; it yields new clauses, never proof |
| Repeated-trial eval | Whether a nondeterministic model feature passes a graded task set |

## Styles that prove nothing

These are never admitted, whatever name they carry: a snapshot, golden file, or approval test whose expected value was recorded from the code; a characterization test that pins current behavior; a test that asserts what a mock was told to return; a test written to raise a coverage number; and a test whose only assertion is that nothing was thrown.

## Where a style has a deeper procedure

For one clause, choose a style here and write the test inside the slice. For a campaign, `tests-advanced` selects the procedure for output relations, reference comparisons, deterministic simulation, live faults, open-loop load, exploratory sessions, repeated model trials, quick journey checks, CLI reproduction, formal verification or TLA+ and Alloy models.

Use `proof-driven` for properties that must all be proven, `tests-adversarial` for hardening error paths, `fuzzing` for random parser inputs and `e2e` for full user journeys. Browser and Electron checks belong to `browser-testing`, native desktop checks to `gui-testing` and repeatable terminal checks to `tui-testing`. This reference only selects a style. It runs no campaign.
