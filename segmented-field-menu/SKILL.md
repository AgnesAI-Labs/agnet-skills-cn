---
name: "segmented-field-menu"
name_zh: "分段字段菜单"
description: "Create an inset upper-right navigation dock with compact icon-and-label segments, a pale selected segment and a matching footer dock for an editorial landing page."
description_zh: "为编辑风格落地页创建内嵌于右上角的导航停靠栏，包含紧凑的图标与文字分段、浅色选中分段，以及配套的底部停靠栏。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "segmented"
  - "field"
  - "menu"
  - "development"
examples:
  - "Use segmented field menu for this task"
  - "Help me apply segmented field menu to my current project"
examples_zh:
  - "使用分段的领域菜单处理此任务"
  - "帮助我将分段的领域菜单应用到当前项目中"
---

# Segmented Field Menu

Put a nav landmark on the same content inset as the wordmark. Use a softly raised, dark housing with 3–4px inner padding. Give segments a shared height, small radius and restrained gap. Use one icon family such as Solar Duotone. When selected, reverse the ink onto a pale ivory plate. Reserve hover for a smaller change.

Use ordinary fragment anchors for destinations. Use a real button for actions such as opening a reader. Determine the current section against a stable reading line, rather than from whichever observer callback ran last. Keep a single aria-current="location" inside each dock. Preserve the browser's hash and Back behavior, and ensure focus lands at a useful destination when the link is activated.

On narrow screens shorten the visible labels or show the icons alone. Give each icon-only control an accessible name, a reliable touch target and a visible focus ring. Mark decorative SVGs aria-hidden. Reuse the same housing and ink tokens for the footer, even when its labels differ.

Try the last link, return to the first, then use browser Back. Check the selected and hovered states together, long translations and keyboard order at 320px.

Open [the interactive study](demo/index.html) to inspect the technique.
