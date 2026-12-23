---
name: "nejm-citation"
name_ar: "استشهاد NEJM"
description: >-
  Use to convert references to NEJM's Vancouver / ICMJE numbered style — numbered in order of appearance, limited author lists then et al., NLM journal abbreviations, and a capped reference count. Late-stage style pass.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - nejm
  - citation
examples:
  - Use nejm citation for this task
  - Help me apply nejm citation to my current project
name_zh: "《The New England Journal of Medicine》参考文献"
description_ar: "استخدمه لتحويل المراجع إلى أسلوب NEJM المرقّم Vancouver / ICMJE — مرقّمة بترتيب الظهور، وقوائم مؤلفين محدودة ثم et al.، واختصارات مجلات NLM، وحد أقصى لعدد المراجع. مرحلة تنسيق متأخرة."
description_zh: "把《The New England Journal of Medicine》（NEJM）稿件的参考文献改成 Vancouver 与 ICMJE 编号体例：按正文出现顺序编号、超过六位作者用 et al.、刊名用 NLM 缩写，并控制文章类型对应的文献数量上限。"
examples_zh:
  - "我的参考文献还是 APA 格式，帮我转成 NEJM 的 Vancouver 编号体例"
  - "按 NEJM 要求检查文献顺序、作者列表和 NLM 期刊缩写"
examples_ar:
  - "استخدم استشهاد NEJM لهذه المهمة"
  - "ساعدني في تطبيق استشهاد NEJM على مشروعي الحالي"
---

# Reference Style (nejm-citation)

## When to trigger

- References are in author–date (APA/Harvard) or another numbered convention and must become Vancouver/ICMJE.
- The reference list is alphabetical instead of ordered by citation appearance.
- Author lists are not handled per the "list N then et al." convention.
- The reference count exceeds the article-type cap.

## Vancouver / ICMJE mechanics (NEJM)

- **Numbered, in order of appearance** in the text; in-text citations are superscript numbers (e.g., text.¹ or text.²,³).
- A **single reference list** numbered in citation order — not alphabetical.
- **Author lists**: the Vancouver/ICMJE convention lists the first **six authors then "et al."** when there are more than six. NEJM uses a limited author list of this kind — confirm the exact cutoff in the current author guidelines.
- **Journal titles abbreviated** per **NLM / Index Medicus** abbreviations.
- Include volume, issue/pages (or article identifier), and year; include the **DOI** where available.
- Keep the reference list within the article-type cap (an Original Article runs a **limited list, on the order of ~40**).

## Reference formats (shape)

- **Journal article:**
  `Author AB, Author CD, Author EF, et al. Title of the article. Journal Abbrev Year;Volume:first-last.`
- **Book:**
  `Author AB. Book title. Edition. City: Publisher; Year.`
- **Chapter:**
  `Author AB. Chapter title. In: Editor CD, ed. Book title. City: Publisher; Year:pp-pp.`
- **Online / dataset:**
  `Author/Org. Title. URL (accessed date).` — include DOI when present.

> Surname precedes initials (no periods between initials in Vancouver); article title in sentence case; journal abbreviated and not italicized in the classic style. Use a reference manager's NEJM/Vancouver style and verify mechanically.

## Conversion from author–date

| From                              | To (Vancouver / NEJM)                          |
|-----------------------------------|------------------------------------------------|
| "(Smith et al., 2021)"            | superscript number, e.g., "…outcome.¹²"        |
| "Smith, J. (2021)."               | "Smith J. … 2021;…"                            |
| Alphabetical reference list       | ordered by first appearance                    |
| ">6 authors all listed"           | first six authors, then **et al.**             |
| Full journal name                 | NLM abbreviation                               |

## Tooling

- Use Zotero/EndNote with an **NEJM / Vancouver (ICMJE)** style; do a final manual pass on the author cutoff and NLM abbreviations.
- Verify every superscript number resolves to a list entry, with no gaps or duplicates, and that the count is within the cap.


## Citation pass for New England Journal of Medicine

Use this as a second-pass capability check. First lock the clinical question, population, endpoint, effect size, safety signal, and practice implication; then test whether the manuscript addresses clinical-medicine reviewers who expect practice-changing evidence, patient relevance, safety, and exact reporting discipline.

- **Primary move:** Audit references and notes as evidence discipline: each source should position, document, or delimit a claim.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against JAMA for broad clinical medicine, Lancet for global-health/public-health reach, specialty journals for narrower disease domains; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Style detected】 author-date / other-numbered → Vancouver/ICMJE
【Numbering】 by appearance? single list, not alphabetical? yes/no
【Author lists】 first six then et al. (confirm cutoff)? yes/no
【Journal abbreviations】 NLM/Index Medicus applied? yes/no
【Reference count】 N vs ~40 cap (article-type) → ok / over
【Unresolved/duplicate refs】 [...]
【Next】 nejm-submission
```

## Anti-patterns

- **Do not** leave author–date citations anywhere in an NEJM manuscript.
- **Do not** alphabetize the reference list — order is by appearance.
- **Do not** spell out full journal names — use NLM abbreviations.
- **Do not** list all authors when there are more than six — use "et al." per the convention.
