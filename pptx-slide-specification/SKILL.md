---
name: pptx-slide-specification
name_ar: "مواصفات شرائح PPTX"
description: >-
  Use when authoring or repairing a coordinate-explicit JSON specification for
  an editable PPTX deck.
author: wshobson
version: 1.0.0
license: MIT
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
tags:
  - pptx
  - slide
  - specification
examples:
  - Use pptx slide specification for this task
  - Help me apply pptx slide specification to my current project
name_zh: "PPTX 幻灯片坐标规范"
description_ar: "يُستخدم عند تأليف أو إصلاح مواصفة JSON صريحة الإحداثيات لعرض PPTX قابل للتحرير."
description_zh: >-
  编写或修复可编辑 PPTX 演示文稿的坐标显式 JSON 规范，直接在 layout_tree 中定义每页的稳定 ID、以信息为核心的标题、无障碍阅读顺序、分组对象和最终坐标。
examples_zh:
  - "帮我写一份幻灯片 JSON 规范，明确每页的布局树和元素坐标"
  - "修复这个 PPTX 规范文件，补全缺失的阅读顺序和分组定义"
examples_ar:
  - "استخدم مواصفات شرائح PPTX لهذه المهمة"
  - "ساعدني في تطبيق مواصفات شرائح PPTX على مشروعي الحالي"
---

# PPTX Slide Specification

Author final coordinates directly in `layout_tree`. No renderer may decide placement, shrink text, or infer layout after the audit.

## Required contract

- The root JSON contains `summary` and `slides`.
- Every slide has a stable `id`, a message-led `title`, an accessibility reading order, and a complete `layout_tree`.
- A layout tree declares slide size, root group, id-keyed groups and objects, final inch bboxes, styles, z-indexes, and classifications.
- Every meaningful object has `id`, `kind`, `role`, `classification`, `content`, `style`, `bbox`, and `z_index`.
- Production `summary` contains an explicit `layout_policy` (safe margin, content bottom, footer top, minimum gap) and accessibility metadata.

## Authoring rules

1. Use stable readable IDs, absolute groups, and positive inch dimensions.
2. Keep normal content inside the safe margin and above the footer rail. Only background `layout_design` objects may be full bleed.
3. Use native `text`, `shape`, `line`, `table`, and `image` objects. Recreate labels and values from any supporting visual as native objects.
4. Give meaningful images alt text. Record `source_ref` for sourced claims.
5. Keep content text at 9 pt or greater; shorten, resize, or split dense content before reducing type.
6. Use shared grids, consistent gaps, explicit color, explicit font size, and an intentional z-order.

## Build contract

A task-local builder starts from a blank slide layout and maps all bboxes with `Inches(...)`. Explicitly set wrapping, disabled auto-size, text insets, anchors, alignment, fonts, colors, line settings, image aspect ratio, and hidden-slide state. Reject zero or negative geometry before adding an object.

See `references/layout-contract.md` for the compact schema and repair guidance.
