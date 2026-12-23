---
name: "icra-submission"
name_ar: "تقديم ICRA"
description: >-
  Use when auditing an ICRA paper for upload — PaperPlaza account and metadata, the 6-page-plus-2-reference-page limit, IEEE two-column template compliance, the double-anonymous rule introduced in the 2026 cycle, video-attachment specs (180 s, 20 MB), dual-submission conflicts with RA-L, and return-without-review triggers.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icra
  - submission
examples:
  - Use icra submission for this task
  - Help me apply icra submission to my current project
name_zh: "ICRA 投稿检查"
description_ar: "استخدمه عند تدقيق ورقة ICRA للرفع — حساب PaperPlaza والبيانات الوصفية، وحد 6 صفحات + 2 صفحة مراجع، والامتثال لقالب IEEE ذي العمودين، وقاعدة التعمية المزدوجة المجهولة المقدمة في دورة 2026، ومواصفات مرفق الفيديو (180 ثانية، 20 MB)، وتعارضات التقديم المزدوج مع RA-L، ومحفزات الإرجاع دون مراجعة."
description_zh: "对 ICRA 直接投稿做上传前审查：PaperPlaza 账户与元数据、6 页正文加最多 2 页仅参考文献的页数限制、IEEE 双栏模板、2026 届引入的双匿名规则、视频附件规格（180 秒、20 MB）、与 RA-L 的一稿多投冲突，以及不送审直接退回的触发项。"
examples_zh:
  - "帮我按 ICRA 的 6+2 页限制检查论文，并确认视频附件不超过 180 秒和 20 MB"
  - "ICRA 2026 起要求双匿名，帮我扫一遍 PDF 和视频里有没有作者信息"
examples_ar:
  - "استخدم تقديم ICRA لهذه المهمة"
  - "ساعدني في تطبيق تقديم ICRA على مشروعي الحالي"
---

# ICRA Submission

Final-gate audit for a direct ICRA conference submission on PaperPlaza
(`ras.papercept.net`), the RAS submission system used across ICRA, IROS, and RA-L.
Everything here is anchored to the verified ICRA 2026 cycle; the numbers move, so
open the current year's "call for papers" page before trusting any of them.

## Hard limits (2026-cycle values — reverify each year)

| Check | 2026 rule | Consequence if violated |
|---|---|---|
| Page count at submission | 6 pages of content + up to 2 pages containing only references | Returned without review |
| Format | IEEE two-column conference template (RAS PaperPlaza support page templates), PDF only | Compliance failure at upload |
| Anonymity | Double-anonymous: no authors/affiliations in the PDF; full author list entered in PaperPlaza metadata | Administrative rejection |
| Video attachment | ≤ 180 seconds, ≤ 20 MB, one of mpeg/mp4/mpg | Rejected by the upload form |
| Video timing | Only inside the posted windows (2026: Aug 5–Sep 9 and Sep 17–22) | No video on record, no late path |
| Deadline | Sep 15, 2025, 23:59 **Pacific** (not AoE) | Closed portal |

The Pacific-time detail is a live trap: authors calibrated to AoE deadlines at ML
conferences lose up to five hours.

## The 2026 anonymity turn

Through ICRA 2025, review was single-blind — author names printed on page one.
The 2026 cycle switched to double-anonymous. Concretely:

- Strip the author block, affiliations, and identifying acknowledgements/grant
  numbers from the PDF; keep the full, final author list in PaperPlaza metadata
  (it cannot be extended casually later — treat the metadata list as binding).
- Rewrite platform tells: "our previously developed XYZ-Arm [12]" becomes "the
  XYZ-Arm [12]" with third-person citation.
- Blur or crop lab-identifying scenery in figures *and in the video attachment* —
  posters on the wall, safety vests with logos, institute door signs.
- Anonymize linked material: a GitHub URL with a lab organization name is an
  identity leak. Use an anonymized mirror or omit the link at submission.
- Because the policy is one cycle old, confirm it still holds for the target year
  before de-anonymizing or re-anonymizing anything.

