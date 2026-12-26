---
name: "paper-poster"
name_zh: "论文海报（已弃用）"
description: "DEPRECATED — superseded by /paper-poster-html. Kept only as a redirect for muscle memory; do not use for new posters."
description_zh: "已弃用——由 /paper-poster-html 取代。仅为肌肉记忆保留的重定向，请勿用于新海报。"
author: "wanshuiyin"
version: "1.0.0"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "paper"
  - "poster"
  - "creative"
examples:
  - "Use paper poster for this task"
  - "Help me apply paper poster to my current project"
examples_zh:
  - "使用论文海报处理此任务"
  - "帮助我将论文海报应用到当前项目中"
---

# Paper Poster (DEPRECATED → /paper-poster-html)

This skill is retired. The LaTeX/tcbposter pipeline it described produced posters with
unbounded color palettes, no real paper figures, and no print-canvas verification, and
has been replaced by the measurement-gated HTML/CSS pipeline.

**Immediately proceed with `/paper-poster-html`**, passing through all of the user's
arguments unchanged. Do not attempt the legacy LaTeX flow.

The full legacy implementation remains available in git history
(`git log -- skills/paper-poster/SKILL.md`) if a venue ever mandates LaTeX poster
source — none is known to.
