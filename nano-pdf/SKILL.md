---
name: nano-pdf
name_zh: "nano-pdf 编辑"
description: Edit PDFs with natural-language instructions using the nano-pdf CLI.
description_zh: "用 nano-pdf CLI 以自然语言指令编辑 PDF 的指定页面。要用自然语言改 PDF 时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Edit page 3 of this PDF by instruction"
  - "Redact this paragraph in the PDF"
examples_zh:
  - "按指令编辑这份 PDF 的第 3 页"
  - "把 PDF 里这段话遮掉"
author: OpenClaw
version: 1.0.0
tags:
  - nano
  - pdf
  - development
  - openclaw
source_url: "https://github.com/openclaw/openclaw/tree/1ffe80364b43173ea063d06a6c01a797251c15f9/skills/nano-pdf"
license: MIT
---

# nano-pdf

Use `nano-pdf` to apply edits to a specific page in a PDF using a natural-language instruction.

## Quick start

```bash
nano-pdf edit deck.pdf 1 "Change the title to 'Q3 Results' and fix the typo in the subtitle"
```

Notes:

- Confirm the installed tool’s page numbering before editing. If it is unclear, test on a disposable copy, inspect the affected page, and restart from the original rather than editing the wrong-page result.
- Always sanity-check the output PDF before sending it out.
