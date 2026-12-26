---
name: "tests-practices"
name_zh: "测试实践"
description: "Use when developing a fix or feature test-first, plan a TDD build, work red-to-green in slices, or choose a testing style for a clause. Every test is invariant-based or offensive: it states a quantified property or an attack with an independent oracle, detects a named realistic fault, and survives behavior-preserving refactors. Not for hardening: use tests-adversarial. Not for deleting weak tests: use tests-purge-unneeded."
description_zh: "适用于测试先行地开发修复或功能、规划 TDD 构建、按切片从红到绿推进，或为某条款选择测试风格。每个测试都应基于不变量或对抗式：陈述量化属性或带独立 oracle 的攻击、检测已命名的真实故障，并能经受保持行为的重构。不适用于加固（用 tests-adversarial）或删除弱测试（用 tests-purge-unneeded）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "tests"
  - "practices"
  - "development"
examples:
  - "Use tests practices for this task"
  - "Help me apply tests practices to my current project"
examples_zh:
  - "使用测试实践处理此任务"
  - "帮助我将测试实践应用到当前项目中"
---

# Offensive-first test practices

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Agent TDD fails in a known way: the red test is written as a loose description, the implementation drifts, and the agent, without noticing the drift, changes fixtures, weakens assertions, and patches contracts until green appears. The work is done twice and the suite proves nothing. This skill takes the opposite stance. Red is an attack, not a description: before any implementation, write the tests that try to break the contract, through boundary values, invariant violations, error-path probes, and adversarial orderings. Green means the attacks failed to break the code, never that a saved output was matched.

This job is reversible and local. You write only named test and source files, and rollback is VCS revert of the implementation commit. There is no remote mutation.

## What you need before starting

| Input | Requirement |
|---|---|
| Target and requirement | The observable behavior or invariant to build or fix, and the confirmed public seam where it is observed. The seam is confirmed with the user before any test exists at it. When the existing specification, types, or requirements are already adequate, state the invariant directly; no separate contract file or detached workflow is required. Required. |
| Contract source | The spec, caller evidence, worked literal, interface definition, or stated invariant the attacks derive from. Never the implementation's own logic. Required. |
| Test framework | The project runner. If it is absent and not discoverable, stop and report. Never install one unasked. Optional when discoverable. |

## Which tests are admitted

Every test in the suite is admitted only when it states all five of the following, in the test name or its leading lines:

- Property under attack: the quantified invariant, semantic pre- or postcondition, or behavioral clause being broken, not a scenario label.
- Scope and seam: the confirmed public seam under test. No test exists at an unconfirmed seam.
- Independent oracle: the source of the expected value, derived by hand from the requirement, without running the implementation and without reading a saved output. Reusable input data and setup helpers are allowed. Saved expected outputs, snapshots, recomputed implementation rules, and inline incidental wording pins (such as matching declarative `Display` formatting) are never oracles. An oracle being inline rather than in a fixture file does not make it strong.
- Distinct fault: one plausible consumer-visible fault this test detects, named concretely (off-by-one bound, inverted branch, dropped error, lost update under reorder, truncated write accepted as complete).
- Negative control: red evidence that the test fails for the predicted mode against absent or faulted code, not just any failure. An attack that passes against absent code is tautological. Discard it and write a sharper one.

Two further rules admit no exception. Each test binds the public seam only and must survive behavior-preserving refactors such as renames, restructures, and internal reimplementations. Distinguish semantic laws (formal preconditions, postconditions, state transitions, conservation laws, algebraic invariants, and error classifications) from shape or wording pins (superficial formatting, snapshot files, or declarative formatter phrasing). Semantic laws are the mandatory target of tests; shape or wording pins are banned as proof. A test that breaks under a refactor which preserved observable behavior is implementation-coupled: delete it, never repair it by coupling the code back to it. And there is no weak-test escape: history, coverage count, green status, prior approval, or single-occurrence regression fear never admits a test that fails this bar.

## Lines you do not cross

Never weaken an assertion, alter a fixture, skip a test, or loosen a behavioral contract to reach green. Any such edit during a green phase is a violation that stops the work: revert it, then either fix the implementation or declare a contract change and re-attack from red. Never edit a test and its implementation in the same repair step; test-fixing and code-fixing are separate cycles, each with a named justification. Never accept a tautological attack (expected value recomputed the way the code computes it) or an implementation-coupled one (mocks internals, tests private methods, asserts call counts or order, reads storage around the interface). Attacks fire at confirmed public seams only. Banned as proof are fixture oracles (saved expected outputs), contract snapshots, output format pins (matching serialized shapes or declarative formatter prose), naive fixed single-path regressions unsubsumed by a quantified property, and coverage, history, or count-driven retention.

