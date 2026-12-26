---
name: "developer-content"
name_zh: "开发者内容包编写"
description: "Use when preparing an evidence-backed developer content package with runnable examples and accuracy checks. Not for publishing, fabricating results, or unverified performance claims."
description_zh: "适用于准备有证据支撑的开发者内容包，包含可运行示例与准确性检查。不适用于发布、编造结果或未经验证的性能宣称。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "developer"
  - "content"
  - "development"
examples:
  - "Use developer content for this task"
  - "Help me apply developer content to my current project"
examples_zh:
  - "使用开发者内容包编写处理此任务"
  - "帮助我将开发者内容包编写应用到当前项目中"
---

# Developer content

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Prepare a developer content package (tutorial, guide, comparison, troubleshooting piece, or technical announcement) that a reader can run and an author can trust. Preparation only: nothing is published, and drafting a piece never implies it was executed.

## What you need before starting

- `audience` (required): who the piece serves and their starting point.
- `goal` (required): the one thing the reader can do afterward.
- `material` (required): supplied code, docs, or an explicitly requested read-only research pass.
- `mode` (optional): tutorial, guide, comparison, troubleshooting, or announcement. Defaults to guide when omitted.

Formatting and design tools may be referenced as optional aids; they are never required dependencies.

## Shaping the piece

Work through these in order:

1. Fix audience, goal, and mode, then state prerequisites including imports, versions, and setup, complete enough that a reader matching them can start.
2. Build the outline with progressive complexity: concept, minimal working example, real variation, errors, tradeoffs, next steps. Each section names what the reader can do after it. Each distinct use mode the piece promises gets its first success at its first needed step, with one primary example and links for alternatives.
3. Prepare runnable examples with exact inputs, expected output, error handling, and troubleshooting for the likeliest failures. Cover at least one failure path per example.
4. Label every code block with its kind (runnable source, command, illustrative output, or pseudocode), its producer and revision, and a visible status: verified (ran against the stated versions, with the actual result) or unverified (not run, with what would verify it stated beside it). Run folded setup before marking anything verified. A blocked example is unverified.
5. Attach sources for every factual claim. Fictional case studies are forbidden, and no multiplier or speedup claim stands without measurement behind it. Check every link and migration destination resolves; a missing public entry or absent destination holds the claim that depends on it.
6. Submit the package to technical-accuracy review as a checklist the author runs: versions, imports, outputs, errors, links, each ending in pass or a flagged item.

## When the material falls short

- Material too thin for the goal: narrow the goal or name the missing material.

## What you hand back

A content package ready for the author to use: audience and goal, prerequisites, outline, runnable examples with expected output and error paths, tradeoff notes, source list, next steps, verification marks on every code block, and the accuracy checklist result. No fabricated result, fictional case study, or unverified speedup claim remains.
