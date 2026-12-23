---
name: podcast-content-suite
name_ar: "حزمة محتوى البودكاست"
description: >-
  Transform podcast transcripts into comprehensive content marketing suites
  including blog posts, social media content, newsletters, SEO-optimized
  articles, and timestamps. Use when user provides podcast transcripts or wants
  to repurpose podcast content.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - podcast
  - content
  - suite
examples:
  - Use podcast content suite for this task
  - Help me apply podcast content suite to my current project
name_zh: "播客内容营销套件"
description_ar: "تحويل نصوص البودكاست إلى حزم تسويق محتوى شاملة تشمل منشورات المدونات ومحتوى وسائل التواصل والنشرات الإخبارية ومقالات محسّنة لمحركات البحث والطوابع الزمنية. يُستخدم عندما يقدم المستخدم نصوص بودكاست أو يرغب في إعادة استخدام محتوى بودكاست."
description_zh: >-
  把播客文字稿转化为整套内容营销素材，包括 SEO 优化博客文章、社交媒体文案、新闻通讯、节目笔记、音频片段和时间戳，适合一期节目多渠道分发。
examples_zh:
  - "这是我这期播客的逐字稿，帮我整理成一篇 SEO 博客加三条推特文案"
  - "根据这期访谈生成节目笔记、Newsletter 和带时间戳的要点摘要"
examples_ar:
  - "استخدم حزمة محتوى البودكاست لهذه المهمة"
  - "ساعدني في تطبيق حزمة محتوى البودكاست على مشروعي الحالي"
---

# Podcast to Content Suite

Convert a podcast episode into a complete content marketing ecosystem: blog post, social posts, newsletter, show notes, audiograms, and SEO elements.

## Contents
- `references/component-specs.md` — per-asset requirements, best practices, and examples
- `references/output-template.md` — full assembled output format with placeholders

## When to Use

Activate when the user provides a podcast transcript, asks to repurpose a podcast, wants content from audio, mentions podcast marketing or distribution, or needs blog posts, social content, or show notes from an episode.

## Workflow

1. Analyze the transcript: identify the main topic, subtopics, 5-7 key insights, memorable quotes, statistics, guest credentials, target audience, actionable advice, and timestamps. See `references/component-specs.md` section 1.
2. Write the SEO-optimized blog post (1200-2000 words, H1 with keyword, meta description, H2/H3 structure, quotes, CTA). See section 2.
3. Generate social media content for Twitter/X, LinkedIn, Instagram, and Facebook. See section 3.
4. Compose the email newsletter (subject line variations, preview text, mobile-friendly body). See section 4.
5. Build show notes (summary, guest bio, timestamps, resources, quotes, subscribe links). See section 5.
6. Script 3-5 audiogram clips (30-60s each) with timestamps and on-screen text. See section 6.
7. Extract SEO elements (primary/secondary keywords, meta tags, schema markup, internal links). See section 7.
8. Assemble everything using the structure in `references/output-template.md`.

Follow the best practices and example responses in `references/component-specs.md` to scope each request correctly.
