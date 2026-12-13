---
name: pptx-quality-gates
description: >-
  Use when validating or repairing an editable PPTX deck for geometry,
  accessibility, native editability, source lineage, and OOXML package
  integrity.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/pptx-deck-creation/skills/pptx-quality-gates
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
tags:
  - pptx
  - quality
  - gates
examples:
  - Use pptx quality gates for this task
  - Help me apply pptx quality gates to my current project
name_zh: PPTX 质量门禁
description_zh: 校验与修复可编辑 PPTX 文稿的版面几何、无障碍性、原生可编辑性及 OOXML 包完整性。
examples_zh:
  - 在当前任务中使用 PPTX 质量门禁
  - 帮我将 PPTX 质量门禁应用到当前项目中
---

# PPTX Quality Gates

Use this skill before delivering a generated PPTX. Treat deterministic failures as repair work, not exceptions.

## Workflow

1. Confirm the spec, builder, PPTX, source manifest, and audit paths.
2. Apply `references/audit-checklist.md` to the coordinate contract before building.
3. Reopen the PPTX and compare slide count, actual bounds, hidden slides, and requested geometry with the layout tree.
4. For production decks, run `pptx-reference-deck-analysis/scripts/validate_package.py` and save the JSON report.
5. Check document language, slide titles, meaningful-image alt text, reading order, table headers, and source references.
6. When a compatible renderer is already available, inspect previews for clipping, font fallback, contrast, crop, and hierarchy. Do not add a renderer dependency.
7. Repair the spec or task-local builder, rebuild, and rerun the same checks.

## Required artifacts

Keep the spec, PPTX, build record, geometry audit, accessibility audit, package report, and source manifest together. Report any documented exception with slide ID, object ID, owner, reason, and review date.

## Pass criteria

Zero content collisions, text overflows, unsafe content bounds, invalid positive geometry, and package-integrity errors. Meaningful slide content must remain native editable objects; images support rather than replace it.

See `references/audit-checklist.md` for the complete checklist.
