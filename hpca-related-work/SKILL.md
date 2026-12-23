---
name: "hpca-related-work"
name_ar: "الأعمال ذات الصلة في HPCA"
description: >-
  Use when building an HPCA related-work section: sweeping the HPCA/ISCA/MICRO/ASPLOS record on dblp and IEEE Xplore, writing lineage paragraphs with structural deltas, blinding self-citations without touching the bibliography, and honoring the rule that every reference lists all its authors.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - hpca
  - related
  - work
examples:
  - Use hpca related work for this task
  - Help me apply hpca related work to my current project
name_zh: "HPCA 相关工作"
description_ar: "استخدمه عند بناء قسم الأعمال ذات الصلة في HPCA: مسح سجل HPCA/ISCA/MICRO/ASPLOS على dblp وIEEE Xplore، وكتابة فقرات السلالة مع الفروق البنيوية، وتعمية الاستشهادات الذاتية دون المساس بالمراجع، واحترام قاعدة أن كل مرجع يذكر جميع مؤلفيه."
description_zh: "撰写 HPCA 相关工作：在 dblp 和 IEEE Xplore 上梳理 HPCA/ISCA/MICRO/ASPLOS 的研究脉络，用结构性差异写清传承关系，在保持参考文献不被匿名化的同时处理自引，并遵守每条文献列全作者的规则。"
examples_zh:
  - "帮我按 HPCA 的规则重写相关工作，把我们的方法相对 ISCA、MICRO 最近几篇的结构差异讲清"
  - "HPCA 审稿意见说 related work 像堆引用，帮我梳理成有学术谱系的段落"
examples_ar:
  - "استخدم الأعمال ذات الصلة في HPCA لهذه المهمة"
  - "ساعدني في تطبيق الأعمال ذات الصلة في HPCA على مشروعي الحالي"
---

# HPCA Related Work

Use this to position an HPCA paper against decades of computer-architecture
literature. The bar is a related-work section that reads as a **lineage with
structural deltas**, not a citation pile — and one that respects HPCA's two
bibliography rules: references are never blinded, and every reference lists all of
its authors.

## Sweep the whole architecture record

Architecture ideas recur across four venues and forty years. Search the
**publisher-neutral spine (dblp)** plus **IEEE Xplore**, not a single library:

- dblp HPCA series (`dblp.org/db/conf/hpca/`) for the venue's own line, and the
  ISCA/MICRO/ASPLOS series for cross-venue lineage.
- IEEE Xplore for HPCA's published volumes; ACM DL for the ACM-published siblings.
- The HPCA Test of Time Award list for the load-bearing ancestors of your subfield.

A mechanism you think is new often has a named ancestor at HPCA 2003 or ISCA 2006;
find it before a reviewer does.

## Write lineage, not a pile

Each related-work paragraph should name a prior line, then state the **structural
delta** your paper adds — what changes in the machine or the mechanism, not just that
you are "different." Group by mechanism family, not chronologically.

| Weak related-work move | Stronger HPCA move |
|---|---|
| "Many prefetchers exist [3,7,9,12]." | "History prefetchers [X] cover irregular patterns but issue regardless of bandwidth; we gate on measured utilization." |
| Listing venues and years | Naming the mechanism each prior work uses and where it breaks |
| Omitting a famous ancestor | Citing it and stating the concrete delta |
| Blinding your own prior work out | Citing it in the third person, un-blinded |

## Blind the voice, never the bibliography

Double-blind means the *prose* must not reveal you, but the *references* must stay
intact:

- Cite your own prior work in the **third person** ("Prior work [12] proposed …"),
  never remove it.
- Do not anonymize, omit, or "et al."-abbreviate any reference — HPCA requires each
  reference to list **all** its authors, and a missing citation reads as either a
  gap or a blinding hack.
- Keep acknowledgments and funding out of the submitted version; they return at
  camera-ready.

## The concurrency and preprint question

Recent HPCA guidance asks PC members not to hold arXiv or CAL preprints against a
submission. Position honestly against concurrent work you know of, but do not use a
preprint to claim priority in a way that de-anonymizes you. When a truly concurrent
result exists, name the difference in scope rather than ignoring it.

## Build sequence

```text
1. dblp + IEEE Xplore sweep across HPCA/ISCA/MICRO/ASPLOS for the mechanism family
2. Pull the Test-of-Time ancestors of the subfield
3. Draft one paragraph per mechanism line, each ending in a structural delta
4. Blind self-citations to third person; confirm none were dropped
5. Verify every reference lists all authors (HPCA reject trigger otherwise)
```

## Output format

```text
[Coverage] mechanism families cited / families that exist
[Lineage quality] deltas stated / paragraphs
[Missing ancestor risk] <named prior work not yet cited, or none>
[Blinding] self-cites third-person? bibliography intact? (Y/N)
[Author-list check] every reference lists all authors? (Y/N)
[Top gaps] <ordered>
```

Reopen the current CFP for the preprint policy and the all-authors rule before
finalizing — both are per-edition.
