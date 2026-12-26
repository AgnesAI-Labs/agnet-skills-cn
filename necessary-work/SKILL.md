---
name: "necessary-work"
name_zh: "最小必要工作"
description: "Use when work is about to grow past the ask, the task may already be done, or the user requests only the minimum. Not for executing the work: use tests-practices to build or grill-core to fix."
description_zh: "适用于工作即将超出请求范围、任务可能已完成，或用户只要求最小改动时。不适用于执行工作（构建用 tests-practices，修复用 grill-core）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "necessary"
  - "work"
  - "development"
examples:
  - "Use necessary work for this task"
  - "Help me apply necessary work to my current project"
examples_zh:
  - "使用最小必要工作处理此任务"
  - "帮助我将最小必要工作应用到当前项目中"
---

# Necessary work

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Decide what work is actually needed before anyone does it. Write down the outcome and the smallest proof that would show it, admit only actions that close a real gap, and stop once the minimum set is identified. This skill classifies scope. It changes nothing.

## Authority you have here

Read-only. No file, version control, credential, paid, published, deployed, or remote change of any kind. Read the request, the environment, the binding policies, and the available evidence, assess them, and produce a scope decision. Nothing else.

## What you work from

- The request and whatever evidence already shows its current state.
- Binding environmental limits or authoritative policies that constrain the outcome.
- Existing measurements only. When the delete test proves a new one is necessary, admit it as an action instead of taking it here.
- Where the request is ambiguous and the inputs cannot resolve it, take the smallest interpretation consistent with the stated intent and record that choice openly.
- A later user message that repeats the request with a wider target or more scope replaces the contract. Restate the outcome and the minimum proof for the new target, then classify again.

## Paring the work down

1. Write the outcome and the minimum evidence that would prove it, before admitting any work. The contract exists once both are stated in writing.
2. List only candidate actions that could close a stated outcome or proof gap. No action is necessary just because it is useful, conventional, safer, cleaner, or more thorough, so admit none by default.
3. Run the delete test on each candidate: if deleting it would leave the outcome unmet or unproven, admit only its smallest reliable form. Otherwise reject it. Every candidate ends with an admit-or-reject decision and its test result.
4. Admit a limit, threshold, retry, budget, abstraction, artifact, check, process, or follow-up only when its necessity comes from the request, the environment, authoritative policy, or measured evidence. Every admitted action names its source.
5. Classify the admitted and rejected candidates without executing anything or changing any state. Never widen scope or invent evidence to cover a missing input.
6. Stop as soon as the admitted actions and minimum proof satisfy the contract. Add no speculative follow-up work.

## When the classification cannot close

- The request is ambiguous: bind the smallest interpretation consistent with stated intent, flag the ambiguity in the output, and do not widen the contract.
- A candidate has no necessity source: reject it and name the missing request, environmental limit, policy, or evidence. Never invent support for it.
- The available evidence cannot prove the contract: return `blocked` with the exact unproven part and the missing evidence. Do not claim completion, and do not run a new check under this read-only authority.
- A candidate slipped in that fails the delete test: remove it and recompute the minimum set. Since this procedure mutates nothing, no rollback is needed.

A partial classification is acceptable only with its unresolved items named. It counts as success only when the done condition above holds.

## What to hand back

A scope decision ordered by the steps that produced it: the outcome, the minimum proof, the admitted actions (each with the contract gap it closes), the rejected candidates (each with its delete-test result), and a status of `sufficient`, `already done`, or `blocked`.
