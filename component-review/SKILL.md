---
name: "component-review"
name_zh: "《Claude Code》组件审查"
description: "Review a Claude Code component (agent, command, skill, hook, MCP server config or setting) before sharing it or sending it to aitmpl.com. Use when the user asks to check, review or validate a component file or folder."
description_zh: "在分享或提交到 aitmpl.com 之前，审查 Claude Code 组件（agent、command、skill、hook、MCP server 配置或 setting）。适用于用户要求检查、审查或校验组件文件或文件夹时。"
author: "davila7"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "component"
  - "review"
  - "development"
examples:
  - "Use component review for this task"
  - "Help me apply component review to my current project"
examples_zh:
  - "使用组件审查处理此任务"
  - "帮助我将组件审查应用到当前项目中"
---

# Review a Claude Code component

Review the component the user points to. If they name none, ask which file or folder.

1. Identify the type from the path and format:
   - `agents/*.md` or `commands/*.md`: Markdown with YAML frontmatter
   - a folder with `SKILL.md`: a skill
   - JSON with `hooks`: a hook; JSON with `mcpServers`: an MCP server config; other JSON: a setting
2. Read every file of the component. For a skill, read the supporting files too.
3. Go through `references/checklist.md` in order. Each item is a pass, a fail or not applicable.
4. Report:
   - one line with the verdict: ready, ready after fixes, or not ready
   - the failed items, most serious first, each with the file, the line and the fix
   - what the component runs on the user's machine, if anything (commands, scripts, packages)

Do not edit the files unless the user asks for the fixes.
