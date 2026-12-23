---
name: "phg-workflow"
name_ar: "سير عمل PiHG"
description: >-
  Use when starting or navigating any Progress in Human Geography (PiHG) manuscript and you need the entry point. Routes to the right sub-skill based on lifecycle stage and whether the piece is a free-standing review article or a commissioned Progress Report. It dispatches; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - phg
  - workflow
examples:
  - Use phg workflow for this task
  - Help me apply phg workflow to my current project
name_zh: "《Progress in Human Geography》项目流程"
description_ar: "استخدمه عند بدء أي مخطوطة لـ Progress in Human Geography (PiHG) أو التنقل فيها والحاجة إلى نقطة الدخول. يوجّه إلى المهارة الفرعية الصحيحة بحسب مرحلة دورة الحياة وما إذا كان العمل مقال مراجعة مستقلًا أم تقرير تقدم (Progress Report) بتكليف. يوزّع؛ ولا يصوغ المحتوى."
description_zh: "《Progress in Human Geography》（PiHG）稿件的入口路由：按写作阶段以及稿件是自由投稿综述还是受约的 Progress Report 类型，指向对应的 phg-* 子技能，确保文章是综合性、设定议程的综述而非实证研究。"
examples_zh:
  - "我刚要开始写 Progress in Human Geography 的稿子，该从哪个技能入手"
  - "帮我判断我这是在写 PiHG 的自由综述还是 Progress Report，并安排下一步"
examples_ar:
  - "استخدم سير عمل PiHG لهذه المهمة"
  - "ساعدني في تطبيق سير عمل PiHG على مشروعي الحالي"
---

# PiHG Workflow Router (phg-workflow)

The orchestrator for a *Progress in Human Geography* submission. Figure out the stage and the **genre**,
then send the user to the matching skill. PiHG is the discipline's **review and theory flagship** — the
router's first job is to make sure the piece is a **synthetic, agenda-setting review**, not an empirical
study wearing a review's clothes. **PiHG does not publish empirical results or detailed cases.**

## When to trigger

- Starting a new PiHG piece and unsure where to begin
- Mid-project and unsure which skill applies next
- Deciding whether you are writing a **review article** (open submission) or a **Progress Report** (commissioned)
- Unsure whether the topic is *review-worthy* at all (route to `phg-topic-selection`)
- Returning with a decision letter (route to `phg-rebuttal`)

## First question: is this even a PiHG piece?

Run the fit gate before routing anywhere else.

| Check | Pass condition | Route if it fails |
|-------|----------------|-------------------|
| Not empirical | The core is an argument about a **literature**, not new data or a single case | this is the wrong journal — stop |
| Review-worthy | The literature is **large, live, and contested**, with real stakes | `phg-topic-selection` |
| Has an intervention | You can name what the field is getting wrong and how you re-order it | `phg-critical-intervention` |
| Synthetic | The sources add up to **one argument**, not a list | `phg-argument-synthesis` |

If "not empirical" fails — the piece would be unchanged if you deleted the argument and kept the data —
PiHG is the wrong venue; consider an empirical geography journal instead.

## Second question: which genre?

| Genre | What it is | Route |
|-------|-----------|-------|
| **Review article** | Free-standing, unsolicited critical review (~4,000–8,000 words) | full default order below |
| **Progress Report** | **Commissioned** critical survey of a sub-field's recent work | same craft, but scope to the report's remit; confirm with the editor |
| **PiHG Lecture / commentary** | Invited; formats vary | confirm current practice on the SAGE page (`phg-submission`) |

Progress Reports are **invited by the editors** — you cannot submit one cold. If you have a report
commission, the same skills apply, scoped to the agreed remit.

## Routing map (stage → skill)

```text
Is the topic review-worthy?        → phg-topic-selection
What concept organizes it?         → phg-theory-building
Where does it sit in the field?    → phg-literature-positioning
Do the sources add to one arg?     → phg-argument-synthesis
What is the critical move?         → phg-critical-intervention
What is the forward agenda?        → phg-contribution-framing
Do the exhibits do synthesis?      → phg-tables-figures
Does it read as PiHG?              → phg-writing-style
Ready to submit?                   → phg-submission
How will it be judged?             → phg-review-process
Got an R&R / decision?             → phg-rebuttal
```

## Default order

`topic-selection → theory-building → literature-positioning → argument-synthesis → critical-intervention →
contribution-framing → tables-figures → writing-style → submission → review-process → rebuttal`

Iterate: most essays loop theory ↔ synthesis ↔ intervention several times before writing-style.

## Anti-patterns

- Treating PiHG as a place to publish an empirical study "framed as a review" — it is not
- Writing an annotated bibliography and calling it a review (no cumulative argument)
- Submitting something billed as a Progress Report without a commission
- Reviewing a settled, niche literature with no live debate or stakes
- Overrunning the short (~8,000-word inclusive) cap because a review "needs to be comprehensive"

## Output format

```
【Genre】review article / Progress Report (commissioned) / lecture-commentary
【Stage】topic / theory / positioning / synthesis / intervention / framing / exhibits / writing / submit / review / rebut
【Fit gate】not-empirical? review-worthy? has-intervention? synthetic? [Y/N each]
【Route to】phg-<skill>
【Why】one line
【Then】the next skill after that
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — systematic-review, bibliometric, and reference tooling for building a corpus
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official SAGE/PiHG URLs behind every fact in this pack
