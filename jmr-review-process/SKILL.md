---
name: "jmr-review-process"
name_ar: "عملية المراجعة — JMR"
description: >-
  Use when understanding how the Journal of Marketing Research (JMR) review process works — initial editorial evaluation and possible desk rejection, double-anonymized review, the EIC-plus-Coeditor domain-routing model, the requirement of two independent reviews to reach a Revise/Accept decision, and how to read a JMR decision letter. Sets expectations; jmr-rebuttal drafts the response.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jmr
  - review
  - process
examples:
  - Use jmr review process for this task
  - Help me apply jmr review process to my current project
name_zh: "《Journal of Marketing Research》审稿流程"
description_ar: "استخدمها لفهم آلية عملية المراجعة في Journal of Marketing Research (JMR) — التقييم التحريري الأولي والرفض المكتبي المحتمل، والمراجعة مزدوجة التعمية، ونموذج توجيه المجالات للمحرر العام والمحرر المشارك، وشرط مراجعتين مستقلتين للوصول إلى قرار مراجعة/قبول، وكيف يُقرأ خطاب قرار JMR. تضبط التوقعات؛ وjmr-rebuttal تصوغ الرد."
description_zh: "弄清《Journal of Marketing Research》（JMR）的评审机制：主编初评与可能的直接拒稿、双匿名评审、主编加共同主编的领域分流模式、需两位独立审稿意见才能做出返修或录用决定，以及如何读懂决定信。"
examples_zh:
  - "JMR 的 EIC 和 Coeditor 是怎么分工分流的？我的稿子会经过几轮评审？"
  - "收到 JMR 决定信，帮我解读编辑和审稿人释放的信号"
examples_ar:
  - "استخدم عملية المراجعة — JMR لهذه المهمة"
  - "ساعدني في تطبيق عملية المراجعة — JMR على مشروعي الحالي"
---

# Understanding the JMR Review Process (jmr-review-process)

## When to trigger

- Before submitting, to set realistic expectations for timing and decisions
- After a decision letter, to interpret what the editor and reviewers are signaling
- You are unsure how JMR routes papers or how many reviews are required
- You want to understand the difference between a desk reject and a post-review reject

## How JMR routing works

JMR uses an **EIC + Coeditor** model. A single **Editor-in-Chief** oversees a panel of **Coeditors** (currently four; the incoming 2026–2029 team has five) who handle manuscripts by **methodological/substantive domain**, alongside **Associate Editors** and an **Editorial Review Board**. This is analogous to INFORMS-style departmental routing, but organized around methodological/substantive domains rather than fixed departments. Practical implication: your domain keywords and article type at submission influence which Coeditor/AE your paper reaches, so choose them to land with an expert in your area. JMR does **not** publish a by-domain routing chart, so treat this routing guidance as a masthead-based inference rather than an official AMA rule.

> Masthead note: Raphael Thomadsen (Washington University in St. Louis) is Editor in Chief (1 July 2026 – 30 June 2029) with five Coeditors — Simon Blanchard, Bryan Bollinger, Elea McDonnell Feit, Katrijn Gielens, Manoj Thomas; his team has handled new manuscripts since 1 April 2026, while Rebecca Hamilton's team finishes revisions of papers it already had (masthead re-verified 2026-11-23). New submissions go to the Thomadsen team.

## The stages

1. **Initial editorial evaluation** — the editor screens for scope, fit, and conformance. Out-of-scope or non-conforming papers can be **desk-rejected without peer review** (e.g., wrong venue, exceeds 50 pages, missing exact-statistics/transparency requirements).
2. **Double-anonymized peer review** — identities of both authors and reviewers are concealed from both parties.
3. **Decision** — to reach a **Revise or Accept** decision, the manuscript requires **two independent reviews**. The editor has final authority and integrates the reviews with their own read.

## Read the decision letter by genre

- **Rigor-bar objections** — "identification is not convincing," "the manipulation is confounded," "report effect sizes / exact p-values," "the instrument is weak." These are often addressable with new analyses, studies, or Web Appendix material.
- **Substance-bar objections** — "the contribution is incremental," "what do we learn?" These are harder; they may require reframing (`jmr-contribution-framing`) or additional studies, not just robustness.
- **Both bars** — JMR's dual standard means a paper can be methodologically clean yet rejected for thin contribution, or interesting yet rejected for weak identification. Diagnose which bar the letter is really about.

## Set expectations

- First-round **accepts are essentially unheard of**; a Revise (R&R) is a strong outcome.
- Expect multiple rounds; reviewers are domain experts who will probe identification, process evidence, and exact-statistics reporting.
- A desk reject is usually about fit or conformance, not a verdict on quality — re-target or fix conformance.

## First 48 hours with the letter

- Read the **editor's** letter twice before opening any review; the editor tells you which concerns
  are pivotal and which are optional — reviewers advise, they do not vote.
- Build a one-line-per-comment inventory tagged *rigor* / *substance* / *exposition* before deciding
  anything. An R&R that looks brutal often reduces to two pivotal asks plus exposition cleanup.
- Note where reviewers conflict; conflicts are resolved by the editor's framing, and flagging a
  genuine conflict explicitly in the eventual response is legitimate, not evasive.
- Resist drafting responses now — that is `jmr-rebuttal`'s job, and it starts only after the
  revision plan (new analyses, new studies, reframing) actually exists.

## Anti-patterns

- Treating a desk reject as a content verdict (it is usually scope/fit/format).
- Reading only the reviews and ignoring the **editor's** framing of which concerns are pivotal.
- Assuming one enthusiastic review is enough — two independent reviews gate Revise/Accept.

## Output format

```text
[Target] JMR
[Decision] desk-reject / reject / R&R / minor
[Routing] likely Coeditor/AE domain
[Pivotal bar] rigor / substance / both
[Editor's framing] key asks ...
[Tractability] addressable via analysis/studies vs. reframe
[Next skill] jmr-rebuttal (if R&R)
```

## Resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md)
- [`../../resources/external_tools.md`](../../resources/external_tools.md)
