---
name: ai-ready
name_ar: "تهيئة المستودع للذكاء الاصطناعي"
name_zh: "仓库 AI 就绪化"
description_ar: "يجعل أي مستودع جاهزًا للذكاء الاصطناعي — يحلل قاعدة شيفرتك ويولّد AGENTS.md وcopilot-instructions.md وسير عمل CI وقوالب القضايا والمزيد. يستخرج أنماط مراجعة PR وينشئ ملفات مخصصة لمكدسك. استخدم هذه المهارة عندما يطلب المستخدم «make this repo ai-ready» أو «set up AI config» أو «prepare this repo for AI contributions»."
description: "Make any repo AI-ready — analyzes your codebase and generates AGENTS.md, copilot-instructions.md, CI workflows, issue templates, and more. Mines your PR review patterns and creates files customized to your stack. USE THIS SKILL when the user asks to \"make this repo ai-ready\", \"set up AI config\", or \"prepare this repo for AI contributions\"."
description_zh: "分析代码库并生成 AGENTS.md、copilot-instructions.md、CI 工作流、issue 模板等，让仓库做好接收 AI 贡献的准备，还会挖掘 PR 评审模式定制输出。当被要求把仓库变成 AI 友好时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Make this repo ai-ready"
  - "Set up AI config for this project"
examples_zh:
  - "把这个仓库变成 AI 就绪"
  - "给这个项目配置 AI 协作文件"
examples_ar:
  - "اجعل هذا المستودع جاهزًا للذكاء الاصطناعي"
  - "أعدّ إعدادات الذكاء الاصطناعي لهذا المشروع"
author: GitHub
version: 1.0.0
tags:
  - ai
  - ready
  - development
  - github
license: MIT
---

# AI Ready

This skill helps the user install the latest [ai-ready](https://github.com/johnpapa/ai-ready) skill by [John Papa](https://github.com/johnpapa).

*Why?*: The full ai-ready skill is ~600 lines of detailed instructions that evolve frequently. This wrapper keeps it discoverable here while the source of truth stays in [johnpapa/ai-ready](https://github.com/johnpapa/ai-ready) — always up to date.

## Steps

1. Tell the user to add the skill by running this command inside Copilot CLI:

   ```
   /skills add johnpapa/ai-ready
   ```

   This downloads the latest version of the skill to their personal skills directory. Re-running the command updates to the latest version.

2. Remind the user to review the skill before loading it. They can inspect it with:
   ```bash
   head -20 ~/.copilot/skills/ai-ready/SKILL.md
   ```
3. After the user confirms they've reviewed and installed it, tell them to reload skills with `/skills reload` and then say `make this repo ai-ready`.
4. Do **not** run the command on the user's behalf. The user must run it themselves.
