---
name: "misq-rebuttal"
name_ar: "الرد على المحكّمين في MISQ"
description: >-
  Use after a MIS Quarterly revision decision to plan the revision and draft the point-by-point response — prioritizing the Senior Editor's letter, addressing tradition-specific rigor concerns (identification, validity/CMB, artifact evaluation, trustworthiness), updating the transparency materials, and keeping the revised manuscript within its page limit. Drafts the response after the manuscript is actually revised; interpret the decision first with misq-review-process.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - misq
  - rebuttal
examples:
  - Use misq rebuttal for this task
  - Help me apply misq rebuttal to my current project
name_zh: "《MIS Quarterly》审稿回复"
description_ar: "استخدمه بعد قرار مراجعة من MIS Quarterly لتخطيط المراجعة وصياغة الرد النقطة بنقطة — إعطاء الأولوية لخطاب المحرر الأول، ومعالجة مخاوف الصرامة الخاصة بكل تقليد (التحديد، الصلاحية/CMB، تقييم القطع الأثرية، الموثوقية)، وتحديث مواد الشفافية، وإبقاء المخطوطة المراجعة ضمن حد صفحاتها. يصوغ الرد بعد مراجعة المخطوطة فعلاً؛ فسّر القرار أولاً عبر misq-review-process."
description_zh: "收到 MISQ 修改决定后先规划修订、再起草逐条回复信：以高级编辑信中的优先级为纲，回应行为、设计科学、经济学和质性研究各自的严谨性关切（识别、效度与共同方法偏差、产物评估、可信度），更新透明度材料并守住页数限制。"
examples_zh:
  - "MISQ 给了 major revision，帮我按高级编辑的意见排出修改优先顺序并写逐条回复"
  - "审稿人要求补充共同方法偏差检验和稳健性，帮我改写稿子并起草 response letter"
examples_ar:
  - "استخدم الرد على المحكّمين في MISQ لهذه المهمة"
  - "ساعدني في تطبيق الرد على المحكّمين في MISQ على مشروعي الحالي"
---

# Rebuttal & Response Letter (misq-rebuttal)

## When to trigger

- You received a major/minor revision (or a reject-and-resubmit) from MISQ
- You have read the decision with misq-review-process and revised the manuscript
- You need a point-by-point response that the Senior Editor and reviewers can audit

## Revise first, then write the response

Do not draft the response letter before the manuscript is actually revised. The response is a map to real changes, not a promise of them. For each point, the revision in the manuscript comes first; the letter then points to where and how.

## Anchor the revision in the SE letter

The **Senior Editor owns the decision**, so the SE's letter sets priorities. Build a triage table: SE-elevated concerns first, then AE and reviewer points, flagging where reviewers conflict. Resolve conflicts in the direction the SE signaled, and say so explicitly when you do.

## Address rigor in the currency of your tradition

| Concern raised | A persuasive MISQ response... |
|----------------|-------------------------------|
| **Behavioral** validity / common-method bias | Adds procedural evidence, a marker/method-factor test, or shows interactions survive — not just a Harman test |
| **Economics** identification | Adds placebo/event-study evidence, alternative specifications, sensitivity to the key assumption |
| **Design science** evaluation | Adds baselines, ablations, or a field/expert evaluation tying results to design propositions |
| **Qualitative** trustworthiness | Strengthens the data structure, audit trail, and representative evidence |

## Update the transparency materials

Reviewers often probe replicability. Update the genre-appropriate transparency package — design/data/analysis documentation plus **procedures and/or code sufficient for replication** — and note in the letter what you added. Where badges or the AIS Transactions on Replication Research collaboration apply, mention them.

## Mind the page limit in the revision

Adding analyses and clarifications grows the manuscript, but the page limit still **counts everything** and over-length revisions are returned. Offsetting cuts (tighter framing, consolidated exhibits) are part of the revision, not an afterthought — and supplementary materials remain discouraged.

## Write a clean, auditable response

- Quote each comment, then give your response and point to the changed page/section.
- Be specific and gracious; disagree only with evidence and a clear rationale, and only when the SE has not already settled the point.
- Summarize the major changes at the top so the SE can see the arc quickly.
- Keep the manuscript anonymized if the revision is still under double-anonymous review.

## Checklist

- [ ] Manuscript revised before the letter was drafted
- [ ] SE-elevated points addressed first; reviewer conflicts resolved per the SE's signal
- [ ] Tradition-specific rigor concern answered in its proper currency
- [ ] Transparency materials updated and referenced
- [ ] Revised manuscript still within its category page limit; anonymity preserved
- [ ] Every comment quoted, answered, and cross-referenced to a change

## Anti-patterns

- Drafting the response before making the changes.
- Treating all reviewers as equal and ignoring the SE's prioritization.
- Answering an identification or evaluation concern with rhetoric instead of new evidence.
- Letting the revision balloon past the page limit by bolting on appendices.

## Output format

```
【Decision being answered】major / minor / reject-and-resubmit
【SE-first triage】ranked changes made
【Rigor responses】behavioral / economics / design science / qualitative evidence added
【Transparency update】procedures/code refreshed: yes
【Length & anonymity】within limit; anonymized: yes
【Response letter】point-by-point, cross-referenced: ready
```
