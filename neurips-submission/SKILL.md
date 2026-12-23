---
name: "neurips-submission"
name_ar: "تقديم NeurIPS"
description: >-
  Use when auditing a NeurIPS main-track submission for current-cycle CFP, OpenReview, formatting, anonymity, track, contribution-type, checklist, code/data, dual-submission, and LLM/agent policy compliance.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - neurips
  - submission
examples:
  - Use neurips submission for this task
  - Help me apply neurips submission to my current project
name_zh: "NeurIPS 投稿检查"
description_ar: "استخدمه عند تدقيق تقديم المسار الرئيسي في NeurIPS للامتثال لدعوة الأوراق للدورة الحالية، وOpenReview، والتنسيق، وإخفاء الهوية، والمسار، ونوع المساهمة، وقائمة التحقق، والكود/البيانات، والتقديم المزدوج، وسياسة LLM/الوكيل."
description_zh: "论文进入 OpenReview 前的 NeurIPS 主会合规审计：核对当年 CFP 与主会手册、LaTeX 模板与页数限制、双盲匿名、轨道与贡献类型选择、必备 Paper Checklist、代码/数据附件、一稿多投禁令，以及 LLM 与代理使用政策。"
examples_zh:
  - "NeurIPS 截稿前帮我把格式、匿名和 checklist 全部检查一遍"
  - "我的论文选错 track 了吗？按 NeurIPS 当年的 CFP 核对一下"
examples_ar:
  - "استخدم تقديم NeurIPS لهذه المهمة"
  - "ساعدني في تطبيق تقديم NeurIPS على مشروعي الحالي"
---

# NeurIPS Submission

Use this skill for a submission-readiness audit before a paper enters OpenReview. Treat every
annual rule as volatile: reopen the current CFP, Main Track Handbook, paper template, and submission
portal before final advice.

## Core checks

- Target the right track. NeurIPS main track, Evaluations & Datasets, Position Papers,
  Reproducibility/MLRC, competitions, workshops, and Journal-to-Conference tracks have separate
  calls and portals; do not assume transfer is possible after submission.
- Confirm that all authors have active OpenReview profiles and that author names are entered by the
  abstract deadline. After that, only author order may change under the 2026 handbook.
- Verify the yearly LaTeX style file, PDF-only submission format, content-page limit, file-size
  limit, and whether references, text appendices, checklist, and code/data are handled separately.
- Confirm double-blind compliance across the main PDF, supplement, repository links, uploaded ZIPs,
  acknowledgments, self-citations, prompts, demos, model cards, dataset cards, and metadata.
- Check dual-submission exposure. Overlapping archival submissions can cause desk rejection; do not
  submit the same work to another archival venue while it is under NeurIPS review.

## NeurIPS-specific risks

- Missing checklist is a desk-rejection risk.
- A submission that has strong benchmark wins but weak scientific explanation is vulnerable.
- A paper with copied, hallucinated, or unverifiable citations creates academic-integrity risk.
- Public preprints are allowed in the 2026 policy, but aggressive advertising of a submitted paper
  can violate the spirit of double-blind review.
- Non-standard agent or LLM use that is part of the method should be documented in the experimental
  setup; ordinary editing and basic code assistance generally do not need a methods statement.

## Audit workflow

1. Identify the intended track and contribution type: General, Theory, Use-Inspired,
   Concept & Feasibility, Negative Results, or the current-cycle equivalent.
2. Compare the PDF to the live template and page rules.
3. Walk every link, repository, dataset, artifact, and supplement for anonymity.
4. Confirm code/data ZIP handling and whether the artifact is review-only or intended for public
   release after acceptance.
5. Inspect the checklist answers for unsupported "yes" responses, missing justifications, and
   claims that are broader than the evidence.
6. Record all unresolved current-cycle items in the output.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue neurips-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Output format

```text
[Submission readiness] Ready / Needs fixes / Not ready
[Track] Main / E&D / Position / MLRC / other
[Contribution type] General / Theory / Use-Inspired / Concept & Feasibility / Negative Results / current-cycle label
[Blocking official checks] <CFP/template/OpenReview/anonymity/checklist/code-data/dual-submission>
[Highest desk-reject risk] <one issue>
[Fix list] <ordered fixes before submission>
```

