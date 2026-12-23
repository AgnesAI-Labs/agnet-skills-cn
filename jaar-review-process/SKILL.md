---
name: "jaar-review-process"
name_ar: "عملية مراجعة JAAR"
description: >-
  Use to understand how the Journal of the American Academy of Religion (JAAR) evaluates a manuscript — editor pre-screening for broad significance, double-blind review, a roughly 90% rejection rate, a months-long timeline, and a commissioned-only book-review section. Sets expectations and shapes the article to survive; it does not contact editors.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jaar
  - review
  - process
examples:
  - Use jaar review process for this task
  - Help me apply jaar review process to my current project
name_zh: "《Journal of the American Academy of Religion》审稿流程"
description_ar: "يُستخدم لفهم كيفية تقييم Journal of the American Academy of Religion (JAAR) للمخطوطة — فرز المحرر المسبق للأهمية الواسعة، والمراجعة مزدوجة التعمية، ومعدل رفض يقارب 90%، وجدول زمني يمتد شهوراً، وقسم مراجعة الكتب المطلوب بالتكليف فقط. يضبط التوقعات ويشكّل المقالة للصمود؛ ولا يتواصل مع المحررين."
description_zh: "说明 JAAR 的稿件评审机制：编辑先筛选题的广泛意义，再进行双盲评审，拒稿率约 90%，审稿周期长达数月，书评栏目只接受约稿；帮助作者建立合理预期并让文章在早期关卡存活，不涉及联系编辑。"
examples_zh:
  - "JAAR 的审稿要多久、拒稿率多高？帮我判断投稿前还要强化什么"
  - "我想给 JAAR 写书评，是直接投还是先联系编辑？"
examples_ar:
  - "استخدم عملية مراجعة JAAR لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة JAAR على مشروعي الحالي"
---

# Review Process (jaar-review-process)

JAAR is highly selective (about **90% of submissions are rejected**) and screens hard **before** peer
review. Knowing the gates lets you avoid the common early deaths and set realistic expectations.

## When to trigger

- Before submitting, to stress-test against JAAR's gates
- Interpreting a decision letter and timeline
- Wondering whether to propose a book review (don't submit unsolicited — see below)

## How JAAR review works

1. **Editorial pre-screening (the first gate).** The editorial office reads **every** submission and
   decides whether to send it out. Two common pre-review outcomes: returned to **reframe** for broad
   significance (if it reads as subfield-only), or advised that **another journal** suits it better.
2. **Double-blind (double-anonymous) review.** Reviewers do not know authors and authors do not know
   reviewers; you submit an **anonymized main document** plus a **separate title page** (see
   `jaar-submission`).
3. **Selectivity.** ~90% rejection; roughly **eight articles per issue / ~32 per year**. Strong,
   field-significant, thesis-driven, method-conscious work clears; description does not.
4. **Timeline.** Plan for a months-long process — up to **six months** to a final decision (an average
   time to first decision around **106 days** was reported as of 2022; 待核实 current figures).
5. **Decisions.** Reject, revise and resubmit, or accept; expect substantive revision for promising work
   (handled in `jaar-revision-and-response`).

## Book reviews (a separate, commissioned track)

- JAAR's **book reviews are commissioned** through the **Book Review Editor**; it does **not** accept
  **unsolicited** reviews and does **not** publish reviews **from graduate students**. Do not plan a
  review submission as an entry point.

## Shape the article to pass

- Make the broad, field-level significance unmistakable in the introduction (avoid the reframing bounce).
- Ensure the essay "has a point" — a contestable thesis, not a survey.
- Show methodological self-awareness and reflexivity; keep it non-confessional.
- Anonymize thoroughly so it can go straight to review.

## Anti-patterns

- A subfield-only framing that triggers the pre-review reframing return
- A descriptive piece with no thesis
- Confessional/advocacy tone that reads as non-scholarly
- Submitting an unsolicited book review (not accepted)
- Expecting a fast decision (the process takes months)

## Output format

```
【Pre-screen risk】broad significance obvious? reframing needed? [Y/N]
【Has a point?】contestable thesis present? [Y/N]
【Method/reflexivity】evident and non-confessional? [Y/N]
【Anonymized】ready for double-blind? [Y/N]
【Expectation】reject / R&R / accept; months-long timeline
【Next】jaar-submission (or jaar-revision-and-response if decided)
```

## The two-gate map of a JAAR decision

A manuscript at the AAR's flagship Oxford University Press journal passes through gates in order; most
deaths happen at Gate 1, before a referee ever sees the file.

| Gate | Who decides | Common failure |
|------|-------------|----------------|
| 1 — Editorial pre-screen | Editorial office | "Reframe for broad significance" or "another journal suits this" |
| 2 — Double-anonymous review | 2+ referees across methods | Split reports; under-theorized; confessional tone |
| 3 — Editor adjudication | Editor | R&R conditions misread as optional |

The takeaway: optimize for Gate 1 first. A brilliant essay that reads as subfield-only never reaches a
referee.

## Worked vignette: predicting the bounce before you submit

An author has "Spirit Possession Among Diaspora Practitioners in Toronto" — a careful ethnography.
Stress-testing it against the gates:

- **Gate 1 read.** The intro opens with community-specific detail and names no stakes beyond the
  community. *Prediction: pre-review return to reframe.* The fix is to lead with what the case teaches
  the field — how it pressures the category "possession" or the insider/outsider problem in fieldwork
  — before the reader meets Toronto.
- **Gate 2 read.** Even reframed, a theorist-referee may call the reflexivity thin and an
  area-referee may want more on liturgical sources; the author pre-empts both via
  `jaar-theory-and-method` and `jaar-sources-and-evidence`.
- **Expectation set.** Plan for a months-long wait and, at best for promising work, an R&R rather
  than an outright accept; route to `jaar-revision-and-response` when the letter arrives.

## Referee-stance patterns and what they signal

- "Significant question, execution uneven" → likely R&R; treat the report as a to-do list.
- "Solid but subfield-bound" → a Gate-1 problem surfacing late; rebuild the field-level stakes.
- "Confessional / advocacy register" → restore analytic distance.

Hedged calibration: a frequently cited figure is roughly **90% rejection** with about **eight articles
per issue**, and one report gave an average time to first decision near 106 days as of 2022. Treat all
such numbers as approximate and period-specific — confirm against the journal's current submission
guidelines, since selectivity and timelines move with editorship and submission volume. Book reviews
remain a separate commissioned track and are not an entry point.

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — pre-screening, double-blind, ~90% rejection, timeline, commissioned reviews
