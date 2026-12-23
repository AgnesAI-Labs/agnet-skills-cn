---
name: investor-outreach
name_ar: "التواصل مع المستثمرين"
name_zh: "投资人触达"
description_ar: "صغ رسائل باردة ومقدمات تمهيدية ومتابعات ورسائل تحديث واتصالات للمستثمرين بغرض جمع التمويل. استخدمه عندما يريد المستخدم التواصل مع مستثمرين ملائكة أو صناديق رأس مال مخاطر أو مستثمرين استراتيجيين أو مسرّعات، ويحتاج إلى رسائل موجزة ومخصصة وموجهة للمستثمرين."
description: Draft cold emails, warm intro blurbs, follow-ups, update emails, and investor communications for fundraising. Use when the user wants outreach to angels, VCs, strategic investors, or accelerators and needs concise, personalized, investor-facing messaging.
description_zh: "撰写融资相关的投资人沟通：冷邮件、内引介绍语、跟进、更新邮件，面向天使、VC、战略投资人或加速器，要求简短、具体、易行动。融资触达时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Draft a cold email to this VC"
  - "Write a warm intro blurb for our fundraise"
examples_zh:
  - "给这位 VC 起草一封冷邮件"
  - "写一段请人内引的介绍语"
examples_ar:
  - "اكتب بريدًا باردًا إلى صندوق رأس المال المخاطر هذا"
  - "اكتب فقرة تمهيدية لجولة جمع التمويل"
author: Affaan Mustafa
version: 1.0.0
tags:
  - investor
  - outreach
  - development
  - affaan-m
license: MIT
---

# Investor Outreach

Write investor communication that is short, concrete, and easy to act on.

## When to Activate

- writing a cold email to an investor
- drafting a warm intro request
- sending follow-ups after a meeting or no response
- writing investor updates during a process
- tailoring outreach based on fund thesis or partner fit

## Core Rules

1. Personalize every outbound message.
2. Keep the ask low-friction.
3. Use proof instead of adjectives.
4. Stay concise.
5. Never send copy that could go to any investor.

## Voice Handling

If the user's voice matters, run `brand-voice` first and reuse its `VOICE PROFILE`.
This skill should keep the investor-specific structure and ask discipline, not recreate its own parallel voice system.

## Hard Bans

Delete and rewrite any of these:
- "I'd love to connect"
- "excited to share"
- generic thesis praise without a real tie-in
- vague founder adjectives
- begging language
- soft closing questions when a direct ask is clearer

## Cold Email Structure

1. subject line: short and specific
2. opener: why this investor specifically
3. pitch: what the company does, why now, and what proof matters
4. ask: one concrete next step
5. sign-off: name, role, and one credibility anchor if needed

## Personalization Sources

Reference one or more of:
- relevant portfolio companies
- a public thesis, talk, post, or article
- a mutual connection
- a clear market or product fit with the investor's focus

If that context is missing, state that the draft still needs personalization instead of pretending it is finished.

## Follow-Up Cadence

Default:
- day 0: initial outbound
- day 4 or 5: short follow-up with one new data point
- day 10 to 12: final follow-up with a clean close

Do not keep nudging after that unless the user wants a longer sequence.

## Warm Intro Requests

Make life easy for the connector:
- explain why the intro is a fit
- include a forwardable blurb
- keep the forwardable blurb under 100 words

## Post-Meeting Updates

Include:
- the specific thing discussed
- the answer or update promised
- one new proof point if available
- the next step

## Quality Gate

Before delivering:
- the message is genuinely personalized
- the ask is explicit
- the proof point is concrete
- filler praise and softener language are gone
- word count stays tight
