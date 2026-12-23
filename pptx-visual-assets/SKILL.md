---
name: pptx-visual-assets
name_ar: "الأصول البصرية لـ PPTX"
description: >-
  Use when selecting and placing approved supporting icons, images, SVGs,
  diagrams, or infographics in an editable PPTX deck.
author: wshobson
version: 1.0.0
license: MIT
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
tags:
  - pptx
  - visual
  - assets
examples:
  - Use pptx visual assets for this task
  - Help me apply pptx visual assets to my current project
name_zh: "PPTX 视觉素材编排"
description_ar: "يُستخدم عند اختيار ووضع أيقونات وصور وملفات SVG ومخططات وإنفوجرافيك داعمة ومعتمدة في عرض PPTX قابل للتحرير."
description_zh: >-
  在可编辑 PPTX 演示文稿中挑选并放置已获授权的图标、图片、SVG、示意图和信息图，确认素材来源、使用权限和替代文本，确保视觉素材辅助信息传达而非替代可编辑内容。
examples_zh:
  - "帮我把这些已授权的产品截图和图标放进 PPTX 的对应页面"
  - "给这页幻灯片挑选合适的示意图，并补上简洁的替代文本"
examples_ar:
  - "استخدم الأصول البصرية لـ PPTX لهذه المهمة"
  - "ساعدني في تطبيق الأصول البصرية لـ PPTX على مشروعي الحالي"
---

# PPTX Visual Assets

Use visual assets to support a slide's message, never to flatten or replace editable content.

## Workflow

1. Select the asset type only when it improves comprehension: icon, image, SVG, diagram, or infographic.
2. Confirm the local asset path, source, usage rights, and concise alt text before placement.
3. Add the asset with a final inch bbox, deliberate z-index, and `content` or `layout_design` classification.
4. Preserve aspect ratio and check that no asset covers readable text or leaves essential information locked in an image.

## Rules

- Use simple, legible icons alongside text labels.
- Place captions beside images rather than over them.
- Use true SVG sources only when they are clean vectors; never wrap a raster image in SVG and call it editable.
- Recreate essential labels, legends, values, and process steps with native PowerPoint objects.
- If rights, provenance, or a suitable asset are unavailable, omit the asset and report the gap. Never add a placeholder as a finished visual.
- Record provider or source details in the source manifest. Never request secrets in chat.

See `references/asset-guidance.md` for licensing, placement, and SVG constraints.
