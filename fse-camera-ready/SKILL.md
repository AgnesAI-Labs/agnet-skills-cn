---
name: "fse-camera-ready"
name_ar: "النسخة النهائية لـ ESEC/FSE"
description: >-
  Use when preparing an accepted ESEC/FSE paper for its PACMSE camera-ready, covering de-anonymization, the ACM Primary Article Template and PACMSE journal metadata (DOI, ORCID, CCS concepts), integrating reviewer-required changes without scope creep, permanentizing the Data Availability links, and the ACM artifact-badge handoff.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - fse
  - camera
  - ready
examples:
  - Use fse camera ready for this task
  - Help me apply fse camera ready to my current project
name_zh: "ACM FSE 最终版准备"
description_ar: "استخدمه عند تحضير ورقة ESEC/FSE المقبولة لنسختها النهائية في PACMSE، ويغطي إزالة المجهولية، وقالب ACM Primary Article Template وبيانات PACMSE الوصفية (DOI، ORCID، مفاهيم CCS)، ودمج التغييرات المطلوبة من المراجعين دون تضخيم النطاق، وتثبيت روابط توفر البيانات، وتسليم شارة آثار ACM."
description_zh: "准备 ESEC/FSE 录用论文的 PACMSE 最终版：恢复作者与致谢完成去匿名、套用 ACM Primary Article Template 和 PACMSE 期刊元数据，整合审稿要求但不扩大范围，并永久化数据可用性链接与衔接 artifact 徽章。"
examples_zh:
  - "FSE 论文录用了，帮我检查 PACMSE camera-ready 的去匿名和 ACM 模板要求"
  - "FSE 最终版要补 DOI、ORCID、CCS 概念并把数据链接永久化，怎么弄？"
examples_ar:
  - "استخدم النسخة النهائية لـ ESEC/FSE لهذه المهمة"
  - "ساعدني في تطبيق النسخة النهائية لـ ESEC/FSE على مشروعي الحالي"
---

# FSE Camera Ready

Use this after acceptance. FSE research papers are published as **PACMSE journal articles**, so the
camera-ready is a journal production step, not just a formatting pass. Reopen the current PACMSE
author instructions, the decision email, and the artifact-track and registration pages before
advising.

## Camera-ready audit

- **De-anonymize completely:** restore the author block, affiliations, acknowledgements, funding,
  and the real tool and repository names that heavy double-anonymity forced you to hide.
- **Apply the final format:** the ACM Primary Article Template, within the current page budget,
  with the camera-ready allowances the acceptance letter states.
- **Complete PACMSE journal metadata:** title/abstract, author order, ORCIDs, ACM CCS concepts and
  keywords, and the DOI-bearing citation once assigned. Journal metadata errors are harder to fix
  after publication than conference ones.
- **Integrate reviewer-required changes** from the reviews and any Major Revision faithfully —
  without strengthening claims beyond what was evaluated.
- **Permanentize open science:** replace every anonymized artifact link with a public, licensed,
  DOI-issuing archive, and update the Data Availability statement to point at it.
- **Settle open access:** if no author is at an ACM Open institution, arrange the APC or a waiver
  (subsidized 2027 rates USD500 ACM/SIG members, USD750 non-members). The author list and title
  cannot change from the submitted version without track-chair approval.
- **Confirm registration and presentation:** authors are strongly encouraged to present, but the
  FSE 2027 call says attendance is not mandatory for publication; non-presenting authors need not
  register.

## De-anonymization sweep

| Anonymized at submission | Restore at camera-ready | Watch for |
|---|---|---|
| Author block, affiliations, ORCID | Full, correctly ordered | Wrong author order breaks the DOI citation |
| Tool / system name | Real name throughout text, figures, artifact | A leftover placeholder name in a caption |
| Acknowledgements, funding | Restored | Grant numbers required by funders |
| Self-citations (third person) | Natural first-person where it aids clarity | Over-correcting and double-citing |
| Artifact link | Public archive DOI | The old anonymized URL surviving in a footnote |

## PACMSE production checks

```text
[Template]   ACM Primary Article Template, current revision; no manual margin/font edits
[Metadata]   title, abstract, authors+ORCID, CCS concepts, keywords all entered and matching PDF
[References] complete, consistent; DOIs where available; within the reference-page allowance
[Figures]    vector where possible; readable in print; captions self-contained
[Rights]     ACM e-rights/copyright form completed; correct rights statement on the first page
[Links]      every Data Availability and artifact link resolves from a logged-out browser
```

## Worked example: integrating a Major Revision fix

The reviewers required moving a construct-validity threat from a footnote into the main text and
adding the held-out-project result. Camera-ready move: place the threat in the threats section with
one bounding sentence, add the promised table with its effect sizes, restore the real tool name in
that table, and point the Data Availability statement at the now-public artifact — without
expanding the claim the reviewers accepted.

## Artifact-badge handoff

The camera-ready and the artifact evaluation are separate deadlines. Do not wait for the artifact
result to finalize the paper, but do make the paper's Data Availability statement consistent with
the badges you are pursuing (Available at minimum; Functional/Reusable/Reproduced if the track
grants them). Add the badge acknowledgement only per the current instructions.

## Hedged logistics

- Page allowances, metadata fields, rights-form mechanics, and exact camera-ready dates change each
  cycle; confirm against the decision email and current PACMSE instructions rather than a prior
  year.

## Output format

```text
[Camera-ready status] ready / needs fixes / blocked
[De-anonymization] author block / tool name / acks / links restored? yes/no
[PACMSE metadata] ORCID / CCS / keywords / rights form complete? yes/no
[Reviewer-change map] <required change -> final edit, no scope creep>
[Open science] anonymized links replaced by DOI archive? yes/no
[Remaining owner] <person -> task>
```
