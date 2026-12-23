---
name: "jar-literature-positioning"
name_ar: "تحديد الموقع الأدبي لـ JAR"
description: >-
  Use when positioning a Journal of Accounting Research (JAR) manuscript within the accounting literature — stating the conversation you join, the marginal contribution over prior archival/disclosure/audit work, and why JAR (not TAR/JAE/RAST/CAR) is the home. Positions the paper; it does not build the mechanism (jar-theory-development) or articulate the discussion-section contribution (jar-contribution-framing).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jar
  - literature
  - positioning
examples:
  - Use jar literature positioning for this task
  - Help me apply jar literature positioning to my current project
name_zh: "《Journal of Accounting Research》文献定位"
description_ar: "يُستخدم عند تموضع مخطوطة Journal of Accounting Research (JAR) داخل الأدبيات المحاسبية — بيان المحادثة التي تنضم إليها، والمساهمة الهامشية على أعمال الأرشيف/الإفصاح/التدقيق السابقة، ولماذا JAR (لا TAR/JAE/RAST/CAR) هي الموطن. يموضع الورقة؛ ولا يبني الآلية (jar-theory-development) ولا يصوغ مساهمة قسم النقاش (jar-contribution-framing)."
description_zh: "将《Journal of Accounting Research》（JAR）稿件定位于会计学文献，说明所加入的学术对话、相对已有档案/披露/审计研究的边际贡献，以及为何适合 JAR 而非 TAR、JAE、RAST 或 CAR。"
examples_zh:
  - "审稿人说我的 JAR 论文只是对旧文献的增量，帮我重新定位文献贡献"
  - "帮我说明这篇 JAR 稿件为什么更适合投 JAR 而不是 JAE 或 TAR"
examples_ar:
  - "استخدم تحديد الموقع الأدبي لـ JAR لهذه المهمة"
  - "ساعدني في تطبيق تحديد الموقع الأدبي لـ JAR على مشروعي الحالي"
---

# Literature Positioning (jar-literature-positioning)

## When to trigger

- The intro reads as gap-spotting ("no one has studied X")
- A referee says "this is incremental over [prior JAR/JAE paper]"
- You cannot name the specific accounting conversation you are joining
- You are unsure whether JAR or a sister accounting journal is the right home

## Position against the accounting conversation, not a generic gap

JAR referees are accounting economists who know the capital-markets, disclosure, audit, tax, and standard-setting literatures intimately. A strong front end names the **specific conversation** — e.g., the value-relevance/earnings-informativeness stream descending from Ball-Brown, the voluntary-disclosure literature, the cost-of-capital/information-environment literature, the audit-quality literature, the recognition-vs.-disclosure debate — and states precisely what is **open** in it. "Gap because unstudied" is not enough; the open question must matter economically.

## State the marginal contribution sharply

- **Relative to the closest papers.** Identify the two or three nearest prior studies (often in JAR/JAE/TAR/RAST) and say what they got right and what they left unresolved — a setting they couldn't identify, a channel they couldn't separate, a sample they couldn't reach.
- **What is new here.** A novel setting/shock, a cleaner identification, a new construct or measure (e.g., a text-based disclosure measure), or an adjudication between competing theories.
- **Why it advances accounting knowledge.** Tie the increment to how we understand the production, disclosure, audit, or use of accounting information — not to a methodological novelty alone.

## Get the venue right

- **JAR**: empirical-archival capital-markets identity (Ball-Brown lineage), strong analytical/experimental streams; **requires** posted data and code. Best for clean-identification, economically consequential accounting questions.
- **JAE**: positive, contracting/disclosure economics; **encourages** code sharing.
- **TAR (AAA)**: broad scope across all accounting subfields and methods.
- **RAST / CAR**: respected empirical homes with their own scopes.

If your contribution is purely methodological with no accounting question, reconsider the venue.

## Checklist

- [ ] The specific accounting conversation (literature stream) is named, not a generic gap
- [ ] The 2-3 closest prior papers are cited and their unresolved point identified
- [ ] The increment (setting/identification/measure/adjudication) is stated in one sentence
- [ ] The contribution is framed as advancing accounting knowledge, not just method
- [ ] Venue fit vs. JAE/TAR/RAST/CAR is defensible
- [ ] Canonical works in the focal stream are cited (a frequent referee check)

## Anti-patterns

- **Gap-spotting**: "X has not been examined" with no economic stake.
- **Strawman literature**: dismissing close prior work instead of building on it.
- **Citation by laundry list**: many references, no articulated conversation.
- **Wrong-venue framing**: positioning a finance or pure-methods paper as accounting.
- **Hiding the closest paper**: failing to cite the obvious nearest study (referees will know it).

## Before/after: the positioning paragraph

JAR referees read the opening for the *conversation* and the *marginal move*, in that order. Rewrite gap-spotting into contribution:

- **Before (gap-spotting):** "Prior research has examined disclosure and the cost of capital. However, no study has examined the effect of [narrow disclosure item] on [narrow outcome] in [narrow setting]. We fill this gap."
- **After (conversation + increment):** "The information-environment literature links greater disclosure to a lower cost of capital (Ball-Brown lineage; voluntary-disclosure stream). Whether this reflects a genuine reduction in adverse selection or merely correlated firm quality has remained unresolved because prior settings could not separate the two. We exploit [staggered mandate] to isolate the disclosure channel, showing the cost-of-capital response survives firm-quality controls."

The after version names the stream, states what is economically *open*, and pins the increment to identification — not to novelty.

## Referee expectation checklist (accounting-economist reader)

- [ ] The **closest** paper is cited and engaged, not hidden — referees almost always know it and will surface it.
- [ ] The open question is framed as economically consequential (for investors, auditors, creditors, standard-setters), not just "unstudied".
- [ ] The increment is one of: new setting/shock, cleaner identification, new construct/measure, or adjudication between theories.
- [ ] Canonical anchors in the focal stream are present (a standard referee spot-check).
- [ ] Venue fit vs. JAE/TAR/RAST/CAR is argued, not assumed — a finance-flavored paper mispositioned as accounting draws an immediate desk-level doubt.

## Output format

```
【Conversation joined】literature stream + what is open
【Closest prior work】2-3 papers; what each left unresolved
【Marginal contribution】new setting / identification / measure / adjudication
【Why it advances accounting knowledge】[...]
【Venue fit】JAR vs. JAE/TAR/RAST/CAR
【Next step】jar-methods or jar-contribution-framing
```

## Resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JAR/Chicago Booth/Wiley URLs (accessed 2026-06-01)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — empirical-accounting data sources and tooling