## PaperPlaza mechanics worth knowing in advance

- Every author needs a PaperPlaza PIN; collecting PINs from six co-authors on
  deadline night is a known time sink — do it the week the site opens.
- The system runs its own PDF compliance test (fonts embedded, page size, page
  count); a failing PDF can be re-uploaded until the deadline, so test early.
- Keywords/session topics are chosen from a fixed RAS taxonomy and steer which
  Associate Editor sees the paper — pick the two or three closest, not the
  broadest.
- The submission confirmation email is the only receipt; archive it.

## PDF craft the compliance checker enforces

- Fonts must be embedded — the usual failures are figures exported from
  MATLAB/matplotlib with Type 3 or missing fonts; regenerate with embedded
  TrueType/Type 1 before deadline week.
- US Letter page size per the IEEE template; a European A4 build fails quietly.
- Vector figures where possible: reviewers zoom into plots of contact forces
  and trajectories, and rasterized 300-dpi exports turn to mush at 400%.
- Keep the final PDF a sane size — a 60 MB paper full of uncompressed photos
  strains the system and the reviewers' patience even where no hard cap bites.

## Dual-submission and the RA-L boundary

The same manuscript may not be simultaneously under review at ICRA and anywhere
else — including RA-L, arXiv exempted (a preprint is allowed; check the current
policy text for wording). The clean patterns:

- ICRA reject in January → revise → RA-L in February. Legal and common.
- RA-L accept in autumn → transfer within the posted window for conference
  presentation. Legal; this is the designed pathway.
- Same PDF to ICRA (September) and RA-L (October) "to hedge": dual submission,
  discoverable trivially since both run on PaperPlaza infrastructure with
  overlapping editorial boards.

## Metadata fields that outlive the deadline

Three PaperPlaza fields have consequences authors rarely anticipate:

- **Author list**: feeds the eventual IEEE Xplore record; a co-author omitted
  "to add later" creates an authorship dispute vector, not a placeholder.
- **Keywords**: route the paper to an Editor's area and its reviewer pool —
  effectively the only reviewer-selection influence authors get (see
  `icra-review-process`).
- **Abstract**: printed in the program and reviewer-bidding views; a stale
  abstract that diverges from the PDF makes bidding reviewers feel misled.

## Return-without-review triage

```text
severity ▲
  │ 7-page content body ............... certain return, no repair after deadline
  │ author names on page 1 (2026+) .... administrative reject
  │ template swapped for ML style ..... compliance flag, likely return
  │ references interleaved so page 7
  │   contains prose ................... counts against content limit — fix now
  │ video 200 s / 25 MB ............... attachment refused; trim or re-encode
  │ acknowledgements naming the grant
  │   and PI .......................... anonymity leak; delete for review
  ▼ metadata abstract ≠ PDF abstract ... sloppiness signal to the AE; sync them
```

## Pre-upload sequence (final 48 hours)

1. Regenerate the PDF from a clean clone of the paper repo; confirm the IEEE
   template class file is untouched.
2. Run the page split check: content ends on or before page 6; pages 7-8 contain
   nothing but the bibliography.
3. Anonymity sweep: PDF metadata (`pdfinfo`), acknowledgements, self-citations,
   figure backgrounds, video frames, embedded links.
4. Play the video attachment start to finish on a machine without the lab
   codecs; verify duration, size, and that captions carry no names.
5. Enter/verify PaperPlaza metadata: authors, keywords, abstract synced to PDF.
6. Upload paper and video; pass the compliance check; archive the confirmation.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue icra-skills   # from a clone of the AJS repository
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
[ICRA upload verdict] go / fix-first / no-go
[Page audit] content <n>/6, reference pages <n>/2
[Anonymity audit] pass / leaks: <list>
[Video audit] <s>s / <MB>MB / format / window date ok?
[Metadata audit] authors final? keywords chosen? abstract synced?
[Dual-submission] clear / conflict: <venue>
[Deadline math] <local time> vs 23:59 Pacific = <hours remaining>
```
