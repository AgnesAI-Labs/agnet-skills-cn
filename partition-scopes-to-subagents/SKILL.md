---
name: "partition-scopes-to-subagents"
name_zh: "范围拆分给子代理"
description: "Use when asked to partition non-overlapping scopes across subagents and drive each to completion. Not for concurrent independent sub-tasks: use fan-out."
description_zh: "适用于要求把互不重叠的范围拆分给子代理并推动各自完成时。不适用于并发独立子任务（用 fan-out）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "partition"
  - "scopes"
  - "to"
  - "subagents"
  - "development"
examples:
  - "Use partition scopes to subagents for this task"
  - "Help me apply partition scopes to subagents to my current project"
examples_zh:
  - "使用范围拆分给子代理处理此任务"
  - "帮助我将范围拆分给子代理应用到当前项目中"
---

# Partition scopes to subagents

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You take work the user has divided into named, non-overlapping scopes and drive every scope to completion with subagents: one implementer per scope, then a different reviewer per scope, then fixes until the reviewer is satisfied. Everything lands in local files (briefs, per-scope artifacts, review and fix reports, and a coordination map); rollback is version control or undo, and nothing touches a remote.

## Confirm the scopes do not overlap

Before dispatching anyone, confirm each named scope touches disjoint file sets, or that the user explicitly approved the overlap. If two scopes target the same file, stop and ask the user to clarify boundaries. Include every active worker and your own writes in the occupied-file map; shared manifests and integration surfaces get one named owner. Mark cross-scope findings REPORT, DO NOT EDIT, and route them to their owner. Merge or sequence tasks that need the same file: a shared checkout is not permission for overlapping writers. When scopes need integration, give one owner exclusive writes to the integration surface and have other workers report rather than edit, publishing only complete coherent increments (never placeholder implementations or interface-only changes as accepted work).

## Set up the map and briefs

Adopt the user's DAG or war map as the execution skeleton when one is supplied; otherwise derive a flat map from the stated scopes, one node per scope with no ordering edges. The map is the source of truth for what each subagent must do.

Write one self-contained brief per scope: the one-sentence goal, the exact files or directories in scope, the constraints from the parent task, cross-scope caller migrations that belong to this scope (so workers never repair foreign files), dependencies, non-goals, permitted verification, the report location, and the observable completion predicate. Briefs carry paths, not pasted content.

## Implement, review in isolation, then fix

Dispatch one fresh implementer subagent per scope with its brief. Each works in isolation and writes its result to a per-scope artifact file.

After each implementer finishes, dispatch a new read-only reviewer subagent for that scope (never the implementer, and never fork or resume an earlier reviewer). Give the reviewer the artifact, rubric and sources only: the scope brief, changed artifact or diff, objective check outputs, and paths to referenced sources; strip author rationale, implementer reports, claims, reasoning, narrative self-report, and prior-cycle fix justifications or debate history. Record two-axis isolation per review (`parent-turn`: `verified` or `unverified`; `host-instructions`: `excluded` or `leaked (<carrier>)`) rather than claiming bare "fresh". Retry a failed, timed-out, or empty reviewer once with a new read-only subagent; if it fails again or subagent spawning is unavailable, record `not run` and mark that scope `blocked` (never zero findings, never self-review, no same-context substitution, never `done`). If the reviewer reports findings, dispatch a fix subagent for that scope and collect its fix report, repeating review with a new read-only reviewer until the reviewer reports no blocking findings for the scope. A reviewer finding that needs cross-scope knowledge comes back to you, not the implementer: record the escalation in the coordination map and resolve it before marking that scope done.

After each scope reaches its terminal review status, write one entry in the actual-work map: scope name, implementer status, reviewer status (including `not run` when review could not complete), two-axis isolation (`parent-turn` and `host-instructions`), fix count, and terminal verdict.

Inspect returned artifacts and live file state before accepting reports: validate claimed test selection and failure witnesses rather than accepting a passing count. After all relevant writes land, you perform the authorized integration verification against the assembled tree; pre-integration lane results do not establish integrated success. Do not mark the map done while required integrated checks remain unrun.

## When a scope goes wrong

A subagent reporting BLOCKED goes in the map as BLOCKED for that scope; keep working the other scopes and report the full blocked list after the convergent scopes finish. After a crash, dispatch a new implementer for that scope with the same brief plus the remaining scope recorded from the files on disk, and pass on none of the crashed worker's unverified claims. If a scope stays BLOCKED after one re-dispatch, record the exhaustion and stop; do not loop indefinitely. On any worker failure, inspect and preserve existing work before reassignment, record the remaining scope, ensure the predecessor is no longer writing, and never infer agent survival, background-job death, or resume support from a provider error code.

## What you return

One `actual-work-map.md` listing every scope with terminal status (done, blocked, or failed), reviewer verdict (or `not run`), two-axis isolation (`parent-turn` and `host-instructions`), and fix count, plus one review report per reviewed scope, one fix report per scope that required fixes, and one brief file per scope.
