---
name: "from-first-principles"
name_zh: "第一性原理重构"
description: "Use when a user wants to rebuild a design, organization, or API from primitives, integrate a new requirement by redesigning an existing design from scratch, or prune a design or codebase until only primitives remain as a first-principles map. Not for a perspective take: use from-perspective."
description_zh: "适用于用户想从原语重建设计、组织或 API，通过从零重设计现有设计来集成新需求，或裁剪设计/代码库直到只剩原语作为第一性原理图。不适用于观点视角类分析（用 from-perspective）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "from"
  - "first"
  - "principles"
  - "development"
examples:
  - "Use from first principles for this task"
  - "Help me apply from first principles to my current project"
examples_zh:
  - "使用第一性原理重构处理此任务"
  - "帮助我将第一性原理重构应用到当前项目中"
---

# From first principle

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

When a structure has accumulated too much history to reason about, stop patching it and reduce it to what it cannot exist without. This skill supports two read-only-source modes that each emit one named local artifact: `rebuild` (default: derive a new specification for a design, organization, or API from irreducible primitives and diff it against today's shape) and `prune` (strip one named design or codebase down to a leaf-level primitives map `<target-name>-primitives.md`).

Nothing here touches remotes, credentials, publishing, deployment, or anything irreversible, and the existing target stays read-only throughout. Rolling back means deleting the single generated artifact.

## What you start with

- In `rebuild`: the design, organization, or API target with read-only access to its current form, any new requirement being integrated, and any primitives the user insists on starting from.
- In `prune`: exactly one bounded design artifact or codebase path, plus an optional trust boundary marking sections out of scope. If more than one target is named or the boundary is unclear, stop and ask for a single bounded target before listing anything.

## Rebuild from primitives (default)

1. Name the target, say which of the three kinds it is (`design`, `organization`, or `api`), and read all affected files to understand the current design. Done when the target type is stated and all affected files are read.
2. Enumerate the irreducible primitives: the concepts, data, or operations the target cannot exist without, none derivable from something smaller inside this target. When integrating a new requirement into an existing design, treat it as a foundational assumption from the start instead of appending it onto the current shape. If the target will not reduce to stated primitives, stop and report which concept resists reduction; never invent primitives to fill a gap. Done when every primitive is listed and confirmed irreducible.
3. Derive the structure from those primitives alone, rejecting anything not forced by a primitive or a necessary composition of primitives. Done when every surviving element traces back to a primitive or composition.
4. Record the primitive or composition forcing each derived element. Label any element without a primitive basis as an open assumption, never as primitive-forced.
5. Write the rebuild specification to the local artifact: enumerated primitives, derived structure, per-element derivation steps, open assumptions, and a diff against the existing target showing what changed and what dropped as non-primitive. When integrating a new requirement, propagate the redesign across every affected reference (types, docs, examples, and rationale) and sequence the full redesign into incremental delivery steps. Emit completed sections plus open assumptions honestly if a section cannot be finished.

In `rebuild` mode, steps 3 and 4 run in a separate read-only worker. Send a neutral brief, criteria and referenced paths only: the target kind, the new requirement or constraints, and the enumerated primitives, with the existing shape, your preferred structure, and prior debate stripped; strip author rationale as well so the derivation does not anchor on today's design. Never fork or resume an earlier worker, and never self-review. The parent keeps steps 1, 2 and 5, including the diff against the existing target and the written artifact, and the `prune` mode stays in the parent. Record two-axis isolation: `parent-turn: verified` or `parent-turn: unverified`, and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. If the worker fails, times out, or returns empty, retry once with a new read-only reviewer; if the retry fails or no worker can run, record `not run` and write no rebuild specification.

## Prune to a primitives map

1. Inventory every named component inside the target boundary: modules, classes, functions, data structures, and abstractions, skipping nothing including deprecated and generated sections.
2. Label each component as `primitive` (language keyword, stdlib call, well-known third-party call with a single documented responsibility, or human-declared irreducible building block; a human asserting a composite is primitive outranks the taxonomy) or `composite` (anything hiding a decision, delegating to another named component, or expressible more simply).
3. Decompose each composite recursively into its constituents, stopping only at primitives.
4. Write `<target-name>-primitives.md` as a tree or structured list where every leaf in a finished map is a primitive, annotating leaves that represent architectural decisions rather than code units.

If decomposition circles without reaching primitives, stop and mark the contested section `loop-detected`. If work stops before full decomposition, emit the partial map with a `non-converged` marker and never claim completeness.

## What you hand back

In `rebuild`: the local rebuild specification ordered as enumerated primitives, derived structure, per-element derivation steps, change-and-elimination diff against the existing target (including affected types, docs, examples, rationale, and incremental delivery steps when integrating a new requirement), and open assumptions. Include the derivation worker's two-axis isolation or `not run`.

In `prune`: `<target-name>-primitives.md` with primitive leaves, decision annotations, and any `loop-detected` or `non-converged` markers.
