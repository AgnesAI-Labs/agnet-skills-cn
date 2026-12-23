---
name: gemini
name_ar: "مساعد Gemini"
name_zh: "Gemini CLI"
description_ar: "مطالبات Gemini CLI لمرة واحدة، والملخصات، والتوليد، والمهارات، والخطافات، وMCP، أو توجيه Gemma."
description: Gemini CLI one-shot prompts, summaries, generation, skills, hooks, MCP, or Gemma routing.
description_zh: "Gemini CLI 的无头一次性调用：一次性提示、摘要、生成、skills、hooks、MCP 与 Gemma 模型路由。需要命令行调用 Gemini 时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Ask Gemini this question headlessly"
  - "Summarize this file with Gemini CLI"
examples_zh:
  - "用 Gemini 无头模式回答这个问题"
  - "让 Gemini CLI 总结一下这个文件"
examples_ar:
  - "اسأل Gemini هذا السؤال بلا واجهة"
  - "لخّص هذا الملف باستخدام Gemini CLI"
author: OpenClaw
version: 1.0.0
tags:
  - gemini
  - development
  - openclaw
license: MIT
---

# Gemini CLI

Use Gemini in headless one-shot mode. Positional text starts interactive mode; use `-p/--prompt`.

Quick start

- `gemini -p "Answer this question..."`
- `gemini -m <model> -p "Prompt..."`
- `gemini -p "Return JSON" --output-format json`
- stdin appends to `-p`: `cat notes.md | gemini -p "Summarize"`

Extensions

- List: `gemini --list-extensions`
- Manage: `gemini extensions <command>`
- Skills: `gemini skills <command>`
- Hooks: `gemini hooks <command>`
- MCP: `gemini mcp <command>`

Notes

- If auth is required, run `gemini` once interactively and follow the login flow.
