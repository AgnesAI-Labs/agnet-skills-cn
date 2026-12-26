---
name: "tasty-abstraction"
name_zh: "抽象边界设计"
description: "Use when a user wants to design an abstraction boundary that collapses a complex implementation into a simpler interface without leaking internal state, classify abstractions as useful, bad, or busy, or keep one shallow level. Not for implementation."
description_zh: "适用于用户想设计能把复杂实现折叠为更简单接口且不泄漏内部状态的抽象边界、把抽象分类为有用/糟糕/过度，或保留一个浅层抽象时。不适用于具体实现。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "tasty"
  - "abstraction"
  - "development"
examples:
  - "Use tasty abstraction for this task"
  - "Help me apply tasty abstraction to my current project"
examples_zh:
  - "使用抽象边界设计处理此任务"
  - "帮助我将抽象边界设计应用到当前项目中"
---

# Tasty abstraction

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Some surfaces are too raw to use directly: too many concepts, too many ways to break, too much expert knowledge per call. This job designs a boundary that collapses that complexity into one simpler interface, and it documents exactly where the raw surface still shows through. It stops at the design. Nothing here gets implemented.

This job is read-only. It creates no files, changes no code, and touches no credentials, remotes, or paid systems. Its only product is a specification or a classification delivered as chat output.

Pick one branch by the request. A design request (a new boundary for a named problem) takes the design branch. A classification request (which existing abstractions earn their keep) takes the classification branch. Do not run both unless the user asks for both.

## Design a new boundary

### What you need from the user

| Input | Why it matters |
|---|---|
| Target problem | The concrete complexity, repetition, or leak the abstraction must address. |
| Raw form | The current unabstracted surface the user works with directly. |
| Failure modes | The ways the raw form breaks, surprises, or requires expert knowledge. |

All three are required. Without them there is nothing to design against.

### Mapping the raw surface

List every operation, concept, and escape hatch the user touches today, plus every supplied failure mode. If the raw form turns out to have no meaningful complexity, say so and stop. No problem means no specification.

### Proposing the collapsed boundary

Propose one boundary that meets all three of these constraints:

1. It collapses at least two raw-form concepts into one interface operation.
2. It exposes every escape hatch the raw form offers, either as a direct pass-through or as a named override.
3. It introduces no concept that does not already exist in the raw form.

If no boundary can meet all three without leaking the very problem it exists to hide, report which leak breaks the boundary and write no specification.

### Mapping the escape hatches

For every point where the user must reach past the abstraction, state whether that hatch is a direct pass-through or a named override, and name the configuration or seam that carries it. Leave none unclassified.

### Naming what still leaks

Every point where the abstraction can break, surprise, or demand raw-form knowledge is a leak. For each one, state the trade-off: what the abstraction gains by leaking here, and what the user must still understand. If you find none, check every mapped operation and supplied failure mode against the boundary before reporting that.

### Writing the specification

The specification contains the abstraction name, the boundary definition, a table comparing raw-form concepts to abstraction concepts, the escape-hatch mapping, the leak inventory with its trade-offs, and a usage contract stating when to use the abstraction, when to bypass it, and what raw-form knowledge the user still needs. Deliver it as chat output.

A failed step in the design branch means no specification at all. Partial results are never delivered as artifacts.

## Classify existing abstractions

Good abstractions earn their keep; the rest is ceremony. This branch sorts every abstraction in scope into useful, bad, or busy, then keeps a single shallow level, the one whose payoff over writing the code inline is largest.

### What you need before judging

Ask for an explicit list of abstractions (wrappers, helpers, interfaces, layers, adapters) or a scope (file, module, function set) you can enumerate yourself. If the input gives you neither, stop and ask for one rather than guessing which wrappers count.

For each abstraction you also need two things: whose code uses it (the immediate consumer when nobody says otherwise), and what the wrapped operation actually is. When the underlying operation is unknowable, do not invent a raw form. That abstraction leaves the review marked unclassified and carries no recommendation.

### Judge cooked against raw, same caller, same task

For every abstraction in scope, write both forms at the same caller task: the raw form, what the caller writes without the abstraction, and the cooked form, what the caller writes with it. Both forms must serve the identical task for the identical caller, or the comparison is meaningless.

Then classify by asking whether the cooked form is genuinely easier (fewer concepts, less ceremony, fewer places to get wrong):

| Class | Meaning |
|---|---|
| useful | The cooked form is easier than the raw form. |
| bad | The cooked form is harder: more indirection, more concepts, or more ceremony than going inline. |
| busy | The cooked form is neither easier nor harder. It relocates complexity without reducing what the caller must get right. |
| unclassified | No concrete raw form could be written because the operation is unknown. |

### Keep one level, never a stack

From the useful pile, keep exactly one: the abstraction whose cooked-form advantage over its raw form is largest, compared across the entire review. In a mixed-caller set, never select one winner per caller. Select the single largest useful improvement overall, or none. If nothing is useful, say so plainly and select nothing. That is a valid result, not a failure.

### What you hand back

A table with one row per abstraction (its name, a raw-form summary, a cooked-form summary, and its class), followed by the single level you kept with its cooked-versus-raw justification, or the explicit statement that no level was selected because nothing was useful.
