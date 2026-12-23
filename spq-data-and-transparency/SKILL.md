---
name: "spq-data-and-transparency"
name_ar: "البيانات والشفافية في SPQ"
description: >-
  Use when preparing the data, materials, and transparency posture for a Social Psychology Quarterly (SPQ) manuscript. SPQ ENCOURAGES sharing data, code, and materials but does NOT require it, and willingness to share has no impact on acceptance; the journal follows the ASA data-sharing norm and Code of Ethics. Covers quantitative and qualitative/interpretive transparency and confidentiality. Prepares the posture; it does not invent requirements.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - spq
  - data
  - transparency
examples:
  - Use spq data and transparency for this task
  - Help me apply spq data and transparency to my current project
name_zh: "《Social Psychology Quarterly》数据与透明度"
description_ar: "استخدمه عند إعداد البيانات والمواد وموقف الشفافية لمخطوطة في Social Psychology Quarterly (SPQ). تشجّع SPQ مشاركة البيانات والشيفرة والمواد لكنها لا تشترطها، ولا يؤثر الاستعداد للمشاركة على القبول؛ وتتبع المجلة معيار ASA لمشاركة البيانات ومدونة الأخلاقيات. يغطي شفافية الكمي والنوعي/التفسيري والسرية. يجهّز الموقف؛ ولا يختلق متطلبات."
description_zh: "准备《Social Psychology Quarterly》（SPQ）的数据、材料和透明度安排：该刊鼓励但不强制共享，是否公开分享不影响录用，遵循 ASA 数据共享规范和伦理准则，分别处理定量与定性材料的保密与匿名。"
examples_zh:
  - "SPQ 不强制公开数据，帮我写一份合适的数据与材料可用性声明"
  - "帮我检查定性访谈材料的匿名和保密安排是否符合 SPQ 透明度要求"
examples_ar:
  - "استخدم البيانات والشفافية في SPQ لهذه المهمة"
  - "ساعدني في تطبيق البيانات والشفافية في SPQ على مشروعي الحالي"
---

# Data & Transparency (spq-data-and-transparency)

SPQ's posture is deliberately different from open-data-mandate journals. It **encourages** researchers to
make data, code, and materials available, but **this is not a requirement**, and **willingness to publicly
release data and materials has no impact on the likelihood of acceptance**. The journal recognizes that not
all areas of social psychology — especially ethnographic and interview work — can share data practically
or ethically. Transparency at SPQ means clear documentation and honoring the **ASA data-sharing norm**,
not a verified replication gate.

## When to trigger

- Deciding what data/code/materials to share, and how to describe your transparency posture
- Confidential or sensitive data (fieldnotes, interview transcripts, restricted survey data)
- A reviewer asked about materials, measures, or replicability
- Writing the data-availability and ethics language

## What SPQ actually asks (verify current wording on the policy page)

1. **Encouraged, not required.** SPQ encourages open data, code, and materials so others can review and
   use them — but does not require it, and **non-sharing does not lower acceptance odds**. Do not write as
   if it were a gate; do not over-claim "open" materials you cannot release.
2. **ASA data-sharing norm.** As a regular practice, sociologists share data and documentation as part of
   a research plan and **generally make data available after a project's completion or major
   publications**, except where proprietary agreements preclude it or where **confidentiality of
   participants cannot otherwise be protected** (e.g., fieldnotes, detailed ethnographic interviews).
3. **Quantitative materials (if shared).** Data, code, and documentation sufficient to regenerate reported
   results: master script + README + pinned versions + seeds + scale items.
4. **Qualitative / interpretive transparency.** You generally **cannot** share raw fieldnotes or interview
   transcripts; instead document the analytic process — sampling/site logic, coding scheme, and enough
   excerpts for readers to judge — and protect participant confidentiality.

## Confidentiality & ethics

- Protect participants: de-identify, aggregate, or withhold where re-identification is a risk.
- Honor IRB/consent terms and any data-provider restrictions; say so plainly if data cannot be shared.
- Submitting the same manuscript elsewhere while under SPQ review is unethical; flag prior appearance of
  significant findings.

## Good-practice checklist (not a mandate)

- [ ] Decide and state a clear, honest **data-availability posture** (what you can/can't share and why)
- [ ] If sharing quantitative materials: master script regenerates tables/figures; README; seeds; pinned versions
- [ ] If interpretive: document sampling/site logic and coding; provide representative excerpts; protect confidentiality
- [ ] Scale items / measures documented (in text or supplementary materials)
- [ ] Ethics/IRB and confidentiality handled per ASA Code of Ethics
- [ ] Preregistration linked (anonymized) where you used it — useful but not required

## Anti-patterns

- Writing as though SPQ mandates open data, or implying sharing buys acceptance (it does not)
- Claiming data are "available" when consent/confidentiality actually preclude release
- No documentation of measures or analytic procedure at all
- Exposing participant identities to perform "transparency"
- Treating qualitative transparency as impossible and so documenting nothing

## Output format

```
【Posture】what data/code/materials will (or will not) be shared, and why
【Encouraged-not-required understood?】[Y/N]
【Quantitative (if shared)】master script + README + seeds + measures? [Y/N/NA]
【Qualitative transparency】sampling/coding documented + confidentiality protected? [Y/N/NA]
【Ethics/IRB + ASA norm honored】[Y/N]
【Next】spq-review-process
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reproducibility tooling and CAQDAS for documented interpretive work
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — SPQ data-and-materials statement + ASA data-sharing policy
