---
name: personalization-at-scale
name_ar: "التخصيص على نطاق واسع"
description: >-
  Generate unique personalized first lines for hundreds of prospects using
  company news, LinkedIn activity, and mutual connections. Saves 10+ hours of
  manual research per campaign. Use when you need personalized outreach at
  volume.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - personalization
  - at
  - scale
examples:
  - Use personalization at scale for this task
  - Help me apply personalization at scale to my current project
name_zh: "批量个性化外联"
description_ar: "ولّد أسطرًا أولى شخصية فريدة لمئات العملاء المحتملين باستخدام أخبار الشركة ونشاط LinkedIn والاتصالات المشتركة. يوفّر أكثر من 10 ساعات من البحث اليدوي لكل حملة. استخدمه عندما تحتاج إلى تواصل شخصي بكميات كبيرة."
description_zh: >-
  基于公司新闻、LinkedIn 动态和共同人脉，为数百名潜在客户批量生成独一无二的个性化开场白，用于规模化冷邮件外联。适用于需要大批量个性化触达的销售场景。
examples_zh:
  - "根据这 200 个潜在客户的 LinkedIn 动态写个性化开场白"
  - "给这批目标客户生成基于公司近期新闻的冷邮件第一句"
examples_ar:
  - "استخدم التخصيص على نطاق واسع لهذه المهمة"
  - "ساعدني في تطبيق التخصيص على نطاق واسع على مشروعي الحالي"
---

# Personalization at Scale

Generate hundreds of unique, researched first lines in minutes instead of hours, making cold outreach feel warm.

## Contents

- `references/research-sources.md` - signal sources, personalization styles, quality standards
- `references/patterns-by-type.md` - sample first lines and tables for each angle (congrats, observation, mutual connection, company news, hiring, tech stack, thought leadership, shared background)
- `references/fallbacks.md` - role/stage/industry/competitor lines for prospects with no angle
- `references/output-template.md` - full campaign deliverable structure
- `references/benchmarks.md` - expected lift, A/B reference data, pro tips (do/don't)
- `references/example-campaigns.md` - worked campaign examples by persona

## Workflow

1. Ingest the prospect list (CSV or pasted). Require First Name, Last Name, Title, Company; use LinkedIn URL, email, website, industry, size, and location when available.

2. Confirm preferences: which personalization styles to prioritize (1-3), tone (professional, casual, direct, consultative), and any exclusions (recency cutoff, personal topics, sensitive subjects).

3. Research each prospect across the sources in `references/research-sources.md`. Identify the strongest, most recent, verifiable angle per prospect.

4. Match each prospect to its angle and draft from the matching pattern in `references/patterns-by-type.md`. For prospects with no angle, draft from `references/fallbacks.md`.

5. Generate 2-3 first-line options per prospect, each with a confidence score (High/Medium/Low) and notes on alternative angles. Follow the structure in `references/output-template.md`.

6. Quality-check the first 10 manually. Confirm each line is specific, recent, relevant, natural, and verifiable before scaling the batch.

7. Export in the requested format: CSV with personalization columns, merge fields for the outreach tool (Outreach, Salesloft), individual drafts, or copy-paste blocks.

8. Track response rates by personalization type and refresh personalizations every 30 days as activity changes.

See `references/benchmarks.md` for target success rates and `references/example-campaigns.md` for persona-specific approaches.
