---
name: "isr-literature-positioning"
name_ar: "تحديد موقع الأدبيات في ISR"
description: >-
  Use when positioning an Information Systems Research (ISR) manuscript in the IS literature — naming the conversation(s) you join, bridging behavioral, economic, design-science, and organizational IS silos, and showing the intradisciplinary move that ISR prizes. Positions the work; it does not build the mechanism (isr-theory-development) or write the contribution statement (isr-contribution-framing).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - isr
  - literature
  - positioning
examples:
  - Use isr literature positioning for this task
  - Help me apply isr literature positioning to my current project
name_zh: "《Information Systems Research》文献定位"
description_ar: "يُستخدم عند تحديد موقع مخطوطة Information Systems Research (ISR) في أدبيات نظم المعلومات — تسمية المحادثة/المحادثات التي تنضم إليها، والجمع بين الصوامع السلوكية والاقتصادية وعلم التصميم والتنظيمية لنظم المعلومات، وإظهار الخطوة داخل الحقل التي تقدّرها ISR. يحدد الموقع؛ ولا يبني الآلية (isr-theory-development) ولا يكتب بيان المساهمة (isr-contribution-framing)."
description_zh: "把 ISR 稿件定位到信息系统的学术对话中：指明所在文献脉络，跨越行为、经济、设计科学和组织等 IS 分支建立桥接，展示 ISR 看重的跨学科内部对话；不负责构建理论机制或撰写贡献陈述。"
examples_zh:
  - "审稿人说我的 ISR 稿件没有真正对话 IS 文献，帮我重新梳理文献定位"
  - "我的理论来源是心理学和经济学，怎么在引言里接到 IS 的核心对话上？"
examples_ar:
  - "استخدم تحديد موقع الأدبيات في ISR لهذه المهمة"
  - "ساعدني في تطبيق تحديد موقع الأدبيات في ISR على مشروعي الحالي"
---

# Literature Positioning (isr-literature-positioning)

## When to trigger

- Your front end lists references but does not name a live IS conversation
- The paper sits in one silo when an intradisciplinary framing was available
- A reviewer says "this does not engage the IS literature" or "the contribution to IS is unclear"
- You cite reference-discipline work (econ, psych, CS) but not the IS scholarship that owns the phenomenon

## Join a conversation, don't catalog a gap

ISR reviewers reward work that **enters an ongoing IS conversation** and changes it, not work that merely spots an unfilled cell in a table. Identify the specific stream — e.g., platform competition, digital labor, IT and firm value, security economics, recommender/algorithmic systems, knowledge collaboration, digital transformation — and state what that stream currently believes, what tension or anomaly you address, and how your result moves it.

## Bridge IS silos — the intradisciplinary move

ISR's defining mission is **intradisciplinary**: it prizes work that integrates **behavioral, design-science, economic, and organizational** perspectives rather than single-paradigm contributions. Positioning is where you make that bridge visible. Strong moves include:

- Bringing an **economic/analytical** lens to a phenomenon studied only **behaviorally** (or vice versa).
- Using a **design-science** artifact to open a behavioral or economic question.
- Connecting two IS streams that share a sociotechnical core but rarely cite each other.

Name both conversations and show the seam you stitch. This is what distinguishes an ISR-grade front end from a competent single-silo review.

## Engage IS, not only the reference disciplines

Because ISR draws on cognitive psychology, economics, computer science, operations research, design science, organization theory, sociology, and strategic management, it is tempting to cite only the reference discipline. ISR expects you to engage the **IS** scholarship that owns the phenomenon and to show how the IT artifact makes this an IS contribution, not a borrowed one.

## Checklist

- [ ] The specific IS conversation(s) named, with what they currently hold
- [ ] The tension/anomaly/opening you address stated explicitly
- [ ] An intradisciplinary bridge across at least two IS perspectives attempted
- [ ] IS scholarship (not only reference disciplines) engaged
- [ ] The IT artifact's role in making this an IS contribution is clear
- [ ] Positioning consistent with the chosen genre and level(s) of analysis

## Anti-patterns

- **Gap-cataloging**: "no one has studied X" instead of joining a conversation.
- **Single-silo review** when an intradisciplinary framing was stronger.
- **Reference-discipline-only** citing that treats IS as a venue, not a field.
- **Mismatched streams**: positioning against a literature your design cannot speak to.


## Positioning pass for Information Systems Research

Run this as a concrete capability pass. First lock the digital artifact or system, user/firm behavior, identification or design evidence, and IS-theory contribution; then test whether the manuscript addresses IS reviewers who expect digital-technology theory, empirical or design leverage, and implications for organizations or markets.

- **Primary move:** Build a three-column map: incumbent conversation, unresolved tension, and this manuscript's delta; include one sibling-venue omission that would make a referee doubt the fit.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Sibling comparison:** compare against MIS Quarterly for broader IS theory, Management Science for OR/MS generality, Journal of Management Information Systems for applied IS systems; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Conversation(s)】[...]
【Current belief / tension】[...]
【Intradisciplinary bridge】perspectives joined: [...]
【IS engagement】owns-the-phenomenon cites present? [...]
【IT-artifact framing】[...]
【Next step】isr-methods or isr-contribution-framing
```
