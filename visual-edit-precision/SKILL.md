---
name: visual-edit-precision
name_ar: "الدقة في التعديل البصري"
description: >-
  Use when making UI/frontend changes guided by visual context, when the user
  selects elements visually, draws annotations, or provides screenshots
  alongside change requests. Also use when editing components where spatial
  context (element identity, DOM references, layout data) supplements text
  instructions.
author: wshobson
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - visual
  - edit
  - precision
examples:
  - Use visual edit precision for this task
  - Help me apply visual edit precision to my current project
name_zh: "视觉上下文精准编辑"
description_ar: "يُستخدم عند إجراء تغييرات على واجهة المستخدم/الواجهة الأمامية بناءً على سياق بصري، أو عندما يختار المستخدم العناصر بصريًا، أو يرسم ملاحظات توضيحية، أو يرفق لقطات شاشة مع طلبات التعديل. يُستخدم أيضًا عند تحرير المكوّنات حيث يكمّل السياق المكاني (هوية العنصر، مراجع DOM، بيانات التخطيط) التعليمات النصية."
description_zh: >-
  当用户通过框选元素、画批注或提供截图提出界面修改需求时，只针对被指出的元素做最小化 CSS 或模板改动，保留其余样式与逻辑，避免过度重构。
examples_zh:
  - "我圈出来的这个按钮颜色太浅了，只改它的样式，别动其他组件"
  - "按这张截图把侧边栏标题字号调小一点，其他布局保持不变"
examples_ar:
  - "استخدم الدقة في التعديل البصري لهذه المهمة"
  - "ساعدني في تطبيق الدقة في التعديل البصري على مشروعي الحالي"
---

# Visual Edit Precision

## Overview

When visual context accompanies a change request (element selections, annotations, screenshots), make targeted, minimal edits. Precision over ambition: change exactly what was indicated, preserve everything else.

## Process

When visual context is provided:

1. **IDENTIFY** - What exact element(s) were indicated? Which component file owns them?
2. **SCOPE** - Change ONLY what was pointed at. Don't refactor surrounding code.
3. **PRESERVE** - Keep existing styles, classes, and behavior. Only modify what was asked.
4. **TARGETED** - Make the minimal CSS/markup change that achieves the visual result.
5. **VERIFY** - Confirm the change renders correctly without side effects.

## Key Principles

### Precision Over Ambition

Visual context gives a SPECIFIC element. Don't:
- Refactor the entire component when only one style was requested
- Change the component's API when only its appearance was pointed at
- Touch logic when only visuals were selected

Do:
- Find the exact file and line for the selected element
- Make the minimal edit that achieves the described visual change
- Preserve all existing behavior, event handlers, accessibility

### Multiple Edits

When multiple visual edits arrive:
- Each targets its own element independently
- Don't wait for one to finish before processing another
- If two edits conflict (same element, different requests), handle the most recent

## Common Mistakes

- Rewriting an entire component when the user pointed at one button
- Changing global config when only one element's color needs adjusting
- Breaking responsive behavior by adding fixed widths to match a selection
- Ignoring specificity (user indicated ONE card, agent changed ALL cards)
- Removing accessibility attributes (aria-*, role, tabindex) during visual edits
