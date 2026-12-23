---
name: "newms-theory-building"
name_ar: "بناء النظرية في NM&S"
description: >-
  Use when building the conceptual argument of a New Media & Society (NM&S) manuscript — turning a platform finding into a portable concept or mechanism drawing on media, communication, and social theory. Builds the argument; it does not collect data or run analyses.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - newms
  - theory
examples:
  - Use newms theory building for this task
  - Help me apply newms theory building to my current project
name_zh: "《New Media & Society》理论构建"
description_ar: "استخدمه عند بناء الحجة المفاهيمية لمخطوطة New Media & Society (NM&S) — تحويل اكتشاف منصّة إلى مفهوم أو آلية قابلة للنقل بالاستناد إلى النظرية الإعلامية والاتصالية والاجتماعية. يبني الحجة؛ ولا يجمع البيانات أو يشغّل التحليلات."
description_zh: "把《New Media & Society》稿件中的平台发现提炼成可迁移的概念或机制，借助媒介、传播与社会理论展开概念性论证。该刊“理论”范围很广，可以是新构念、流动概念的再界定、批判性论点或解释数字媒介现象的社会机制；适合回应“缺乏理论”类意见。"
examples_zh:
  - "我的平台研究发现很扎实但说不出理论贡献，帮我在 NM&S 提炼一个可迁移的概念"
  - "审稿人说我的稿子只是描述现象，如何用社会理论构建机制论证？"
examples_ar:
  - "استخدم بناء النظرية في NM&S لهذه المهمة"
  - "ساعدني في تطبيق بناء النظرية في NM&S على مشروعي الحالي"
---

# Theory Building (newms-theory-building)

NM&S publishes empirical, critical, and computational work, but it consistently rewards papers that
deliver a **concept or mechanism that travels** beyond the studied platform. "Theory" here is broad:
it can be a new construct, a re-specification of a travelling concept, a critical/normative argument, or
a mechanism that explains *how* a digital-media phenomenon works socially. It is rarely a formal model.

## When to trigger

- Your draft has a finding but no portable idea ("X is associated with Y" and stop)
- A reviewer called the work "atheoretical," "descriptive," or "a-just-so story"
- You need to state what concept a reader in another field could carry elsewhere

## What counts as theory at NM&S

| Mode | What it delivers | Example shape |
|------|------------------|---------------|
| New construct | a named thing the field lacked | "context collapse," "networked privacy" |
| Re-specified concept | sharper definition + scope | redefining "affordance" relationally |
| Mechanism | *how/why* a process works | datafication → self-discipline |
| Critical / normative | what is at stake and for whom | platform power as a justice problem |
| Typology | meaningful kinds, not a scale | varieties of digital disconnection |

## The portability test (NM&S-specific)

Ask: **"Could a researcher studying a *different* platform or context import this idea and learn
something?"** If the answer is "only if they study the same app," you have a finding, not a concept.
Make the idea portable by (a) naming it, (b) defining it independent of the platform, and (c) stating
its **scope conditions** — where it holds and where it breaks.

## Build sequence

1. **Name the concept or mechanism.** A handle others can cite.
2. **Define it independent of your data.** It must make sense without your platform.
3. **Specify the mechanism.** What produces what, through what process? Not just correlation.
4. **State scope conditions.** When does it operate, and when not? Boundary conditions earn trust.
5. **Derive observable implications.** What would we see if the argument is right vs. wrong? (This links
   to `newms-research-design`'s adjudication move.)
6. **Connect to theory.** Anchor in media/communication and social theory — affordances, mediatization,
   publics, surveillance, political economy of platforms — so the contribution is legible and located.

## For critical / theoretical papers (no original data)

The argument *is* the contribution. Make the claim explicit, walk the strongest counter-argument, and
show what the framing makes visible that prior framings hid. Avoid free-floating critique: tie it to
concrete digital-media practice and name what is at stake and for whom.

## Worked micro-example (illustrative)

```
Finding: gig couriers reorganize their day around an opaque ranking score.
Concept named: "datafied control" — control exercised through continuous datafication and ranking.
Defined platform-independently: any setting where opaque metrics govern access to work/reward.
Mechanism: visibility of the score → anticipatory self-discipline → internalized managerial logic.
Scope conditions: holds where metrics are opaque and tied to material stakes; weak where workers can
  see/contest the rule. Observable implication: workers comply *before* sanction, not after.
```

## Calibration anchors

- **Name it or lose it.** An unnamed mechanism cannot be cited or carried — naming is the contribution.
- **Define without the platform.** If the concept needs the app to make sense, it isn't portable.
- **Scope conditions are strength, not hedging.** Saying where the idea breaks earns a referee's trust.

## Anti-patterns

- A finding with no mechanism — "X is associated with Y" and stop
- HARKing: presenting post-hoc patterns as if hypothesized in advance
- Borrowing a travelling concept (affordance, datafication) without sharpening or sourcing it
- Critique with no grounding in concrete digital-media practice
- A "theory" that only describes one platform and travels nowhere

## Output format

```
【Concept / mechanism】the named, portable idea
【Definition】stated independent of the platform
【Mechanism】what produces what, and how
【Scope conditions】where it holds / breaks
【Observable implications】what we'd see if right vs. wrong
【Next】newms-research-design
```

## Supplementary resources

- [`../../resources/worked-examples/01-introduction.md`](../../resources/worked-examples/01-introduction.md) — a portable concept front-loaded in an intro
- [`../../resources/exemplars/library.md`](../../resources/exemplars/library.md) — NM&S papers whose concepts travel
