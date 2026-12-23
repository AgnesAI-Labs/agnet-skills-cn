---
name: canvas
name_ar: "Canvas"
name_zh: "挂件面板"
description_ar: "عرض مستندات الأدوات المستضافة على لوحة macOS متصلة والتحكم في ظهور اللوحة أو التنقل."
description: Present hosted widget documents on a connected macOS panel and control panel visibility or navigation.
description_zh: "把托管的 widget 文档展示在已连接的 macOS 面板上，控制面板的可见性与导航。需要在 Mac 面板上展示可视化挂件时使用。"
category: creative
category_name: "Design & Creative"
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
examples:
  - "Show this widget on the Mac panel"
  - "Hide the canvas panel"
examples_zh:
  - "把这个挂件展示到 Mac 面板上"
  - "把画布面板收起来"
examples_ar:
  - "اعرض هذه الأداة على لوحة Mac"
  - "أخفِ لوحة canvas"
author: OpenClaw
version: 1.0.0
tags:
  - canvas
  - creative
  - openclaw
license: MIT
---

# Widget panel

Use `show_widget` with `presentation.target: "node_panel"` to create a hosted widget document and present it on an eligible connected Mac. This is the normal agent path.

The Canvas tool is limited to direct panel control:

- `present`: show the panel, optionally with a hosted document path or local app scheme.
- `hide`: hide the panel.
- `navigate`: navigate the visible panel to a hosted document path or local app scheme.

Do not invent local file paths or arbitrary external URLs. Use HTML widgets with `show_widget`; hosted documents use the capability-scoped `/__openclaw__/canvas/documents/...` route it returns.

If `plugins.entries.canvas.config.host.enabled` is `false`, hosted widget documents and node-panel presentation are disabled together.
