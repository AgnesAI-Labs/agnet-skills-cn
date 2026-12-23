---
name: "jfqa-literature-positioning"
name_ar: "تحديد الموقع في الأدبيات — JFQA"
description: >-
  Use when positioning a Journal of Financial and Quantitative Analysis (JFQA) manuscript against the finance frontier — corporate finance, investments, asset pricing, market microstructure, and financial institutions. Use to stake a precise contribution against the relevant literature without a standalone survey, so the paper reads as new to a quantitative-finance audience.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jfqa
  - literature
  - positioning
examples:
  - Use jfqa literature positioning for this task
  - Help me apply jfqa literature positioning to my current project
name_zh: "《Journal of Financial and Quantitative Analysis》文献定位"
description_ar: "استخدمها عند تحديد موقع مخطوطة Journal of Financial and Quantitative Analysis (JFQA) مقابل حدود التمويل — تمويل الشركات، والاستثمارات، وتسعير الأصول، والبنية الدقيقة للسوق، والمؤسسات المالية. استخدمها لتثبيت مساهمة دقيقة مقابل الأدبيات ذات الصلة دون مسح مستقل، بحيث تُقرأ الورقة كجديدة لجمهور التمويل الكمي."
description_zh: "把《Journal of Financial and Quantitative Analysis》（JFQA）稿件的贡献对准公司金融、投资、资产定价、市场微观结构和金融机构等金融学前沿，用紧凑的定位段而非独立综述说明已知、缺口与本文新增。"
examples_zh:
  - "帮我把综述式的文献部分压缩成一段紧凑的 JFQA 定位段"
  - "审稿人说看不出相对临近论文的区别，帮我明确划清与它们的界限"
examples_ar:
  - "استخدم تحديد الموقع في الأدبيات — JFQA لهذه المهمة"
  - "ساعدني في تطبيق تحديد الموقع في الأدبيات — JFQA على مشروعي الحالي"
---

# JFQA Literature Positioning (jfqa-literature-positioning)

Use this skill to locate a **JFQA** manuscript against the finance literature so the contribution is unmistakable to the reviewers and the assigned Managing Editor.

## What JFQA expects

- A **tight positioning paragraph**, not a literature-review chapter. State what is known, the specific gap, and what this paper adds.
- Engagement with the **right finance subfield** frontier — corporate finance, investments/asset pricing, microstructure, or institutions — and with the closest recent JFQA / finance-flagship work.
- Honest delineation from **near-neighbor papers**: say explicitly how your sample, design, mechanism, or result differs.

## Process

1. Identify the 5-10 closest papers in your subfield and the one or two that a referee will say "this is already done."
2. Write the contrast in one or two sentences each: what they did, what you do differently, why the difference matters economically.
3. Tie the contribution to JFQA's quantitative ethos — a new measurement, a sharper identification, a model with testable implications, or a result that overturns/refines a stylized fact.
4. Avoid claiming "first to study X" unless you can defend it; finance is crowded.

## Anti-patterns

- A chronological survey that buries the contribution.
- Citing only your own or only old papers; missing the obvious recent competitor.
- Over-claiming novelty a referee can puncture with one citation — which, on a resubmission of a previously rejected paper, must also be disclosed (see jfqa-submission).
- Positioning as "interesting" rather than as a quantitative advance.

## Finance-frontier compression

Use a three-paragraph related-work move:

1. **Closest finance mechanism**: what the corporate-finance, asset-pricing, microstructure, or institutions
   literature already knows.
2. **Closest empirical design**: how prior work measured or identified the object, and where that design
   leaves uncertainty.
3. **This paper's delta**: the new sample, shock, measure, model, or inference result plus the economic
   magnitude it changes.

Do not give every subfield equal space. JFQA reviewers need to see that the paper is new in the exact
finance conversation where it asks to be judged.

## Rival map worked through (hypothetical payout paper, numbers illustrative)

Question: do share repurchases still earn abnormal returns once institutional crowding is measured?

- Rival A documented the buyback anomaly on a sample ending years ago — the contrast is sample and a crowding measure they could not build.
- Rival B has the crowding mechanism in theory but no identification — the contrast is a fee-change shock to institutional demand.
- This paper's delta, stated in one sentence: with 13F-based crowding and the shock, the post-announcement abnormal return falls from 9% to 4% annualized, so roughly half the documented anomaly is demand pressure rather than mispricing.

That sentence — rival's number, this paper's number, the economic reinterpretation — is the positioning JFQA reviewers reward. If you cannot write its analogue for your paper, the gap is not yet sharp.

## Reference-list calibration for a JFQA submission

- Engage the three or four nearest finance-flagship and JFQA papers in the first two pages; keep the remaining citations functional rather than encyclopedic. There is no codified count — calibrate against recent JFQA issues in your subfield.
- Cite the methodological source for every econometric choice (clustering, the staggered-DID estimator, multiple-testing corrections). JFQA's methods-conscious referees notice a missing method citation as quickly as a missing rival.
- Under double-anonymous review, phrase self-citations in the third person and make sure the contrast paragraph does not de-anonymize you.

## Positioning complaints JFQA referees actually write

| Referee phrasing | Diagnosis | Repair |
|---|---|---|
| "This is already known from [X]" | the killer rival was not confronted | add the explicit contrast and the quantitative delta |
| "The literature review is a list" | citations grouped, not argued | rewrite as the three-paragraph compression above |
| "Novelty claim is too strong" | "first to" without a defense | narrow the claim to the exact sample/design/measure that is new |
| "Wrong conversation" | positioned in economics, not finance | re-anchor to the finance subfield and its open quantitative question |

## Output format

```
【Subfield frontier】corporate / investments / microstructure / institutions
【Closest rivals】2-4 papers + the one-line contrast each
【Gap】the specific unanswered quantitative question
【Our contribution】one sentence, defensible
【Next step】jfqa-identification-strategy
```
