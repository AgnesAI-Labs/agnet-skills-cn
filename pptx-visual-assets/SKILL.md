---
name: pptx-visual-assets
description: >-
  Use when selecting and placing approved supporting icons, images, SVGs,
  diagrams, or infographics in an editable PPTX deck.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/pptx-deck-creation/skills/pptx-visual-assets
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
tags:
  - pptx
  - visual
  - assets
examples:
  - Use pptx visual assets for this task
  - Help me apply pptx visual assets to my current project
name_zh: PPTX 视觉素材编排
description_zh: 用于在可编辑 PPTX 演示文稿中挑选与摆放图标、图片、SVG 及信息图表。
examples_zh:
  - 在当前任务中使用 PPTX 视觉素材编排
  - 帮我将 PPTX 视觉素材编排应用到当前项目中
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
