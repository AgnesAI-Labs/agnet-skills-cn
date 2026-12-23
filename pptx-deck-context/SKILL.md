---
name: pptx-deck-context
name_ar: "سياق عرض PPTX"
description: >-
  Use when preparing the narrative, sources, and design context for a new
  editable PPTX deck.
author: wshobson
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - pptx
  - deck
  - context
examples:
  - Use pptx deck context for this task
  - Help me apply pptx deck context to my current project
name_zh: "PPTX 演示文稿叙事规划"
description_ar: "يُستخدم عند إعداد السرد والمصادر وسياق التصميم لعرض PPTX جديد قابل للتحرير."
description_zh: >-
  在生成可编辑 PPTX 之前准备业务叙事、来源脉络和设计约束，确认受众、决策目标、页数、语言、素材来源和品牌要求，并选定叙事框架。
examples_zh:
  - "帮我为这份新演示文稿确定受众、叙事框架和每页的核心信息"
  - "准备一份面向投资人的 PPT 叙事大纲，用 SCQA 框架梳理来源和结构"
examples_ar:
  - "استخدم سياق عرض PPTX لهذه المهمة"
  - "ساعدني في تطبيق سياق عرض PPTX على مشروعي الحالي"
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
