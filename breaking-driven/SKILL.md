---
name: "breaking-driven"
name_zh: "破坏式重构开发"
description: "Use when bloated code needs clean re-derivation, or the user says \"this module is bloated\" or \"break it and rebuild\". Not for untracked data or changes without VCS rollback."
description_zh: "适用于臃肿代码需要干净地重新推导，或用户说「this module is bloated」「break it and rebuild」时。不适用于无版本控制回滚保障的未跟踪数据或改动。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "breaking"
  - "driven"
  - "development"
examples:
  - "Use breaking driven for this task"
  - "Help me apply breaking driven to my current project"
examples_zh:
  - "使用破坏式重构开发处理此任务"
  - "帮助我将破坏式重构开发应用到当前项目中"
---

# Breaking-driven development

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Some modules are past patching: layers of buildup, duplicated branches, indirection that no longer serves any caller. This skill rebuilds such a module from its consumer contract instead of refactoring its structure, so the buildup cannot reproduce itself under fresh names. It runs on one target at a time, deletes everything the contract does not require, and commits each target atomically with its essential behaviors tested.

It works only where version control can undo it: every mutation touches VCS-tracked targets, the exact set is shown before anything is deleted, and nothing is pushed anywhere. There is no remote mutation in this skill. Before the first deletion, the target paths must have no uncommitted changes; if they do, stop and report those paths, because reverting to the last green commit would also discard them.

## Name the target

A named path goes straight to work. When the user stacks this skill with other directives as a standing stance and the current work has identifiable targets, apply it only to those targets. Do not start a repo-wide survey.

Outside that case, a blank invocation or explicit repo-wide wording is the only license to survey: rank candidates by bloat signal, size, duplication, indirection depth, and branch density, then work the list in order, one target committed before the next begins. Anything identifiable scopes to itself. Each invocation is one run with no standing cadence; a recurring sweep needs a cadence request in that invocation. Never escalate a named grievance into a whole-tree campaign, and never treat a trigger phrase alone as a request for a sweep.

## Separate interior from boundary

Inventory the target's consumers and mark each surface as one of:

*   Interior: every caller is in-tree, nothing persisted or shipped.
*   Boundary: public API, wire or on-disk format, config running in someone else's deployment, plugin point, anything a version was promised against.

Interior is a conclusion, not a default: every consumer channel static analysis cannot resolve (reflection, string dispatch, generated code, external integrations, operator runbooks) carries boundary class until evidence or an explicit yes moves it. An empty grep over dynamic dispatch is not evidence; unresolved means boundary. Nothing below proceeds on an unclassified surface.

## Write the contract, then look away

State what the target owes its callers, sourced from call-site usage, existing tests, and the public signature (never from the target's own internals), and build the replacement from that statement alone. Taking the contract from the old structure would carry the buildup into the replacement.

## Walk every old behavior

Go through the old implementation function by function, branch by branch within a single function, and for each behavior name where it lives in the replacement or classify it. Read for behavior rather than structure: branches, guards, early returns, side effects, ordering guarantees, error and failure semantics, state transitions. This audit is the only backstop in the method (nothing executable proves the replacement equivalent), so a behavior never read is a feature deleted by accident, and the walk is exhaustive, not impressionistic. Classify each behavior with a one-line reason as one of:

*   Essential: fold it into the replacement.
*   Residue: cut it.

Performance characteristics are out of scope; benchmark separately when the target is hot. Nothing is cut or kept without its classification.

## Ask before touching the boundary

Present every boundary surface and get an explicit answer before touching it. Interior surfaces need no ask; demolish them. Each boundary surface carries a recorded answer:

*   Yes: cut it.
*   No: keep it permanently. It is contract, not residue.

Cut none on silence or after a no. A general instruction such as no defer or do all of it is never a recorded answer for a boundary surface. Each boundary surface needs its own yes or no after it has been presented with its class.

## Demolish, test, commit

Delete the old implementation and every surface reachable only from it. Do not write an adapter from the new shape back to the old: that resurrects the demolished structure under a new name. Run the repo's existing test suite, and cover every behavior classified essential that had no test. Commit this target atomically before starting the next. A search for every symbol classified residue must return nothing (no unused imports, deps, types, or files survive), while surfaces kept essential or refused at the boundary gate keep their identifiers: they are the contract, not leftovers. Half-demolished is the forbidden state: finish a target or revert it via version control to the last green commit, never ship the middle.

## When it goes wrong

- Residue remains: symbols, imports, config keys, or doc references classified residue still resolve. Delete them; do not ship until the search is empty.
- Verifier red: the repo's own tests or build fail against the replacement. Fix the replacement or revert the target; never ship red or swallow the failure.
- Campaign stalled mid-target: a target is half old, half new. Finish it or revert it to the last green commit rather than widen scope or invent evidence; never leave or ship the middle.
- Divergence unclassified: old behavior neither folded in as essential nor cut as residue. Complete the walk before proceeding.
- Boundary cut without an answer: a published surface was destroyed on silence or after a no. Restore it from version control and settle the question.
- Scope exceeded: a repo-wide sweep ran off a named target. Revert the untargeted work.
- Never report the work as done while any of these conditions holds.

## What you hand back

Each target produces a clean demolition: consumer contract restated, replacement derived from it, every old behavior classified essential or residue, residue deleted, essential behaviors tested, target committed atomically with the verifier green. A repo-wide campaign produces one such commit per target in ranked order.
