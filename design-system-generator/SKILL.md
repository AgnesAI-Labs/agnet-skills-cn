---
name: design-system-generator
description: >-
  Create design systems with tokens, components, and documentation. Use when
  building design systems, creating component libraries, or establishing design
  tokens.
author: OneWave-AI
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/OneWave-AI/claude-skills/tree/57e9c62bc97c0e941c79811f2a460bcb109bfa72/design-system-generator
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
tags:
  - design
  - system
  - generator
examples:
  - Use design system generator for this task
  - Help me apply design system generator to my current project
name_zh: 设计系统生成
description_zh: 生成包含设计令牌、基础组件与规范文档的设计系统，助力快速搭建统一组件库。
examples_zh:
  - 使用设计系统生成完成此任务
  - 帮我将设计系统生成应用到当前项目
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
