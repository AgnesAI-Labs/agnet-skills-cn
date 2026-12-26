---
name: "intended-vs-implemented"
name_zh: "有意的 VS Implemented"
description: "Moved to phuryn/product-engineering, where it is maintained in the ai-shipping plugin; this copy says where it went and how to install it. Use when asked to find where the code does something other than its docs say."
description_zh: "移至 phuryn/product-engineering，在 ai-shipping 插件中维护；该副本说明了它的去向以及如何安装它。当被要求查找代码在何处执行除文档所述之外的操作时使用。"
author: "phuryn"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "intended"
  - "vs"
  - "implemented"
  - "development"
examples:
  - "Use intended vs implemented for this task"
  - "Help me apply intended vs implemented to my current project"
examples_zh:
  - "使用有意的 VS Implemented处理此任务"
  - "帮助我将有意的 VS Implemented应用到当前项目中"
---

# Intended vs Implemented has moved

`intended-vs-implemented` is maintained in [phuryn/product-engineering](https://github.com/phuryn/product-engineering/tree/main/ai-shipping/skills/intended-vs-implemented), in its `ai-shipping` plugin, with the rest of the AI Shipping Kit. This skill stays in pm-skills only so an agent that loads it knows where it went.

- **`ai-shipping:intended-vs-implemented` is installed:** use it, not this copy.
- **It isn't:** tell the user that `intended-vs-implemented` moved and how to install it, then help with the task as you would without it:

  ```bash
  claude plugin marketplace add phuryn/product-engineering
  claude plugin install ai-shipping@product-engineering
  ```

  Other agents: [the repository's README](https://github.com/phuryn/product-engineering#install). Once it's installed, turn off `pm-ai-shipping` here, so this copy no longer loads beside it.
