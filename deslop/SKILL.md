---
name: "deslop"
name_zh: "Deslop"
description: "Remove AI-generated code slop from a branch. Use when cleaning up AI-generated code, removing unnecessary comments, defensive checks, or type casts. Checks diff against main and fixes style inconsistencies."
description_zh: "从分支中删除 AI 生成的代码溢出。在清理 AI 生成的代码、删除不必要的注释、防御性检查或类型转换时使用。检查与 main 的差异并修复样式不一致的问题。"
author: "davila7"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "deslop"
  - "development"
examples:
  - "Use deslop for this task"
  - "Help me apply deslop to my current project"
examples_zh:
  - "使用Deslop处理此任务"
  - "帮助我将Deslop应用到当前项目中"
---

# Remove AI Code Slop

Check the diff against main and remove all AI-generated slop introduced in this branch.

## What to Remove

- Extra comments that a human wouldn't add or are inconsistent with the rest of the file
- Extra defensive checks or try/catch blocks that are abnormal for that area of the codebase (especially if called by trusted/validated codepaths)
- Casts to `any` to get around type issues
- Inline imports in Python (move to top of file with other imports)
- Any other style that is inconsistent with the file

## Process

1. Get the diff against main: `git diff main...HEAD`
2. Review each changed file for slop patterns
3. Remove identified slop while preserving legitimate changes
4. Report a 1-3 sentence summary of what was changed
