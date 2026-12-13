---
name: pptx-deck-context
description: >-
  Use when preparing the narrative, sources, and design context for a new
  editable PPTX deck.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/pptx-deck-creation/skills/pptx-deck-context
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
tags:
  - pptx
  - deck
  - context
examples:
  - Use pptx deck context for this task
  - Help me apply pptx deck context to my current project
name_zh: PPTX 演示文稿语境
description_zh: 用于为新建可编辑 PPTX 演示文稿梳理叙事主线、参考来源与设计背景。
examples_zh:
  - 在当前任务中使用 PPTX 演示文稿语境
  - 帮我将 PPTX 演示文稿语境应用到当前项目中
---

# PPTX Deck Context

Prepare the deck before coordinates or PPTX objects are authored. This skill owns the business narrative, source lineage, and design lock.

## Decision sequence

1. Confirm audience, decision, slide count, language, sources, and brand requirements.
2. Use the user-selected narrative framework. If none is specified, offer `mckinsey`, `scqa`, `pyramid`, `mece`, `action-title`, `assertion-evidence`, `exec-summary-first`, or `custom`; do not choose silently.
3. Assign stable source IDs and plan a `source_ref` for every metric, quotation, chart value, and factual claim.
4. Choose a documented design direction. Prefer a user brand guide, then read-only reference-deck evidence, then a reusable profile from `references/design-profiles.md`.
5. Record the framework, assumptions, source manifest, palette, typography, spacing, and signature elements in `summary` before authoring slides.

## Rules

- One slide should communicate one message, with an action-style title where the framework calls for it.
- Treat design references as design evidence, not content or asset sources.
- Do not copy external fonts, images, icons, or logos without recorded licensing evidence.
- Translate design signals into explicit fills, typography, spacing, and bboxes; do not rely on an automatic layout engine.
- Keep long source material concise. Ask for a summary or decision-relevant excerpt instead of turning a deck spec into a document dump.

See `references/design-profiles.md` for reusable profile guidance.
