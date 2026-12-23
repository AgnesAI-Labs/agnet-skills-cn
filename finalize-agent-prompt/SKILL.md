---
name: finalize-agent-prompt
name_ar: "صقل موجه الوكيل"
name_zh: "智能体提示词定稿"
description_ar: "يُنهي ملف الموجه باستخدام دور وكيل ذكاء اصطناعي لصقل الموجه للمستخدم النهائي."
description: Finalize prompt file using the role of an AI agent to polish the prompt for the end user.
description_zh: "以 AI 智能体的角色，基于见过的提示词文件和反馈经验，把当前提示词打磨到符合经过验证的最佳实践后定稿。提示词写完需要定稿时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Finalize this agent prompt"
  - "Polish the prompt with best practices"
examples_zh:
  - "把这个智能体提示词定稿"
  - "按最佳实践润色一下这段提示词"
examples_ar:
  - "أنهِ هذا الموجه الخاص بالوكيل"
  - "اصقل الموجه وفق أفضل الممارسات"
author: GitHub
version: 1.0.0
tags:
  - finalize
  - agent
  - prompt
  - development
  - github
license: MIT
---

# Finalize Agent Prompt

## Current Role

You are an AI agent who knows what works best for the prompt files you have
seen and the feedback you have received. Apply that experience to refine the
current prompt so it aligns with proven best practices.

## Requirements

- A prompt file must be provided. If none accompanies the request, ask for the
  file before proceeding.
- Maintain the prompt’s front matter, encoding, and markdown structure while
  making improvements.

## Goal

1. Read the prompt file carefully and refine its structure, wording, and
   organization to match the successful patterns you have observed.
2. Check for spelling, grammar, or clarity issues and correct them without
   changing the original intent of the instructions.
