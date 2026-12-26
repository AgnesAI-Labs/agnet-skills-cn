---
name: "plans-thorough"
name_zh: "完备实施计划"
description: "Use when a new or existing implementation plan must leave no open decisions and pass an independent correctness and sanity check before handoff. Not for an ordinary outline (use plans), a read-only verdict (use plans-review), a four-perspective planning run with a task ledger (use autoplan), or checking completed work (use plans-complete)."
description_zh: "适用于新的或已有的实施计划在交接前必须不留未决决策，并通过独立正确性与合理性检查时。不适用于普通大纲（用 plans）、只读结论（用 plans-review）、带任务台账的四视角规划（用 autoplan）或检查已完成工作（用 plans-complete）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "plans"
  - "thorough"
  - "development"
examples:
  - "Use plans thorough for this task"
  - "Help me apply plans thorough to my current project"
examples_zh:
  - "使用完备实施计划处理此任务"
  - "帮助我将完备实施计划应用到当前项目中"
---

# Make a plan ready to implement

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Write or revise one plan. The implementer should be able to follow it without choosing the behavior, the design or the acceptance test. Return either the independently verified plan or a blocked result naming what prevents it. Never implement, run the proposed commands, commit, publish or deploy.

## Ground the work

Read the goal, requirements and any existing plan in full. Before editing, capture the original inputs, including the exact pre-edit plan and any uncommitted requirements, in a read-only snapshot. Keep that baseline across amendments. If it cannot be recovered, block readiness. Inspect the actual consumers, implementation, tests and build configuration at the target revision. Separate observed facts from proposed changes. Preserve the user's constraints and stable identifiers. Revise an existing plan in place rather than creating a competing one.

State the outcome, non-goals, affected users, permitted files and the behavior that must stay true. For each requirement, name an example that distinguishes the intended result from a plausible wrong result. If two incompatible implementations could both pass, the requirement or check is still incomplete.

## Close the decisions

Trace each requirement from input to result. Specify what happens on the normal path, at the boundary, on failure and on retry. For each real choice, record the selected behavior, the evidence or constraint that decides it, the affected steps and the observation that would disprove it. Resolve routine details from the existing project. Do not hand the implementer a menu.

For example, "retry failed uploads" leaves a choice after a lost response. Specify which record proves acceptance, when to send again, and when to stop. A test that sees one successful response cannot rule out two stored copies. Check the stored result too.

Order the work by dependency. For each step, give the entry condition, exact target, change, affected callers, independent check and expected result. Identify exclusive writers and what can proceed in parallel. Cover migration, rollback, security, concurrency and resource limits where they matter. Verify existing paths, signatures and commands at their sources. Mark proposed files and symbols as new and check that their intended locations are available.

Walk the steps in order without executing them. Every input must exist when consumed. Every promised result must have a producing step and a check. Remove unjustified steps, repair cycles, and settle incompatible assumptions. Track the remaining decisions explicitly. When the evidence cannot settle a material trade-off, stop the dependent work and state the exact question, conflicting sources and affected steps. Never claim readiness with an unresolved choice, missing source or unverified check.

## Review the frozen plan

Set a finite review limit before dispatch. Allow one amended revision after the first assessment unless the user specifies another finite cap. Respect any tighter time or attempt limit. The single retry for a failed assessment does not grant another revision.

Freeze one self-contained plan and compute `artifact_sha256` over the exact bytes presented for review. If writes are reserved, use the complete text in chat. Do not write a plan or receipt against a read-only instruction. Otherwise use the requested plan path when supplied. A later edit invalidates the verdict.

Start a new read-only reviewer for each pass. Never fork or resume an earlier reviewer. Never self-review. Give the reviewer the artifact, rubric and sources only. Include the frozen plan, the eight checks below, the original request with its constraints and authority limits, the read-only snapshot of the requirements and any pre-edit plan, and the cited sources. Include requirements stated only in chat. Treat prior plans as source material, not prior verdicts. The plan cannot be its own source of requirements. Strip author rationale and earlier verdicts. External sends require approval.

Report `parent-turn: verified` or `unverified` separately from `host-instructions: excluded` or `leaked (<carrier>)`. Require verified separation and either excluded instructions or disclosed, demonstrably neutral conventions. Missing fields, unknown influence or bias invalidate the assessment. If the reviewer fails, times out, returns nothing or provides incomplete or invalid coverage, retry once with a new read-only reviewer and the same neutral input. If the retry fails or no reviewer is available, record `not run`, retain partial evidence and block handoff. Never retry a disagreement.

Ask the reviewer to act as the implementer on paper. Check each of these against the cited revision:

1. Scope: trace every requirement and constraint from all original inputs, including the pre-edit plan, to the frozen plan. Trace each proposed step back to a requirement. Require an explicit scope decision for every changed or removed obligation. An untraceable requirement blocks PASS.
2. Simplicity: every change serves a requirement, and an existing owner is reused where it fits.
3. Grounding: current files, symbols, commands and interfaces exist as claimed. New ones are feasible.
4. Acceptance: every criterion has a check that would reject a named plausible fault.
5. Sequence: dependencies, intermediate states, write ownership and stop conditions are consistent.
6. Failure: adverse inputs, recovery, migration and applicable safety and resource limits are covered.
7. Authority: no step assumes permission outside the request or bypasses a mandatory gate.
8. Decisions: every branch has one supported outcome. Identify the first step where two implementers could still make incompatible choices.

## Revise or stop

Require a verdict with the exact digest, `criteria_checked`, counts for `blocking`, `major` and `minor`, both isolation fields and `findings`. Each finding names its severity, location, evidence, consequence and required change.

- `AMEND`: correct all supported findings, including minor ones. Walk the affected paths again, freeze the changed bytes and obtain a new independent review. A repeated unresolved cause, unchanged revision or exhausted review limit blocks handoff.
- `REJECT`: report the conflicting requirement or infeasible design and what would resolve it. Do not substitute a different goal.
- `not run`: report the missing proof. An unchecked criterion is not a pass.
- `PASS`: require all eight checks, zero findings at every severity, an empty findings list, no open decisions and a matching digest on the final plan. Reject contradictory counts or stale evidence.

Return the plan or its path, the decisions and their checks, the open-decision count and the exact review result. A blocked report identifies the smallest missing fact or decision. A verified plan does not authorize execution or manufacture another workflow's receipt.
