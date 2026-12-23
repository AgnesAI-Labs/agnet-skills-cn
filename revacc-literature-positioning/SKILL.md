---
name: "revacc-literature-positioning"
name_ar: "RAST — التموضع في الأدبيات"
description: >-
  Use when the contribution relative to the accounting frontier and the sibling journals is fuzzy for a Review of Accounting Studies (RAST) manuscript — joining the right disclosure/earnings/valuation conversation and stating the marginal contribution. Positions the paper; it does not sharpen the one-sentence claim (revacc-contribution-framing) or build the mechanism (revacc-theory-development).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - revacc
  - literature
  - positioning
examples:
  - Use revacc literature positioning for this task
  - Help me apply revacc literature positioning to my current project
name_zh: "《Review of Accounting Studies》文献定位"
description_ar: "يُستخدم عندما تكون المساهمة نسبة إلى حدود المحاسبة والمجلات الشقيقة غامضة في مخطوطة Review of Accounting Studies (RAST) — الانضمام إلى الحوار الصحيح حول الإفصاح/الأرباح/التقييم وتحديد المساهمة الحدية. يموضع الورقة؛ ولا يشحذ الادعاء في جملة واحدة (revacc-contribution-framing) ولا يبني الآلية (revacc-theory-development)."
description_zh: "帮《Review of Accounting Studies》（RAST）稿件融入具体会计学对话而非“找空白”：明确信息披露、盈余或估值等议题下定义前沿的两三篇文献，并说明本刊的边际贡献。适合被审稿人质疑“与已有结果相比新在哪”时使用。"
examples_zh:
  - "审稿人说我的 RAST 稿子只是在找空白，帮我接入信息披露与估值的具体对话"
  - "我的稿子和经典盈余管理结果很像，怎么在文献定位上拉开区别？"
examples_ar:
  - "استخدم RAST — التموضع في الأدبيات لهذه المهمة"
  - "ساعدني في تطبيق RAST — التموضع في الأدبيات على مشروعي الحالي"
---

# Literature Positioning (revacc-literature-positioning)

## When to trigger

- The intro reads as gap-spotting ("no one has studied X") rather than joining a conversation
- You cannot name the three or four papers your result directly speaks to or overturns
- A referee asks "what do we learn beyond [prior paper]?" or "how is this not [classic result]?"
- The paper straddles disclosure, earnings, and valuation literatures without committing to one
- You are unsure whether the natural cite set is the RAST/analytical-accounting frontier or the empirical-archival frontier

## Position into a conversation, not a gap

RAST referees punish gap-spotting. The job is to identify the **specific accounting conversation** your paper joins, name the two or three works that define its current frontier, and state the **marginal move** — a new friction, a cleaner setting, a sharper construct, a model that rationalizes a puzzle, or a boundary the prior work did not reach. Because RAST runs both archival and analytical lanes, your positioning must place you on the right frontier and, where relevant, **bridge the two**: an empirical paper that tests a disclosure-theory prediction, or a model that explains an archival regularity, lands especially well at RAST.

Map your cite set onto the live debates RAST publishes in:

- **Disclosure:** voluntary vs. mandatory disclosure, disclosure quality and granularity, proprietary costs, real effects of disclosure.
- **Earnings quality:** earnings management, accruals quality, smoothing, the contracting vs. capital-market motives.
- **Valuation / capital markets:** value-relevance, information content of earnings, post-earnings-announcement drift, cost of capital effects.
- **Analysts / forecasting:** forecast accuracy and bias, the information environment, analyst incentives.
- **Audit & tax:** audit quality and demand, tax avoidance and reporting, regulatory and enforcement consequences.

## Stake the contribution against the siblings

State explicitly why the paper is RAST rather than a sibling, because referees and the editor will:

| Journal | Center of gravity | When it, not RAST, is the home |
|---------|-------------------|--------------------------------|
| **TAR** (AAA) | Contribution-to-the-literature bar; method-agnostic; archival-dominated | The contribution is broad-significance accounting with no special modeling angle |
| **JAR** (Chicago Booth) | Identification-first; posts a data-and-code package; Registered Reports | The paper lives or dies on a sharp causal design and reproducibility is the headline |
| **JAE** (Elsevier) | Economics-of-accounting; contracting and capital markets; JAE data archive | A contracting/positive-accounting question in the JAE house style |
| **CAR** (CPA Canada) | Broad, methodologically catholic accounting | A solid but not frontier-defining accounting study |

RAST's edge: it welcomes **analytical modeling on equal footing** and rewards papers that connect a model to data — use that to justify the venue.

## Write the positioning paragraph

1. Name the conversation in one clause; cite its two or three frontier works.
2. State the marginal move in one sentence (new friction / setting / construct / model / boundary).
3. Say what changes if you are right — for theory *and* for empirics where you can.
4. Pre-empt the obvious "this is just [prior paper]" with the precise difference.

## Checklist

- [ ] The specific accounting conversation is named, not a generic gap
- [ ] Two or three frontier works are cited and the marginal move over them is explicit
- [ ] The archival/analytical bridge is exploited if the paper supports it
- [ ] The "why RAST not TAR/JAR/JAE/CAR" sentence is present and honest
- [ ] The nearest rival paper is named and distinguished precisely
- [ ] Citations are real and verifiable; none fabricated (mark 待核实 if unsure)

## Anti-patterns

- **Gap-spotting:** "the literature is silent on X" instead of joining a debate.
- **Citation dumping:** a paragraph of cites with no statement of the marginal move.
- **Sibling blindness:** never explaining why RAST and not the more obvious AAA/Chicago/Elsevier outlet.
- **One-lane tunnel vision:** ignoring the analytical (or empirical) frontier the paper actually touches.
- **Inventing exemplars:** citing papers you have not verified exist in the archive.

## Output format

```text
【Conversation】the specific accounting debate joined
【Frontier works】2–3 real, verified cites
【Marginal move】new friction / setting / construct / model / boundary
【Archival↔analytical bridge】present? how exploited
【Why RAST】vs TAR / JAR / JAE / CAR — one honest sentence
【Nearest rival】named + precise difference
【Source status】citations verified / 待核实
【Next skill】revacc-methods (then revacc-contribution-framing)
```
