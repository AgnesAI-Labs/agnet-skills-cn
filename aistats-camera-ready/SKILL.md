---
name: "aistats-camera-ready"
name_ar: "النسخة النهائية AISTATS"
description: >-
  Use when preparing accepted AISTATS papers for PMLR camera-ready submission, covering the 9-page final body, two-column layout reflow, author de-anonymization, proceedings forms, metadata, final appendix handling, registration, in-person presentation obligations, and public artifact release.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aistats
  - camera
  - ready
examples:
  - Use aistats camera ready for this task
  - Help me apply aistats camera ready to my current project
name_zh: "AISTATS 最终版准备"
description_ar: "يُستخدم عند إعداد أوراق AISTATS المقبولة لتقديم النسخة النهائية إلى PMLR، ويغطي متنًا نهائيًا من 9 صفحات، وإعادة تدفق التخطيط بعمودين، وإزالة إخفاء هوية المؤلفين، ونماذج الوقائع، والبيانات الوصفية، والتعامل النهائي مع الملحق، والتسجيل، والتزامات العرض الحضوري، وإصدار المخرجات العام."
description_zh: "AISTATS 录用后准备 PMLR 最终版：把 9 页正文改成双栏排版、解除作者匿名、填写 proceedings 表单和元数据、处理最终附录、会议注册与现场报告义务，并公开发布研究制品。"
examples_zh:
  - "AISTATS 录用了，帮我检查 PMLR camera-ready 的九页正文和去匿名清单"
  - "最终版需要把作者信息、致谢和代码链接都补回去，还要填哪些注册和声明？"
examples_ar:
  - "استخدم النسخة النهائية AISTATS لهذه المهمة"
  - "ساعدني في تطبيق النسخة النهائية AISTATS على مشروعي الحالي"
---

# AISTATS Camera Ready

Use this after acceptance. Reopen the current AISTATS camera-ready instructions, PMLR author
kit, registration page, presentation policy, and OpenReview decision email before advising
authors.

## Camera-ready audit

- Convert the anonymous submission to the public proceedings version: names, affiliations,
  acknowledgements, funding, code/data links, and author metadata.
- Apply the current final-page limit. AISTATS 2027 allows a 9-page camera-ready body,
  excluding references, the AI Use Statement, the reproducibility checklist, and appendices;
  switch to author–year citations and include the completed checklist. The 2027
  camera-ready deadline was still "to be announced" on 2026-11-23.
- Check PMLR formatting, title/abstract metadata, author order, bibliography, appendix
  placement, and any required release or copyright forms.
- Resolve reviewer and meta-review concerns without changing the accepted contribution beyond
  normal camera-ready clarification.
- Prepare public artifacts: repository, data, model checkpoints, environment files, and
  archival links after anonymity no longer matters.
- Confirm registration and presentation obligations. AISTATS 2027 (Montréal, May 3–6,
  2027) expects at least one author of each accepted paper to register and present in
  person, with exceptions only for travel emergencies or visa issues. The author list
  cannot change after the abstract deadline, even now; only the order may.

## PMLR two-column reflow

- AISTATS proceedings use a two-column PMLR layout; switching the style file from anonymous
  to accepted mode changes spacing, so recheck every page break, figure placement, and table
  width after the flip.
- Wide theorem environments, long display equations, and multi-panel rate plots often need
  full-width spans; verify nothing is clipped at column boundaries.
- Material that fit the submission body can overflow once the author block, acknowledgements,
  and funding lines are added; the extra camera-ready page usually absorbs this, but confirm
  rather than assume.
- Keep theorem, assumption, and equation numbering identical to the reviewed version so the
  meta-review and discussion record remain traceable to the final text.

## De-anonymization sweep

- Restore the author block, acknowledgements, grants, and any contribution statements the
  anonymous version stripped.
- Rewrite self-citations into natural first-person form where it improves clarity.
- Replace anonymized repository placeholders with the public, licensed, citable archive and
  test every link from a logged-out browser.

## Worked example: integrating a reviewer fix

The meta-review asked that a bounded-noise assumption move from the appendix into the main
text. Camera-ready move: add the assumption to the theorem statement, one justification
sentence, and a pointer to the appendix discussion — without strengthening the result into
something the reviewers never evaluated.

## Hedged logistics

- Registration pricing, copyright-form mechanics, and exact camera-ready dates change every
  cycle; confirm against the decision email and the current proceedings instructions.

## Output format

```text
[Camera-ready status] Ready / Needs fixes / Blocked
[Final package] <PDF/source/bib/metadata/PMLR forms/artifacts>
[Policy checks] <page/authors/presentation/registration/artifact release>
[Reviewer-change map] <concern -> final edit>
[Remaining owner] <person -> task>
```
