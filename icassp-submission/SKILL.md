---
name: "icassp-submission"
name_ar: "تقديم ICASSP"
description: >-
  Use when auditing an ICASSP submission before the CMS portal deadline — the IEEE 4+1 page format, the single-blind rule that the author list must appear, EDICS subject selection, the Compliance-with-Ethical-Standards statement, PDF eXpress validation, the 9-papers-per-author cap, dual-submission policy, and desk-reject triggers.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icassp
  - submission
examples:
  - Use icassp submission for this task
  - Help me apply icassp submission to my current project
name_zh: "ICASSP 投稿检查"
description_ar: "استخدمه عند تدقيق تقديم ICASSP قبل موعد بوابة CMS — صيغة IEEE 4+1 صفحة، وقاعدة التعمية الأحادية التي تشترط ظهور قائمة المؤلفين، واختيار موضوع EDICS، وبيان الامتثال للمعايير الأخلاقية، والتحقق بـ PDF eXpress، وحد 9 أوراق لكل مؤلف، وسياسة التقديم المزدوج، ومحفزات الرفض المكتبي."
description_zh: "针对 ICASSP 在 CMS 门户截止前的投稿审查：IEEE 4+1 页格式、单盲下作者名单必须出现、EDICS 主题选择、伦理合规声明、PDF eXpress 校验、每位作者 9 篇上限与一稿多投政策等直接拒稿触发项。"
examples_zh:
  - "帮我按 ICASSP 的 4+1 页格式检查投稿 PDF，看看第 5 页内容是否合规"
  - "ICASSP 的 EDICS 选错会有影响吗？顺便查一下伦理声明和 PDF eXpress 有没有漏"
examples_ar:
  - "استخدم تقديم ICASSP لهذه المهمة"
  - "ساعدني في تطبيق تقديم ICASSP على مشروعي الحالي"
---

# ICASSP Submission

Run this audit against the live ICASSP paper kit on the current-year CMS portal
(`cmsworkshops.com/ICASSP<year>/papers.php`), not against memory. ICASSP reissues its kit each
cycle, and because the whole review pipeline assumes a uniform IEEE two-column object, the
format is checked mechanically at upload. The next major gate as of 2026-07-09 is the **ICASSP
2027 full-paper deadline, reported ~16 September 2026** — verify on the live 2027 call.

## The format contract: 4 + 1

An ICASSP regular paper is **4 pages** of technical content — text, figures, and references all
count — with an **optional 5th page** that may hold **only** references, funding acknowledgements,
and the Compliance-with-Ethical-Standards statement. Consequences to internalize:

- There is **no reviewed appendix or supplement** that decides acceptance. Whatever a reviewer
  must see to accept the paper lives on the four content pages.
- References compete with content on pages 1-4 unless they spill to page 5; plan the reference
  budget early.
- Use the official IEEE two-column template from the paper kit with fonts, margins, and column
  measure untouched, and confirm the PDF passes **IEEE PDF eXpress** before the portal will
  accept it.

## Single-blind: the inverted anonymity rule

ICASSP review is **single-blind**. Unlike OpenReview or ISCA venues, you **must include the
author list and affiliations** in the submitted PDF; reviewers see who you are, you do not see
them. The failure mode here is the opposite of an identity leak:

- A **missing or wrong author block** is the defect to catch, not a self-citation.
- Write self-citations in normal first person ("in our earlier work [4]"); no anonymization
  gymnastics are needed.
- Acknowledgements and funding are allowed and belong on page 5, not hidden.

## Portal and metadata (CMS, not CMT)

- Submission is through **Conference Management Services (CMS)** at `cmsworkshops.com`, not
  Microsoft CMT and not OpenReview — a genuine ICASSP fingerprint.
- Choose the **EDICS** subject category that routes the paper to the correct technical committee;
  the routing decision comes from `icassp-topic-selection`, not from whoever uploads.
- The CMS abstract must match the PDF abstract; it is what area organizers read.
- **No single author may appear on more than 9 papers** in a cycle — check co-author load early.
- Answer the dual-submission attestation honestly: the same work may not be under review at
  another conference or journal simultaneously.

## Desk-reject and triage table

| Trigger | Severity at ICASSP | Repair window |
|---|---|---|
| Fifth page carrying content beyond references/acks/ethics | Desk reject | None after deadline |
| Template tampering caught by PDF eXpress | Desk reject | None |
| Missing author list (single-blind requires it) | Non-compliant submission | Only before deadline |
| Missing Compliance-with-Ethical-Standards statement | Compliance flag | Only before deadline |
| Author on more than 9 papers | Enforced cap | Withdraw one before deadline |
| Dual submission to another venue | Integrity violation | None |

## Final 72 hours, in order

1. Rebuild the PDF from a clean clone; confirm the paper-kit template version is current and
   PDF eXpress passes.
2. Confirm the author block, affiliations, and page-5 acknowledgements/ethics statement are
   present and correct — the single-blind checklist.
3. Verify every figure is legible at print resolution and no float pushes past four pages.
4. Set EDICS and the CMS abstract to match the PDF; declare all co-authors and their conflicts.
5. Upload, download what CMS stored, and read *that* file end to end.

## Track choice before you submit

- **Standard track** — 4+1 pages, TPC review, proceedings in IEEE Xplore.
- **OJSP-ICASSP** — 8+1 pages, reviewed by the Open Journal of Signal Processing board, open-access
  publication, presented but not in the proceedings (earlier pre-registration deadline).
- **SPS-journal presentation** — present a recently accepted SPS-journal paper, not re-reviewed,
  not in proceedings.

Confirm each track's separate deadline in the current call; see `icassp-workflow`.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue icassp-skills   # from a clone of the AJS repository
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
[Submission verdict] ready / fixable / not ready
[Format] 4+1 compliance, template integrity, PDF eXpress result
[Single-blind] author list present, affiliations, page-5 acks/ethics
[Metadata] EDICS, abstract match, author list, dual-submission answer, 9-paper cap
[Track] standard / OJSP-ICASSP / journal-presentation / grand-challenge
[Blockers] <ordered list>
```

## Currency note

The 4+1 format, single-blind policy, CMS portal, and 9-paper cap were checked 2026-07-09 against
ICASSP 2026 (Barcelona) renderings (see `../../resources/official-source-map.md`). Every value is
cycle-specific; the ICASSP 2027 Toronto cycle publishes its own kit and calendar — re-open it.
