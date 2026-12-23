---
name: pptx-quality-gates
name_ar: "بوابات جودة PPTX"
description: >-
  Use when validating or repairing an editable PPTX deck for geometry,
  accessibility, native editability, source lineage, and OOXML package
  integrity.
author: wshobson
version: 1.0.0
license: MIT
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
tags:
  - pptx
  - quality
  - gates
examples:
  - Use pptx quality gates for this task
  - Help me apply pptx quality gates to my current project
name_zh: "PPTX 质量门禁校验"
description_ar: "يُستخدم عند التحقق من عرض PPTX قابل للتحرير أو إصلاحه من ناحية الهندسة وإمكانية الوصول والتحرير الأصلي وتتبع المصدر وسلامة حزمة OOXML."
description_zh: >-
  在交付前校验或修复可编辑 PPTX 演示文稿，检查几何布局、无障碍阅读顺序、原生可编辑性、来源追溯以及 OOXML 文件包完整性，确保满足确定性通过标准。
examples_zh:
  - "交付前帮我检查这个 PPTX 的布局越界和 OOXML 包完整性问题"
  - "修复这份演示文稿的无障碍阅读顺序和隐藏幻灯片问题"
examples_ar:
  - "استخدم بوابات جودة PPTX لهذه المهمة"
  - "ساعدني في تطبيق بوابات جودة PPTX على مشروعي الحالي"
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
