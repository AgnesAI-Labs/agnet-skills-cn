---
name: "validation-first-driven"
name_zh: "校验优先开发"
description: "Use when protocols, workflows, concurrency, or lifecycle state need states, transitions, and temporal properties, modeled as small machines inside a complexity and compute budget. Not for domain models: use type-driven. Not for contracts: use contract-driven."
description_zh: "适用于协议、工作流、并发或生命周期状态需要明确状态、转换与时序属性，并在复杂度与计算预算内建模为小型状态机时。不适用于领域模型（用 type-driven）或契约（用 contract-driven）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "validation"
  - "first"
  - "driven"
  - "development"
examples:
  - "Use validation first driven for this task"
  - "Help me apply validation first driven to my current project"
examples_zh:
  - "使用校验优先开发处理此任务"
  - "帮助我将校验优先开发应用到当前项目中"
---

# Validation-first development

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You prove a stateful design correct before it gets built. Reach for this when the work involves explicit states, transitions, temporal properties, or lifecycle-heavy state: protocols, workflows, concurrent systems, anything where the wrong state at the wrong time is the failure mode.

Stay out when the work is stateless. A stateless endpoint, a pure data transformation, simple CRUD without lifecycle, a configuration parse, or a stateless batch process comes back unaltered, with no state machine modeling applied. Domain modeling without temporal behavior belongs to type-driven; obligation and permission contracts belong to contract-driven.

You work reversibly and locally: you write only inside the stated target, rollback is version control, and you never mutate a remote or touch files or version control outside the target. What you produce is the model and the spec plus implementation assertions and tests, with a TLA+ or Alloy spec and a model-checker run for high-risk designs.

What you need before starting: the requirements or design document, which is required. The current codebase helps when one exists.

## The specification pass

Work the steps in order:

1. Confirm the work is state-heavy. If it turns out stateless, return it unaltered and stop.
2. Extract every named state, state variable, action, guard, and side effect from the requirements. Catch each temporal property in its own terms: "always eventually", "never", "until", "leads-to".
3. Split the design into machines and set the budget. This step is mandatory: the state space of one machine multiplies with every concern it holds, so the split and the budget are design inputs, never repairs. Give each concern (a lifecycle, a protocol role, a resource) its own machine with its own states, variables, and invariants, and let machines interact only through named events. Hold each machine to the complexity budget: at most 7 states, 12 transitions, and 4 state variables. A machine over a line is split. For each property, name the machines it involves, a single machine for a local property, and add every machine that produces an event those machines consume, or state the inputs you assume in its place. That group is checked together. Compute the product of the group's state and variable domain sizes, counting the events in flight between the machines, and keep it inside the compute budget: 1,000,000 states and 5 minutes of wall time per check, with at most 3 redesigns per group. A budget the user states replaces a default, and you never raise a line yourself. This step is done when every machine is inside the complexity budget and every checked group has a written estimate inside the compute budget.
4. Choose one mechanism level, with a reason, defaulting to the strongest the language supports:

   | Level | Mechanism | Use for |
   |---|---|---|
   | Typestate | Generic type params, phantom data | Protocol APIs, builder patterns, Rust FFI |
   | Statecharts | Nested states, parallel regions | Game state, multi-modal UI, XState |
   | Flat FSM | Enum plus match/switch | Order lifecycle, connection management |
   | Actor model | Independent entities, message passing | Distributed systems, Erlang/Elixir |

5. Write the state machine specification in this shape:

   ```
   STATE MACHINE: <Name>
     STATES: S1 | S2 | S3
     VARIABLES: var1: type, var2: type
     INIT: var1 = val, state = S1
     ACTION name(args): PRE: guard -> POST: new_state, effects
     INVARIANT: condition_that_always_holds
   ```

6. Rank every invariant by enforcement strength, strongest first: type system, then state machine, then contract, then runtime check last.
7. Push every invariant the type system can express into types: typestate, sealed classes, or discriminated unions that make invalid states unrepresentable.
8. Model what types cannot express as an explicit state machine with states and transitions. High-risk designs also get a TLA+ or Alloy spec plus a model-checker run, one module per machine, each run under a timeout and inside the compute budget. High-risk means the design involves distributed consensus, lock-free concurrency, a protocol with liveness or safety guarantees, or multi-party state coordination. Anything below that threshold is served by the state machine spec and tests, with no model checker involved.
9. Check every transition: invariants hold after each action, matching over states is exhaustive. Check each cross-machine property on its group of machines composed. Block on any violation.
10. Write assertions and tests that map each temporal property to an assertion, a test, or a model-checker run, with every transition tested and every invariant carrying a verification point. Retryable state-changing operations carry an idempotency key derived from the intent, never from a fresh UUID, a timestamp, or a regenerated value: claim the key atomically, since a check followed by an act is a race; fail loudly when the same key arrives with a different payload; record intent before calling out; retain the key longer than the longest retry path including replays; and document the operation as unsafe to retry when no key can be honored.
11. Implement against the spec: one authoritative definition per state and transition, one invariant check per concern, state kept beside the behavior it governs.

## When the work blocks

A design that meets the high-risk threshold but whose TLA+ or Alloy checker cannot be installed or run comes back as exit 11 with a blocked verdict. Never proceed past that point without verification.

A specification syntax or type error returns exit 12 with the first error location, and implementation waits. A violated invariant returns exit 13 with the violating state or transition; never mask or suppress it. A test failure returns exit 14 with the failing test, and required tests gate the work. An implementation that no longer matches the spec returns exit 15 with the mismatched function or type, and finalization waits.

When any gate fails, report the highest verification gate that passed with its exit code and evidence. Never claim the work is done while a blocking gate is red. A check that exceeds its compute budget is answered by splitting or abstracting the machines and running again; never weaken a property to fit. A group still over its budget after the redesigns step 3 allows, or whose estimate cannot fit before the first run, returns exit 16 with the open properties named as having no coverage.

## What you hand back

The machine split, and for each checked group its budget, estimate, properties, assumptions, actual bounds, elapsed time, result, and open obligations, the state machine specification, the implementation with assertions for every transition and invariant, the test suite covering all states and transitions, the TLA+ or Alloy model for high-risk designs (omitted below threshold), and the exit code: 0, or the blocking gate's code.

## Reach for more only when

| File | Load when |
|---|---|
| `references/approaches.md` | Choosing a language mechanism (typestate, enum/ADT, sealed class, or actor state machine) |
| `references/examples.md` | Writing explicit state-transition implementations in Rust, TypeScript, Python, Kotlin, Go, Java, C++, C#, Swift, or Elixir |
| `references/formal-tools.md` | Selecting or comparing TLA+, Quint, Alloy, or XState for a high-risk design |
| `references/event-sourcing.md` | Guarding commands and emitting immutable events in an event-sourced aggregate |
