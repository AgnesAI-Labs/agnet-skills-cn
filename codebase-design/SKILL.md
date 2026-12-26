---
name: "codebase-design"
name_zh: "代码库设计"
description: "Use when codebase-wide design or refactoring needs a cut-first decision before adding structure. Not for classifying supplied wrappers in chat (use tasty-abstraction), module interfaces or dependency ports (use architect), or directory layout moves (use organize-directories)."
description_zh: "适用于代码库级设计或重构在新增结构前需要先做删减决策时。不适用于在对话中分类既有 wrapper（用 tasty-abstraction）、模块接口或依赖端口（用 architect）或目录布局调整（用 organize-directories）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "codebase"
  - "design"
  - "creative"
examples:
  - "Use codebase design for this task"
  - "Help me apply codebase design to my current project"
examples_zh:
  - "使用代码库设计处理此任务"
  - "帮助我将代码库设计应用到当前项目中"
---

# Codebase design

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Start by removing needless structure. Keep four jobs distinct: this skill handles codebase-wide design and refactoring; `tasty-abstraction` classifies supplied wrappers in chat as `useful`, `bad`, `busy`, or `unclassified` without editing files; `architect` covers module interfaces, seams, dependency ports, and testability; `organize-directories` handles directory layout and moves that preserve history.

## Four checks

1. Before adding structure, show why no file, helper, flag, or branch can be removed or folded into the general case.
2. Compare callers with and without the abstraction. Allow at most one shallow layer that hides a decision likely to change. Reject stacked wrappers, forwarding barrels, and single-implementation ports.
3. Keep calls searchable through static call graphs, direct imports, and domain names. Forbid catch-all `utils`, `helpers`, `manager`, and `core` directories.
4. Stop when 1 to 3 plain files meet the contract.

Run in the parent. Do not start another worker for this skill.
