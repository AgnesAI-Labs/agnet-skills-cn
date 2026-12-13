---
name: content-creator
description: >-
  Use when someone asks for 'content creator' by name. Deprecated alias: hands
  writing to content-production and planning to content-strategy.
author: Alireza Rezvani
version: 2.0.0
license: MIT
source_url: >-
  https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/content-creator
category: content
category_name: Content Creation
category_name_zh: 内容创作
tags:
  - content
  - creator
examples:
  - Use content creator for this task
  - Help me apply content creator to my current project
name_zh: 内容创作旧别名
description_zh: >-
  「content creator」的兼容别名，已将实际写作与内容规划分别交由 content-production 与 content-strategy
  处理。
examples_zh:
  - 使用内容创作旧别名处理此任务
  - 帮我将内容创作旧别名应用到当前项目中
---

# Content Creator → Redirected

> **This skill has been split into two specialist skills.** Use the one that matches your intent:

| You want to... | Use this instead |
|----------------|-----------------|
| **Write** a blog post, article, or guide | [content-production](../content-production/) |
| **Plan** what content to create, topic clusters, calendar | [content-strategy](../content-strategy/) |
| **Analyze brand voice** | [content-production](../content-production/) (includes `brand_voice_analyzer.py`) |
| **Optimize SEO** for existing content | [content-production](../content-production/) (includes `seo_optimizer.py`) |
| **Create social media content** | [social-content](../social-content/) |

## Why the Change

The original `content-creator` tried to do everything: planning, writing, SEO, social, brand voice. That made it a jack of all trades. The specialist skills do each job better:

- **content-production** — Full pipeline: research → brief → draft → optimize → publish. Includes all Python tools from the original content-creator.
- **content-strategy** — Strategic planning: topic clusters, keyword research, content calendars, prioritization frameworks.

## Proactive Triggers

- **User asks "content creator"** → Route to content-production (most likely intent is writing).
- **User asks "content plan" or "what should I write"** → Route to content-strategy.

## Output Artifacts

| When you ask for... | Routed to... |
|---------------------|-------------|
| "Write a blog post" | content-production |
| "Content calendar" | content-strategy |
| "Brand voice analysis" | content-production (`brand_voice_analyzer.py`) |
| "SEO optimization" | content-production (`seo_optimizer.py`) |

## Communication

This is a redirect skill. Route the user to the correct specialist — don't attempt to handle the request here.

## Related Skills

- **content-production**: Full content execution pipeline (successor).
- **content-strategy**: Content planning and topic selection (successor).
- **content-humanizer**: Post-processing AI content to sound authentic.
- **marketing-context**: Foundation context that both successors read.

## More in this skill

Load these only when the task needs them.

- [references/analytics_guide.md](references/analytics_guide.md) — Content Analytics & Performance Metrics
- [references/brand_guidelines.md](references/brand_guidelines.md) — Brand Voice & Style Guidelines
- [references/content_frameworks.md](references/content_frameworks.md) — Content Creation Frameworks & Templates
- [references/social_media_optimization.md](references/social_media_optimization.md) — Social Media Optimization Guide
