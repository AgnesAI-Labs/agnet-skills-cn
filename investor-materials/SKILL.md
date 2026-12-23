---
name: investor-materials
name_ar: "مواد المستثمرين"
name_zh: "融资材料制作"
description_ar: "أنشئ وحدّث عروض التقديم والوثائق المختصرة والمذكرات للمستثمرين وطلبات مسرّعات الأعمال والنماذج المالية ومواد جمع التمويل. استخدمه عندما يحتاج المستخدم إلى مستندات موجهة للمستثمرين، أو توقعات، أو جداول استخدام الأموال، أو خطط مراحل، أو مواد يجب أن تظل متسقة داخليًا عبر عدة أصول لجمع التمويل."
description: Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. Use when the user needs investor-facing documents, projections, use-of-funds tables, milestone plans, or materials that must stay internally consistent across multiple fundraising assets.
description_zh: "创建和更新面向投资人的材料：pitch deck、一页纸、投资人备忘、加速器申请、财务模型与资金用途表，保证多份材料之间数字内部一致、可辩护。准备融资材料时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Build our seed pitch deck"
  - "Update the financial model for the round"
examples_zh:
  - "做一份种子轮的 pitch deck"
  - "为这轮融资更新财务模型"
examples_ar:
  - "ابنِ عرض التمويل الأولي لدينا"
  - "حدّث النموذج المالي للجولة"
author: Affaan Mustafa
version: 1.0.0
tags:
  - investor
  - materials
  - development
  - affaan-m
license: MIT
---

# Investor Materials

Build investor-facing materials that are consistent, credible, and easy to defend.

## When to Activate

- creating or revising a pitch deck
- writing an investor memo or one-pager
- building a financial model, milestone plan, or use-of-funds table
- answering accelerator or incubator application questions
- aligning multiple fundraising docs around one source of truth

## Golden Rule

All investor materials must agree with each other.

Create or confirm a single source of truth before writing:
- traction metrics
- pricing and revenue assumptions
- raise size and instrument
- use of funds
- team bios and titles
- milestones and timelines

If conflicting numbers appear, stop and resolve them before drafting.

## Core Workflow

1. inventory the canonical facts
2. identify missing assumptions
3. choose the asset type
4. draft the asset with explicit logic
5. cross-check every number against the source of truth

## Asset Guidance

### Pitch Deck
Recommended flow:
1. company + wedge
2. problem
3. solution
4. product / demo
5. market
6. business model
7. traction
8. team
9. competition / differentiation
10. ask
11. use of funds / milestones
12. appendix

If the user wants a web-native deck, pair this skill with `frontend-slides`.

### One-Pager / Memo
- state what the company does in one clean sentence
- show why now
- include traction and proof points early
- make the ask precise
- keep claims easy to verify

### Financial Model
Include:
- explicit assumptions
- bear / base / bull cases when useful
- clean layer-by-layer revenue logic
- milestone-linked spending
- sensitivity analysis where the decision hinges on assumptions

### Accelerator Applications
- answer the exact question asked
- prioritize traction, insight, and team advantage
- avoid puffery
- keep internal metrics consistent with the deck and model

## Red Flags to Avoid

- unverifiable claims
- fuzzy market sizing without assumptions
- inconsistent team roles or titles
- revenue math that does not sum cleanly
- inflated certainty where assumptions are fragile

## Quality Gate

Before delivering:
- every number matches the current source of truth
- use of funds and revenue layers sum correctly
- assumptions are visible, not buried
- the story is clear without hype language
- the final asset is defensible in a partner meeting