This skill is not for hardening existing code with no behavior change (that is tests-adversarial) or for deleting weak tests (that is tests-purge-unneeded).

## Keep every test run inside a time budget

A test run with no time limit can hang forever, and a slow one breaks the red-to-green loop. Every run in this skill has a limit. A budget the user states replaces the matching default. A stricter limit the repository already configures stays in force, and a looser or missing one never removes a line. Write the budget down before the first run, and never raise a line yourself: a higher limit needs the user's word.

| Line | Default | What it bounds |
|---|---|---|
| One test | 5 seconds in the fast tier; 60 seconds in the slow tier | A single test, enforced by the runner's timeout or a wrapper; a test that hits it has failed |
| Inner loop | 30 seconds | The fast-tier command you rerun during a slice: only the tests of the clause in hand. A slow-tier test run alone for its red, green, or mutation check takes the slow-tier line instead |
| Slice gate | 5 minutes | The suite of the affected package, run once when the slice is green |
| Full suite | 15 minutes | The whole suite or one CI job, run once at the end, never inside the loop |
| Unchanged reruns | 2 per failing test | Reruns made only to tell a flake from a failure |
| Attempts | 8 per slice | One edit followed by a run: a change to the implementation, a sharpened attack, or a mutation probe |

1. Start every test command under a timeout, and never start one that cannot end by itself: no watch mode, no interactive prompt, no server left in the foreground.
2. In the loop, select the narrowest tests the runner can address: a name, a file, a package. Widen to the slice gate when the slice is green, and to the full suite once at the end. A slow-tier test of the clause in hand still runs alone, by name, for its red run, its green run, and the mutation probe.
3. A run that hits its limit is a failure with a cause. Find the cause (a deadlock, a condition nobody awaits, a wait on the network, an endless retry) before anything else. A higher limit is the user's call, asked for with the measured time.
4. A test over its line gets cheaper first: a smaller input that proves the same property, a fake clock in place of a sleep, a shared container in place of one per test, no network. When a fast-tier test cannot get cheaper and still prove its property, mark it with the runner's slow tag: it takes the slow-tier line, routine reruns skip it, and the slice gate and the full suite run it. Rerun its red proof after the tag changes. Never delete or weaken a property to save time.
5. When the slice adds or edits a CI test job, order its stages cheapest first (static checks, fast tests, then the slow tier), give the job a timeout, and make it report skipped and quarantined counts. A silent skip counts as red.
6. Never use CI as the loop. Reproduce a CI failure locally with the narrow command and iterate there.

When a line cannot be met after one attempt to make the tests cheaper, or the attempts of a slice are spent, stop and report `budget-spent`: the tests over the line with their measured times, the attempts made, and the tiering or split that would bring the work inside. Before any stop, undo a mutation probe that is still in place and confirm the code is restored. The red suite stays as it is.

## Working a slice

Work one vertical slice at a time, in this order:

