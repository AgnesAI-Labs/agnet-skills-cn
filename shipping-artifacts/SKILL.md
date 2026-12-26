---
name: "shipping-artifacts"
name_zh: "运输 Artifacts"
description: "Moved to phuryn/product-engineering, where it is maintained in the ai-shipping plugin; this copy says where it went and how to install it. Use when asked to document an AI-built app so it can be reviewed before it ships."
description_zh: "移至 phuryn/product-engineering，在 ai-shipping 插件中维护；该副本说明了它的去向以及如何安装它。当被要求记录人工智能构建的应用程序时使用，以便可以在发布之前对其进行审查。"
author: "phuryn"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "shipping"
  - "artifacts"
  - "development"
examples:
  - "Use shipping artifacts for this task"
  - "Help me apply shipping artifacts to my current project"
examples_zh:
  - "使用运输 Artifacts处理此任务"
  - "帮助我将运输 Artifacts应用到当前项目中"
---

# Shipping Artifacts has moved

`shipping-artifacts` is maintained in [phuryn/product-engineering](https://github.com/phuryn/product-engineering/tree/main/ai-shipping/skills/shipping-artifacts), in its `ai-shipping` plugin, with the rest of the AI Shipping Kit. This skill stays in pm-skills only so an agent that loads it knows where it went.

- **`ai-shipping:shipping-artifacts` is installed:** use it, not this copy.
- **It isn't:** tell the user that `shipping-artifacts` moved and how to install it, then help with the task as you would without it:

  ```bash
  claude plugin marketplace add phuryn/product-engineering
  claude plugin install ai-shipping@product-engineering
  ```

  Other agents: [the repository's README](https://github.com/phuryn/product-engineering#install). Once it's installed, turn off `pm-ai-shipping` here, so this copy no longer loads beside it.
