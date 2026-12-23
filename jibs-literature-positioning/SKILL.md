---
name: "jibs-literature-positioning"
name_ar: "تحديد الموقع في الأدبيات — JIBS"
description: >-
  Use when positioning a Journal of International Business Studies (JIBS) manuscript within the international-business conversation — joining a live IB debate, problematizing rather than gap-spotting, and situating the work against the JIBS canon and adjacent IB outlets. Frames the conversation; it does not state the final contribution claim (jibs-contribution-framing).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jibs
  - literature
  - positioning
examples:
  - Use jibs literature positioning for this task
  - Help me apply jibs literature positioning to my current project
name_zh: "《Journal of International Business Studies》文献定位"
description_ar: "استخدمها عند تحديد موقع مخطوطة Journal of International Business Studies (JIBS) في الحوار حول الأعمال الدولية — الانضمام إلى جدال قائم في الأعمال الدولية، والتشكيك بدل البحث عن الفجوات، ووضع العمل مقابل قانون JIBS والمنافذ المجاورة. تؤطّر الحوار؛ ولا تذكر ادعاء المساهمة النهائي (jibs-contribution-framing)."
description_zh: "把《Journal of International Business Studies》（JIBS）稿件放进国际商务学术对话：加入真实的 IB 争论，用问题化质疑代替“研究很少”式的找缺口，并与 JIBS 经典及邻近 IB 期刊对话。"
examples_zh:
  - "我的引言还是“少有研究关注 X”这种找缺口写法，帮我改成问题化的 IB 定位"
  - "审稿人问我的文章如何与现有 IB 理论对话，帮我理清该加入哪场 IB 争论"
examples_ar:
  - "استخدم تحديد الموقع في الأدبيات — JIBS لهذه المهمة"
  - "ساعدني في تطبيق تحديد الموقع في الأدبيات — JIBS على مشروعي الحالي"
---

# Positioning in the IB Conversation (jibs-literature-positioning)

## When to trigger

- Your introduction reads as "little research has examined X" (gap-spotting)
- You cite general-management work but not the IB conversation your paper joins
- A reviewer asks "how does this engage existing IB theory?"
- You are unsure which IB debate your finding actually speaks to

## Problematize, do not gap-spot

JIBS, as a phenomenon-driven journal, rewards papers that **problematize** an assumption in the IB literature rather than catalog an empty cell. Identify a tension, an anomaly, or a contested mechanism in IB scholarship and show why resolving it matters for understanding cross-border activity. "No one has studied this country" is not a contribution; "the dominant internationalization-process account predicts X, but this phenomenon shows the opposite" is.

## Join a live IB conversation

Situate the work inside a recognizable, ongoing IB debate — for example:

- Internalization vs. externalization and global value-chain governance
- Uppsala incremental commitment vs. born-global / rapid internationalization
- Institutional distance and "institutional voids" in emerging markets
- Emerging-market MNEs (springboard/LLL) vs. classic OLI predictions
- Cultural distance critiques (the "Kogut–Singh index" debate) and measurement
- Subsidiary autonomy, HQ–subsidiary relations, and the metanational firm
- De-/re-globalization, geopolitics, and the international political economy of the MNE

Name the conversation, the camps, and where your study intervenes.

## Before → after: problematizing an IB opening

- **Before (gap-spotting):** *"Despite growing interest in emerging-market multinationals, little research has examined their entry choices in developed markets."*
- **After (problematized):** *"Springboard reasoning predicts that emerging-market MNEs enter developed markets through aggressive acquisitions to compensate for latecomer disadvantage; yet the phenomenon motivating this paper — repeated minority-stake and alliance entries by the same firms — points the other way. Either the compensating logic is bounded by host-country institutional scrutiny, or the theory mis-specifies what these firms are compensating for."*

What changed: a named IB theory, its concrete prediction, an observed anomaly, and two rival resolutions — giving reviewers a genuine intellectual stake rather than an empty cell. Every JIBS front end should be reducible to that four-part sentence.

## Citation architecture for the front end

Structure the reference base in three deliberate strands:

1. **The IB conversation strand** — the foundational statement of the debate plus its current JIBS-published frontier, so the delta is measured against where the field is now, not the founding article alone.
2. **The phenomenon strand** — because JIBS is multidisciplinary and interdisciplinary by editorial policy, sources from economics, political science, sociology, or psychology are legitimate when the cross-border phenomenon crosses disciplines; use them to establish the puzzle, not to substitute for IB theory.
3. **The standards strand** — the "From the Editors" methods editorials your design answers to, engaged in the methods section and foreshadowed where positioning makes a measurement or identification promise.

Ratio discipline matters: reviewers infer the intended audience from the reference list. A front end dominated by general-management citations tells the area editor the paper's conversation lives elsewhere.

## Engage the JIBS canon and route adjacent literatures

JIBS papers are expected to cite the field's foundational and current IB work, including relevant JIBS articles and the journal's editorial canon. Engage the **AIB Research Methods SIG "From the Editors" editorials** where they bear on your design choices, and treat country/culture-as-level as a positioning commitment, not an afterthought. Distinguish your contribution from adjacent venues (JWB, MIR, GSJ, IBR) so the editor sees why this belongs at JIBS specifically.


## Positioning pass for Journal of International Business Studies

Use this as a second-pass capability check. First lock the cross-border mechanism, level of analysis, institutional context, and generalizability claim; then test whether the manuscript addresses international-business reviewers who expect cross-border theory, context sensitivity, and credible firm or institution evidence.

- **Primary move:** Map incumbent conversation, unresolved tension, this manuscript's delta, and the sibling-venue omission a referee might notice.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against Strategic Management Journal for strategy theory, Journal of Management for broader management, International Business Review for applied IB breadth; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Problematization】the IB assumption/tension you unsettle ...
【Conversation joined】named IB debate + camps ...
【Intervention】where and how you intervene ...
【Canon engaged】foundational + current JIBS/IB cites; relevant FTE editorials ...
【Why JIBS not JWB/MIR】 ...
【Next step】jibs-methods (design) → jibs-contribution-framing (claim)
```

## Anti-patterns

- Gap-spotting ("understudied context") as the central justification.
- Reviewing general-management literature while ignoring the IB conversation.
- Citing a foreign context but no IB theory the paper advances.
- Failing to distinguish the contribution from JWB/MIR/IBR-level work.
