---
name: "ijcai-supplementary"
name_ar: "مواد IJCAI التكميلية"
description: >-
  Use when preparing IJCAI or IJCAI-ECAI supplementary material, technical appendices, ZIP files, proofs, derivations, data, source code, and resubmission files under deadline, format, size, anonymity, and reviewer-discretion constraints.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ijcai
  - supplementary
examples:
  - Use ijcai supplementary for this task
  - Help me apply ijcai supplementary to my current project
name_zh: "IJCAI 补充材料"
description_ar: "استخدمه عند إعداد المواد التكميلية لـ IJCAI أو IJCAI-ECAI، والملاحق التقنية، وملفات ZIP، والإثباتات، والاشتقاقات، والبيانات، والكود المصدري، وملفات إعادة التقديم ضمن قيود الموعد والتنسيق والحجم والتعمية وتقدير المراجع."
description_zh: "按 IJCAI、IJCAI-ECAI 的截止时间、格式、大小、匿名和审稿人自选阅读规则准备补充材料、技术附录、ZIP 文件、证明、数据、源码和重投文件，并区分技术附录与重投文件。"
examples_zh:
  - "帮我整理 IJCAI 的补充材料，把技术附录和重投文件分开"
  - "IJCAI 补充附录的格式、大小和匿名要求是什么，帮我检查一下"
examples_ar:
  - "استخدم مواد IJCAI التكميلية لهذه المهمة"
  - "ساعدني في تطبيق مواد IJCAI التكميلية على مشروعي الحالي"
---

# IJCAI Supplementary

Use this when assembling or auditing IJCAI supplementary material. Reopen the current CFP and
submission-process page because deadlines, file types, and size limits are cycle-specific.

## Supplement plan

- Separate the Technical Appendix from the Resubmission File. Do not mix prior-review
  material into the technical supplement.
- Keep the main paper self-contained; reviewers may choose not to read the appendix.
- Submit the supplement (and any resubmission file the current rules require) by the
  full-paper deadline. IJCAI 2027 lists "Full paper, including appendix" for January 11,
  2027, with no separate later supplement deadline.
- Respect file type and size rules. IJCAI 2027 allows up to 50MB of supplementary
  material in PDF or ZIP format (verified 2026-11-23).
- Anonymize every file, archive name, directory name, path, metadata field, license header,
  screenshot, notebook output, and URL.
- Verify that ZIPs open, contain deterministic paths, and do not include cache files, hidden
  OS files, credentials, API keys, or large irrelevant artifacts.

## Placement decision: body, appendix, or ZIP

IJCAI reviewers may never open the supplement, so placement is a scoring decision. Sort each
artifact before assembling.

| Artifact | Where it belongs | Why |
| --- | --- | --- |
| Theorem statement, main result table | 7-page body | Load-bearing; reviewers must see it without the supplement |
| Full proof, extra derivations | Technical Appendix | Supports credibility but not required reading |
| Hyperparameter grids, full per-domain tables | Technical Appendix | Detail that would crowd the body |
| Runnable code, simulator, instance generator | Code/data ZIP | Reproducibility evidence reviewers may sample |
| Prior reviews and rejected version | Resubmission File only, if the current cycle asks for one (2026 did; 2027 pages are silent) | Must stay out of the technical supplement |

## Worked vignette: a planning paper's split

A planning paper has a soundness theorem, a 40-domain coverage table, and a planner
implementation. Decision: the theorem statement and a condensed coverage summary stay in the
body; the proof and the full 40-domain table go to the Technical Appendix; the planner plus a
deterministic instance generator and seeds go in the ZIP; nothing from a prior IJCAI rejection
goes anywhere except the Resubmission File. This keeps the paper self-contained while giving a
skeptical search/planning reviewer a re-runnable artifact.

## Reviewer pushback and the venue-specific fix

- "Had to open the ZIP to understand the method." Move the missing protocol into the body; the
  appendix should deepen, not define, the contribution.
- "Appendix mixes in old reviews." Separate them into the Resubmission File; mixing risks an
  anonymity or policy flag.
- "Archive would not open or had absolute paths." Re-zip with relative deterministic paths and
  strip OS and cache files before the full-paper deadline, since there is no later upload.

## Output format

```text
[Supplement status] Ready / Needs fixes / Not ready
[Files] <technical appendix / code-data zip / resubmission file>
[Deadline coupling] <same as full paper? source needed>
[Anonymity checks] <passed/issues>
[Reviewer dependency] <what breaks if supplement is ignored>
```
