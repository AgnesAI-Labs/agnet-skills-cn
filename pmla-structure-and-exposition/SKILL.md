---
name: "pmla-structure-and-exposition"
name_ar: "البنية والعرض في PMLA"
description: >-
  Use when organizing a PMLA (Publications of the Modern Language Association) essay so the argument unfolds clearly within the 6,000–9,000-word range. PMLA prizes a concise, readable presentation that draws out implications; the structure must carry a generalist reader through close reading and argument. Shapes the architecture; it does not write the prose.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - pmla
  - structure
  - exposition
examples:
  - Use pmla structure and exposition for this task
  - Help me apply pmla structure and exposition to my current project
name_zh: "《PMLA》结构与展开"
description_ar: "استخدمه عند تنظيم مقال في PMLA (Publications of the Modern Language Association) لتتضح الحجة ضمن نطاق 6,000–9,000 كلمة. تقدّر PMLA عرضًا موجزًا ومقروءًا يستخلص النتائج؛ ويجب أن تنقل البنية قارئًا عامًا عبر القراءة الفاحصة والحجة. يشكّل المعمار؛ ولا يكتب النثر."
description_zh: "在 6000 到 9000 词篇幅内组织 PMLA 论文结构：让论证从问题到命题再到意义清晰展开，使通识型读者能跟住细读与论证，避免结构散乱或冗余。"
examples_zh:
  - "帮我把 PMLA 论文重新排一下结构，让论证从问题到结论层次清楚"
  - "我的 PMLA 稿件越写越乱，帮我在 9000 词内重组章节和细读位置"
examples_ar:
  - "استخدم البنية والعرض في PMLA لهذه المهمة"
  - "ساعدني في تطبيق البنية والعرض في PMLA على مشروعي الحالي"
---

# Structure & Exposition (pmla-structure-and-exposition)

PMLA values a **concise, readable presentation** that engages a broad readership and **draws out the
implications** of its argument. Structure is how the essay earns that: an architecture that moves a
generalist reader from problem to claim to stakes without losing the close reading along the way, all
within **6,000–9,000 words**.

## When to trigger

- Outlining the essay or reorganizing a sprawling draft
- A reader said the essay "loses the thread," "buries the argument," or "reads as sections stapled together"
- Over the word range and needing to cut structurally, not just sentence by sentence
- Deciding where the thesis, the readings, and the stakes should sit

## A shape that works at PMLA

1. **Open on the problem and the claim.** By the end of the introduction the reader knows the
   significant problem, the thesis, and why it matters — not a slow ramp-up. Generalists should not
   have to dig for the "so what."
2. **One governing argument, visible throughout.** Each section advances the thesis; signpost how. If
   a section does not move the argument, it belongs in a note or is cut.
3. **Close reading in the right places.** Put the passages that carry the claim where the argument
   needs them; let analysis, not plot summary, drive the section.
4. **Draw out implications before the end.** Don't reserve all the stakes for a final paragraph; let
   the argument accumulate consequence as it goes.
5. **A conclusion that opens outward.** Restate the contribution and point to what it changes for the
   field — without over-claiming beyond what the reading earned.

## Manage the word range structurally

- The 6,000–9,000-word count **includes discursive notes** and **excludes the Works Cited list and
  translations**. Long discursive notes are not a free annex — they count.
- Cut throat-clearing, redundant context, and second examples that only repeat the first.
- Subordinate interesting-but-tangential material to a note, or cut it.
- Prefer one decisive reading developed fully to three gestured-at ones.

## Exposition for a generalist reader

- Define specialist terms and name unfamiliar texts/figures on first mention.
- Quote enough context that a reader outside the field can follow the analysis.
- Use clear section logic so the argument is navigable.

## Anti-patterns

- A long literature/context preamble before any argument
- Burying the thesis in the middle; stakes appearing only in the last lines
- Sections that summarize rather than argue
- Discursive notes used to smuggle in a second essay (and blow the word count)
- A conclusion that introduces a new, unsupported claim


## Structure pass for PMLA

Run this as a concrete capability pass. First lock the object corpus, interpretive intervention, field conversation, and scholarly stakes; then test whether the manuscript addresses humanities reviewers who expect a field-crossing literary or language-studies intervention with careful textual evidence.

- **Primary move:** Map the essay or manuscript as moves, not sections: problem, intervention, evidence, counterargument, and payoff must each do a distinct job.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Sibling comparison:** compare against Critical Inquiry for theory-forward essays, New Literary History for literary theory/history, discipline journals for narrower archive work; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Problem + thesis by end of intro?】[Y/N]
【One governing argument throughout?】[Y/N]
【Close reading placed where it carries the claim?】[Y/N]
【Implications drawn out before the end?】[Y/N]
【Word range】within 6,000–9,000 (notes counted; Works Cited/translations not)?
【Next】pmla-writing-style
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — word range and the "concise, readable presentation" standard
