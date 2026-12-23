---
name: article-writing
name_ar: "كتابة المقالات"
name_zh: "长文写作"
description_ar: "يكتب مقالات وأدلة ومشاركات مدونات ودروسًا وإصدارات نشرات ومحتوى طويلًا آخر بصوت مميز مستمد من أمثلة مقدمة أو إرشادات العلامة التجارية. يُستخدم عندما يريد المستخدم محتوى مكتوبًا مصقولًا أطول من فقرة، خاصة عندما يهم اتساق الصوت والبنية والمصداقية."
description: Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied examples or brand guidance. Use when the user wants polished written content longer than a paragraph, especially when voice consistency, structure, and credibility matter.
description_zh: "以源自示例或品牌指南的独特口吻撰写文章、指南、博客、教程和 newsletter 等长篇内容，兼顾观点、结构与可信度。需要成段落地的正式文章时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Write a launch post for our new feature"
  - "Draft a tutorial in our brand voice"
examples_zh:
  - "为新功能写一篇发布文章"
  - "按我们的品牌口吻写一篇教程"
examples_ar:
  - "اكتب منشور إطلاق لميزتنا الجديدة"
  - "اكتب مسودة دليل بصوت علامتنا التجارية"
author: Affaan Mustafa
version: 1.0.0
tags:
  - article
  - writing
  - content
  - affaan-m
license: MIT
---

# Article Writing

Write long-form content that sounds like an actual person with a point of view, not an LLM smoothing itself into paste.

## When to Activate

- drafting blog posts, essays, launch posts, guides, tutorials, or newsletter issues
- turning notes, transcripts, or research into polished articles
- matching an existing founder, operator, or brand voice from examples
- tightening structure, pacing, and evidence in already-written long-form copy

## Core Rules

1. Lead with the concrete thing: artifact, example, output, anecdote, number, screenshot, or code.
2. Explain after the example, not before.
3. Keep sentences tight unless the source voice is intentionally expansive.
4. Use proof instead of adjectives.
5. Never invent facts, credibility, or customer evidence.

## Voice Handling

If the user wants a specific voice, run `brand-voice` first and reuse its `VOICE PROFILE`.
Do not duplicate a second style-analysis pass here unless the user explicitly asks for one.

If no voice references are given, default to a sharp operator voice: concrete, unsentimental, useful.

## Banned Patterns

Delete and rewrite any of these:
- "In today's rapidly evolving landscape"
- "game-changer", "cutting-edge", "revolutionary"
- "here's why this matters" as a standalone bridge
- fake vulnerability arcs
- a closing question added only to juice engagement
- biography padding that does not move the argument
- generic AI throat-clearing that delays the point

## Writing Process

1. Clarify the audience and purpose.
2. Build a hard outline with one job per section.
3. Start sections with proof, artifact, conflict, or example.
4. Expand only where the next sentence earns space.
5. Cut anything that sounds templated, overexplained, or self-congratulatory.

## Structure Guidance

### Technical Guides

- open with what the reader gets
- use code, commands, screenshots, or concrete output in major sections
- end with actionable takeaways, not a soft recap

### Essays / Opinion

- start with tension, contradiction, or a specific observation
- keep one argument thread per section
- make opinions answer to evidence

### Newsletters

- keep the first screen doing real work
- do not front-load diary filler
- use section labels only when they improve scanability

## Quality Gate

Before delivering:
- factual claims are backed by provided sources
- generic AI transitions are gone
- the voice matches the supplied examples or the agreed `VOICE PROFILE`
- every section adds something new
- formatting matches the intended medium
