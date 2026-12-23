---
name: design-system-generator
name_ar: "مولّد نظام التصميم"
description: >-
  Create design systems with tokens, components, and documentation. Use when
  building design systems, creating component libraries, or establishing design
  tokens.
author: OneWave-AI
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - design
  - system
  - generator
examples:
  - Use design system generator for this task
  - Help me apply design system generator to my current project
name_zh: "设计系统生成器"
description_ar: "أنشئ أنظمة تصميم برموز ومكوّنات وتوثيق. استخدمها عند بناء أنظمة التصميم، أو إنشاء مكتبات مكوّنات، أو تأسيس رموز التصميم."
description_zh: >-
  生成以 design token 驱动的设计系统，包括颜色、字体、间距、阴影等 token 文件、基础组件实现、构建配置和配套文档。
examples_zh:
  - "帮我为新项目搭一套设计系统，先生成 token 和 Button、Input、Card 组件。"
  - "根据我们的品牌色生成 tokens 目录和对应的 Tailwind 配置。"
examples_ar:
  - "استخدم مولّد نظام التصميم لهذه المهمة"
  - "ساعدني في تطبيق مولّد نظام التصميم على مشروعي الحالي"
---

# Design System Generator

Generate a token-driven design system: tokens, base components, build config, and documentation.

## Contents

- `references/design-tokens.md` — color, typography, spacing, shadow, and radius token files plus CSS variable setup.
- `references/components.md` — Button, Input, Card implementations and the component barrel index.
- `references/config-and-utilities.md` — Tailwind config and the `cn` class-merge helper.

## Workflow

1. Define design tokens. Create `tokens/` with colors, typography, spacing, and effects (shadows, radii) per `references/design-tokens.md`. Replace the reference values with the project brand palette.
2. Add CSS variables. Set up `:root` and `.dark` custom properties in `globals.css` using the variable block in `references/design-tokens.md`.
3. Wire the build. Add the `cn` helper and extend the Tailwind theme from the token files following `references/config-and-utilities.md`.
4. Build base components. Implement Button, Input, and Card from `references/components.md`, then extend the set as the product requires.
5. Export a barrel. Re-export every shipped component from `components/ui/index.ts` (see `references/components.md`).
6. Document usage and variants. For each component, note its variants, sizes, props, and accessibility behavior so consumers apply it consistently.
