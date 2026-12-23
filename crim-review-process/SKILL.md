---
name: "crim-review-process"
name_ar: "عملية مراجعة علم الجريمة"
description: >-
  Use to understand how Criminology (ASC / Wiley) evaluates a manuscript — blinded/anonymized peer review, editorial screening, the typical reject / major-revision / minor-revision / accept outcomes, and what expert reviewers weigh in this interdisciplinary, theory-forward field. Sets expectations and shapes the paper to survive review; it does not contact editors.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - crim
  - review
  - process
examples:
  - Use crim review process for this task
  - Help me apply crim review process to my current project
name_zh: "《Criminology》审稿流程"
description_ar: "استخدمه لفهم كيفية تقييم Criminology ‏(ASC / Wiley) للمخطوطة — مراجعة الأقران المعماة/المجهولة، والفرز التحريري، والنتائج النموذجية رفض / مراجعة كبرى / مراجعة صغرى / قبول، وما يزنه المراجعون الخبراء في هذا المجال متعدد التخصصات المتقدم نظرياً. يضع التوقعات ويشكل الورقة لتصمد أمام المراجعة؛ ولا يتواصل مع المحررين."
description_zh: "说明 Criminology 如何评审稿件：双匿名评审、编辑初筛、拒稿/大修/小修/录用的决定类别，以及这一跨学科、理论优先领域的专家审稿人看重什么，帮助投稿前预判风险。"
examples_zh:
  - "帮我按 Criminology 审稿人看重的理论贡献预检稿件"
  - "Criminology 的编辑初筛和双匿名审稿流程是怎样的？"
examples_ar:
  - "استخدم عملية مراجعة علم الجريمة لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة علم الجريمة على مشروعي الحالي"
---

# Review Process (crim-review-process)

Knowing how *Criminology* screens and decides lets you pre-empt failure modes before submitting. The
journal uses **double-anonymized** review (anonymized main document + separate title page) and is
handled by the ASC/Wiley editorial team for an interdisciplinary, theory-forward field. As of
2026-06-22, **Chris Sullivan is Interim Editor** (leadership changed Sept 12, 2025; permanent
2027-2031 editor search ongoing) — re-check the live ASC/Wiley masthead before submission, since the
interim status is in flux.

## When to trigger

- Before submitting, to stress-test against likely rejection grounds
- Interpreting a decision letter and setting expectations
- Understanding what expert reviewers in criminology weigh
- Deciding whether to revise-and-resubmit or send elsewhere

## How Criminology review works

1. **Double-anonymized review.** Reviewers assess an **anonymized main document**; a **separate title
   page** carries author identities. Anonymize accordingly (see `crim-submission`).
2. **Editorial screening first.** Editors screen for fit and quality before sending out for review.
   Papers that are out of scope, atheoretical, better suited to a sister journal (*Criminology & Public
   Policy* for policy evaluation), or methodologically unsound can be returned without full review.
3. **Expert external review.** Papers passing screening go to reviewers chosen for theory and method;
   criminology reviewers probe identification, the dark figure, model choice, and theoretical payoff.
4. **Decision categories.** Typically **reject**, **revise and resubmit** (major/minor), or **accept**;
   a strong paper usually goes through at least one major revision. Treat labels as editor-governed and
   interpret them from the decision letter.
5. **One submission at a time.** Submission is treated as a commitment to publish in *Criminology*;
   simultaneous submission elsewhere is not allowed.

## What criminology reviewers reward (shape the paper to pass)

- A clear **theoretical contribution** and an explicit mechanism (avoids "descriptive / atheoretical").
- Correct handling of **crime measurement** (dark figure, UCR vs. NIBRS vs. NCVS vs. self-report).
- **Within- vs. between-person** discipline in life-course claims; appropriate count/survival/trajectory models.
- Engagement with the **relevant theoretical literature** across the field's disciplines.
- A reproducible analysis and a credible data-availability path (see `crim-data-and-transparency`).

## Anti-patterns

- Sending a program-evaluation/policy paper better fit for *Criminology & Public Policy*
- A bare crime correlation with no theory (screening risk)
- Ignoring measurement validity or the dark figure
- Simultaneous submission to another journal (prohibited)
- Expecting acceptance without a revision round

## Decision-letter decoder (set realistic expectations)

The exact category labels are set by the editors, but the common reads map as follows. A first major
revision is the modal good outcome at the ASC flagship, not a near-miss.

| Letter signal | What it usually means | Your move |
|---------------|-----------------------|-----------|
| Reject after review | one fatal flaw (ID, theory, or measurement) | reframe or re-route, do not re-submit unchanged |
| Major revision | promising, but identification or theory needs work | accept the load; see crim-rebuttal |
| Minor revision | contribution accepted, polish remaining | tighten exhibits and prose |
| Desk return | scope/fit or atheoretical | back to crim-topic-selection |

## Review-risk pass for Criminology

Treat this skill as an executable review pass, not a prose hint. First lock the crime/justice process, measurement validity, research design, and policy consequence; then judge whether the current manuscript answers the venue's real reader: criminology reviewers who expect theory-linked crime, justice, or harm mechanisms plus transparent measurement.

- **Do the pass:** Turn probable reviewer objections into a ledger with response evidence, manuscript location, and the decision-maker who must be convinced first.
- **Return a ledger:** give `claim / evidence / risk / manuscript location` rows, so the next agent can edit rather than rediscover the issue.
- **Sibling guard:** compare against Justice Quarterly for applied justice, Journal of Quantitative Criminology for methods focus, Social Problems for broader sociological framing; if a sibling owns the contribution, recommend re-routing before polishing format.
- **Stop condition:** do not give submission-ready advice until the pack's `resources/official-source-map.md` has been checked for volatile rules and the manuscript has one concrete fix for the largest venue-specific risk.

## Output format

```
【Screening check】scope / theory / right-journal / method — any red flags?
【Theoretical payoff】clear contribution? [Y/N]
【Measurement】crime construct + dark figure handled? [Y/N]
【Literature engaged】incl. cross-discipline theory? [Y/N]
【Realistic outcome】reject / R&R (major|minor) / (rare) accept
【Next】crim-submission (or crim-rebuttal if decided)
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — review model, editor sources, decision norms, sister-journal distinction