1. State the invariants and behavioral clauses under attack. From the spec, callers, and independent literals, write the clauses the code must honor: valid behavior, boundaries, invariants, error semantics. A business rule is first stated as one sentence in the domain's own words (such as "an order over the credit limit is rejected"), and a rule the requirement states in two ways gets no attack; list it as unclear with both readings and ask the user which reading holds. Where a clause quantifies over inputs, state it as a property (for all valid inputs the relation holds; for all invalid inputs the rejection holds and prior state is unchanged) rather than as one worked path. List the clauses in the test suite or the plan. Confirm the seam with the user. You are done when the clauses are listed with an independent truth source each, the seam is confirmed, and every unclear rule is listed with both readings.
2. Attack first. For the current slice, write the breaking suite before any implementation: for each clause, the boundary values, the invalid input, the invariant violation, the error-path probe, the adversarial ordering that would expose a careless implementation. Prefer one quantified property per clause over a pile of fixed paths, and when neither a property nor a fixed path fits the clause, pick its style from `references/testing-styles.md`. Fixed paths survive only as documented members of a stated property, never as standalone proof. For a flag-gated change, attack both paths at the same seam: with the flag on, every clause; with the flag off, the clauses the pre-change contract already held, each against its independent oracle, never against saved output. Flag-off attacks may pass before any change, so their negative control is a fault injected into the flag-off path, which must turn them red. Run the suite. Every attack must fail red for the right reason, asserting the failure mode and not just any failure. You are done when the suite is red with each failure matching its predicted mode.
3. Implement until the attacks stop breaking it. Write only enough real code to survive the suite: no speculative features, no unrelated refactors. Rerun until green. If green cannot be reached, revert the implementation and try a different minimal approach. The attacks do not move. You are done when the suite is green with tests byte-identical to their red state.
4. Check the green for drift. Diff every test and fixture file (and any specification artifact, if one was explicitly created) against its red-phase state. Any test surface drift is a violation: revert it, then classify the change (implementation bug means fix the code; genuine contract change means declare it, update the clause list, and return to step 2). Drift that introduces a saved-output oracle, a snapshot, an incidental wording pin, or a weakened property is rejected outright, never declared as a contract change. You are done when the diff over test surfaces since red is empty, or every change is a declared contract change with its own re-attack.
5. Prove the suite catches a fault. Mutate the implementation once: flip the fix, invert a branch, shift a bound by one, and confirm at least one attack catches it. Then revert the mutation. A suite that survives its mutation probe proves nothing and returns to step 2 for a sharper attack. You are done when the probe was caught and the revert is clean.
6. Advance by vertical slice. Commit the slice (attack suite plus implementation, one commit naming the behavior), then take the next clause or seam from step 2. Multi-step work runs from a plan document listing one attack entry per requirement, ordered by dependency. Every entry puts its attack before its implementation. You are done when all agreed seams are exhausted and every test in the tree maps to a confirmed seam.

When a step fails, the rule is simple: a green reached by editing tests means revert the test edit, keep the red, and fix the code or declare the contract change aloud. An oracle violation means discard the oracle, re-derive it from the independent source, and if none exists, stop and report the missing prerequisite. An attack that cannot be written (unclear requirement, unconfirmed seam, no framework) means stop and report; never proceed to implementation on an unattacked contract. An implementation that cannot survive within the slice means revert the implementation, keep the attacks, and try a different minimal approach or stop and report. A mutation probe that survives means sharpen the attack before touching more implementation. An existing suite that breaks means revert and narrow the change until only the new slice behavior moves. Completed slices stand; a blocked cycle never invalidates prior green slices and never claims the done state. A partial result is the red suite plus its output, never a weakened green.

## Prove the result came from the intended run

Bind the claim to the actual checkout root, revision, pending changes, runner, filter and selected test names before trusting a result. Capture the runner's own exit status and complete log before any filter or formatter; in Bash save `PIPESTATUS` immediately. Zero selected, compilation or linking errors, missing setup and partial logs are not behavioral failures. Run the fixed control first and require a positive witness that setup reached the operation; compare with the trigger omitted, because the same witness cannot distinguish the fault. Classify each run as caught at the predicted assertion, survived, or inconclusive with its cause; a timeout alone proves nothing.

Show the failure and then the pass for one isolated fault at a time. Record exact pre-probe bytes and hashes by relative path, including uncommitted edits, before any temporary write. Restore only from those saved bytes, never by hand-writing an inverse edit, stash, reset or whole-file checkout. If another writer touched a path, stop rather than overwrite it; compare hashes and the pending diff before continuing. Recheck the assertion by name and require the same named tests to pass again after restoration. For delegated evidence, check the reported paths, base and selected names independently, replay the fault on an isolated copy, and retract the claim if counts disagree. Never infer separate guard coverage from one shared error.

## What you hand back

Per slice, in order: attack files, red run output with failure modes matched, green run output, mutation-probe evidence, the measured run times against the time budget, and the implementation commit SHA. Multi-step work prepends the plan document path.

## Reach for more only when

| File | Load when |
|---|---|
| `references/testing-styles.md` | A clause does not fit a single quantified property or fixed path: it is stateful, has no expected value, has a second implementation, depends on a real dependency, crosses the whole stack, or concerns timing, failure, or cost |
| `references/test-best-practices.md` | Writing a test that touches time, randomness, I/O, concurrency, shared state, or a test double, or repairing a test that is slow or flaky |
