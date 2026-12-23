---
name: brand-voice-analyzer
name_ar: "محلل صوت العلامة"
description: >-
  Analyzes a company's content to extract and codify their brand voice into a
  comprehensive style guide. Reads website copy, blog posts, emails, and social
  media to identify tone, vocabulary patterns, sentence structure, personality
  traits, and word preferences. Generates a brand-voice-guide.md and reviews new
  content against it.
author: OneWave-AI
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - brand
  - voice
  - analyzer
examples:
  - Use brand voice analyzer for this task
  - Help me apply brand voice analyzer to my current project
name_zh: "品牌语态分析"
description_ar: "يحلل محتوى الشركة لاستخراج صوت علامتها وتقنينه في دليل أسلوب شامل. يقرأ نصوص الموقع ومنشورات المدونة ورسائل البريد ووسائل التواصل الاجتماعي لتحديد النبرة وأنماط المفردات وبنية الجمل وسمات الشخصية وتفضيلات الكلمات. يولّد brand-voice-guide.md ويراجع المحتوى الجديد مقابله."
description_zh: >-
  读取公司官网文案、博客、邮件和社交媒体内容，提炼语气、用词习惯、句式、个性特征与偏好词汇，生成品牌语态指南 brand-voice-guide.md，并可按该指南审阅新内容。
examples_zh:
  - "分析我们官网和博客的文案，整理一份品牌语态指南"
  - "按现有的品牌语态指南，给这篇新品公告打分并指出不符合的地方"
examples_ar:
  - "استخدم محلل صوت العلامة لهذه المهمة"
  - "ساعدني في تطبيق محلل صوت العلامة على مشروعي الحالي"
---

# Brand Voice Analyzer

Ingest a company's existing content, reverse-engineer the voice behind it, produce a definitive brand voice guide any writer can follow, and review new content against an established guide.

## Contents

- `references/voice-dimensions.md` -- the seven-axis tone spectrum, vocabulary, sentence, personality, audience, and formatting dimensions to extract
- `references/guide-template.md` -- required sections, quality standards, and pre-delivery checklist for `brand-voice-guide.md`
- `references/review-mode.md` -- process and output format for scoring content against a guide
- `references/metrics.md` -- quantitative and qualitative analysis techniques and citation standards
- `references/edge-cases.md` -- handling for thin corpora, multiple voices, regulated industries, rebrands, plus interaction patterns

## Workflow: Create a New Voice Guide

1. Ask which content sources are available (URLs, files, directories, pasted text).
2. Ask about any known brand attributes, values, or existing guidelines.
3. Collect the corpus. Pull URLs with WebFetch, locate files with Glob/Read, find public content with WebSearch. Gather website copy, 5-10 blog posts, email campaigns, social posts, sales collateral, and support content. Document each source and its word count.
4. Confirm corpus size. Require at least 3,000 words across 2+ content types. If smaller, flag the limitation and mark affected findings as lower confidence.
5. Run the full voice extraction across every dimension in `references/voice-dimensions.md`, citing source examples per the standards in `references/metrics.md`.
6. Present a summary of findings for validation before generating the guide.
7. Generate the complete `brand-voice-guide.md` following `references/guide-template.md`. Verify it against that checklist before delivery.
8. Offer to review a sample piece of content against the new guide.

## Workflow: Review Content

1. Locate or ask for the `brand-voice-guide.md`.
2. Read the content to be reviewed.
3. Run the review process and produce the scored output defined in `references/review-mode.md`.
4. Present findings with actionable, guide-referenced fixes.

## Workflow: Update an Existing Guide

1. Read the current `brand-voice-guide.md`.
2. Ingest the new content sources and run extraction on the new material.
3. Compare findings against the existing guide.
4. Propose specific updates with rationale.
5. Apply approved changes with Edit.

## Output Standards

- Primary output: `brand-voice-guide.md`. For multiple brands: `brand-voice-guide-[company-name].md`. Deliver review output inline unless a file is requested.
- Use markdown headers (H1-H4), tables for comparative data, blockquotes for source quotes, code blocks only for literal reproduced text. Bold key terms on first use. No emojis.

## Operating Principles

- Never fabricate examples. Every quoted example must come from actual source content.
- Never assert voice attributes without evidence. If the data does not support a conclusion, say so.
- Present findings as observations, not prescriptions, until the user validates them.
- Distinguish voice (consistent: who we are) from tone (shifts by context: how we adapt) in every guide.
- When reviewing, be specific: cite the exact word, phrase, or structure and the guide section it touches.
- Treat the guide as a living document and defer to the user's judgment on subjective calls.
