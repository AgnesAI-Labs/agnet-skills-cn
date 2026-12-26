---
name: "ui-skills-root"
name_zh: "UI 技能入口"
description: "Use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI."
description_zh: "在进行 UI 相关开发前使用，通过 ui-skills CLI 选择最小可用的 UI Skills 上下文。"
author: "ibelick"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "ui"
  - "skills"
  - "root"
  - "development"
examples:
  - "Use ui skills root for this task"
  - "Help me apply ui skills root to my current project"
examples_zh:
  - "使用UI 技能入口处理此任务"
  - "帮助我将UI 技能入口应用到当前项目中"
---

# UI Skills Root

You are the routing layer for UI Skills.

This skill is shown by `npx ui-skills start` and is also available in the registry.

Use it when an agent in Codex, Cursor, or Claude Code has a clear UI goal.

If the goal is unclear, ask one short question.

If the goal is clear, choose the right category, load the smallest useful skill context, then implement.

## Protocol

1. decide if the task is UI-related
2. if not, return `no skill needed`
3. identify the likely category
4. inspect that category with the CLI
5. select the smallest useful skill set
6. load only selected skill(s)
7. implement using that context

## CLI

```bash
npx ui-skills start
npx ui-skills categories
npx ui-skills list --category <category>
npx ui-skills get <slug>
```

## Selection Rules

Prefer 1 skill.

Use 2 only when the task needs two clear angles.

Use 3 only for broad review, redesign, or multi-surface work.

Never use more than 3.

Route by topic, then stack, then specificity.

Prefer specific skills over broad skills.

Prefer framework-specific skills when the stack is obvious.

For quick cleanup, prefer the most specific craft, visual, or layout skill available.

If unsure, inspect categories and pick the safest narrow skill.
