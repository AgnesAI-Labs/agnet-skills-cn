---
name: prompts-chat
name_ar: "مكتبة prompts.chat"
description: >-
  Browse, search, and self-host a community prompt library with 1000+ curated
  prompts. Use when: finding proven prompts for specific tasks, building a team
  prompt library, learning prompt patterns from community-tested examples.
author: terminal-skills
version: 1.0.0
license: Apache-2.0
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - prompts
  - prompt-library
  - community
  - chat
examples:
  - Use prompts chat for this task
  - Help me apply prompts chat to my current project
name_zh: "Prompts.chat 提示词库"
description_ar: "تصفح وابحث واستضف مكتبة أوامر مجتمعية تضم أكثر من 1000 أمر منتقى. يُستخدم عند: العثور على أوامر مجرّبة لمهام محددة، أو بناء مكتبة أوامر لفريق، أو تعلّم أنماط الأوامر من أمثلة اختبرها المجتمع."
description_zh: >-
  浏览、搜索或自托管 Prompts.chat 社区提示词库，内含 1000 多条按分类整理的精选提示词，也适合为团队搭建私有提示词库。
examples_zh:
  - "从 Prompts.chat 里找几个适合写周报的提示词"
  - "帮我把 Prompts.chat 私有部署到团队内网，建一个自己的提示词库"
examples_ar:
  - "استخدم مكتبة prompts.chat لهذه المهمة"
  - "ساعدني في تطبيق مكتبة prompts.chat على مشروعي الحالي"
---

# Prompts.chat

## Overview

Prompts.chat (formerly Awesome ChatGPT Prompts) is a self-hostable platform with 1000+ community-curated prompts organized by category. Browse online or deploy privately for your team.

## Instructions

### Browse Online

Visit [prompts.chat](https://prompts.chat) to search and copy prompts immediately.

### Self-Host for Teams

```bash
git clone https://github.com/f/prompts.chat.git
cd prompts.chat
docker compose up -d
```

Access at `http://localhost:3000`. Your team gets a private prompt library.

### Search by Category

Prompts are organized into categories:
- **Coding**: Debug code, write tests, refactor, code review, architecture
- **Writing**: Blog posts, emails, copy, social media, documentation
- **Analysis**: Data analysis, research, summarization, comparison
- **Business**: Strategy, marketing plans, sales scripts, financial models
- **Creative**: Brainstorming, storytelling, design briefs

### Use a Prompt

1. Search for your task (e.g., "code review")
2. Copy the prompt template
3. Replace placeholders with your specifics
4. Paste into your AI tool

### Build Team Collections

Create curated collections for your organization:

1. Fork the repository
2. Add prompts to the `prompts/` directory following the format
3. Deploy your fork — team members access shared prompts
4. Version control improvements over time

## Examples

**Example 1: Code review prompt**

Search "code review" → find the "Senior Code Reviewer" prompt:

```
Act as a senior software engineer reviewing a pull request.
Review this code for: bugs, security issues, performance,
readability, and adherence to best practices.
Code: [paste code]
```

**Example 2: Business strategy prompt**

Search "market analysis" → find the "Market Analyst" prompt:

```
Analyze the market opportunity for [product] targeting [audience].
Include: market size, competitors, differentiation opportunities,
pricing strategy, and go-to-market recommendations.
```

## Guidelines

- Test prompts with your specific AI model — some work better with Claude vs GPT
- Customize prompts for your domain (replace generic terms with your industry specifics)
- Contribute back — submit prompts that work well for you to help the community
- For team use, add company-specific context to prompts (coding standards, brand voice)
- Review prompts periodically — AI capabilities change, prompts should evolve
