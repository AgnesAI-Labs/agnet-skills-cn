---
name: "designs"
name_zh: "设计选项生成"
description: "Show 4 better, new design options as separate real image renders of the actual app UI. Use for \"designs\" or when the user asks for new design ideas."
description_zh: "用彼此独立的真实图片渲染，展示 4 个更好的全新设计方案（对应真实应用 UI）。适用于 “designs” 或用户索要新的设计创意时。"
author: "davidondrej"
version: "1.0.0"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "designs"
  - "creative"
examples:
  - "Use designs for this task"
  - "Help me apply designs to my current project"
examples_zh:
  - "使用设计处理此任务"
  - "帮助我将设计应用到当前项目中"
---

Give me 4 better, new designs of what this could look like.
Each one is a separate real image render.

## Always the actual app UI

- Render the app's own components.
- Use its real icons, fonts, colors, and spacing.
- Never draw a mockup from scratch.
- Never invent icons or UI elements the app doesn't have.
- Change only what the design is about.
- The rest of the page looks exactly like the app today.
- Show the whole page, in 16:9.

## If unsure, look first

- Unsure how a page looks? Take a screenshot of that page in the real app before designing.
- Check every render against it.
- A render that doesn't look like the same app is not ready to show.

## How

- If the project has a skill for rendering the real app, follow it. In Cloudroom that is `ui-change-preview`.
- Otherwise run the app or its component stories, and screenshot the real page.
- Revert temporary code when done.
- Clean screenshots only: no red boxes, numbers, or notes on the images.
