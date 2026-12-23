---
name: "edbt-supplementary"
name_ar: "ملحق EDBT"
description: >-
  Use when deciding what belongs in an EDBT paper body versus its artifact and appendices, covering the per-shape page budget with unlimited references, the rule that decision-critical evidence stays inside the reviewed pages, and how to split a database-systems paper between body and reproducible package.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - edbt
  - supplementary
examples:
  - Use edbt supplementary for this task
  - Help me apply edbt supplementary to my current project
name_zh: "EDBT 补充材料"
description_ar: "استخدمها عند تقرير ما ينتمي إلى متن ورقة EDBT مقابل الأثر والملاحق، بما يغطي ميزانية الصفحات لكل شكل مع مراجع غير محدودة، وقاعدة أن الأدلة الحاسمة للقرار تبقى داخل الصفحات المراجَعة، وكيفية تقسيم ورقة أنظمة قواعد بيانات بين المتن والحزمة القابلة للتكرار."
description_zh: "划分 EDBT 论文正文与 artifact、附录的边界：各稿件形态的页数预算（参考文献不计）、决定成败的证据必须留在评审页面内，并说明数据库系统论文如何把正文与可复现包拆开。"
examples_zh:
  - "这个 EDBT 论文的详细实验表该放正文还是 artifact，帮我按页数预算划一下界限"
  - "EDBT 审稿人只按正文页数判断，帮我检查结论依赖的证据是不是都在正文里"
examples_ar:
  - "استخدم ملحق EDBT لهذه المهمة"
  - "ساعدني في تطبيق ملحق EDBT على مشروعي الحالي"
---

# EDBT Supplementary

Use this when assembling EDBT supplementary material. The governing rule is simple and strict: **the
paper must be judgeable from the reviewed pages alone.** The artifact and any appendix support the
paper; they do not hold the argument. Reviewers open the artifact at their discretion, so anything
the decision depends on lives in the body.

## What goes where

| Content | Body (within page budget) | Artifact / appendix |
|---|---|---|
| The problem, contribution, and what it enables | Yes | — |
| Core mechanism / system design | Yes | Full parameter grids, extra configs |
| The headline results and the scope/overhead | Yes | Full result tables, secondary sweeps |
| The evaluation setup a claim depends on | Named in the body | The complete harness and logs |
| Workload / dataset summary + derivation | Summary + criterion | The full derivation scripts and data |
| Raw logs, build scripts, containers | — | Yes |
| Reproduction instructions | A pointer | The README and run scripts |

If a reviewer would need to open the artifact to know whether to accept, the paper is
mis-partitioned — move that evidence into the body.

## The page-budget discipline (per shape)

EDBT's budget depends on the paper shape (EDBT 2022 CFP; reverify per cycle): **Regular** and
**Experiments & Analysis** papers ≤12 pages; **Vision** papers ≤6; **references are unlimited** and
do not count. Consequences:

- **References do not eat your budget** — cite generously; the constraint is body text, figures,
  tables, and in-body appendices.
- Keep the headline result tables and the scope/overhead discussion **in the body** — they are
  decision-critical.
- Long parameter sweeps, per-configuration breakdowns, and full harness output go to the artifact
  with explicit forward references.
- Do not use the artifact to smuggle in a result that would not fit — an argument that only closes
  with material outside the reviewed pages reads as unreviewable.

## Reproducibility-forward supplementary rules

```text
[Runnable]     the artifact builds and runs from its README on a clean machine; a demo run succeeds
[Provenance]   dataset versions, workload derivation, engine build/commit, and seeds are pinned
[Consistency]  every body number traces to a script in the package
[Clean archive] no stray credentials, caches, or huge irrelevant files; (if double-blind) no
                identity strings, owner paths, or cluster names
[Opens clean]  verify the archive unpacks and the README orients a reader in one minute
```

## Appendix architecture (when the template allows in-body appendices)

- Order appendix sections to mirror the evaluation's structure; reviewers navigate by result, not
  page number.
- Keep each appendix section referenced from the body at least once — orphaned material is invisible
  under discretionary review.
- Confirm on the current call whether in-body appendices count against the page budget (they usually
  do) versus supplementary material attached separately; this changes the split.

## Vignette: splitting a distributed-systems paper

A paper contributing a query-processing operator and its evaluation: the body keeps the problem, the
mechanism, the headline latency/scalability results with variance, the overhead-on-skew-free case,
and a scope subsection; the artifact holds the container/build recipe, the workload-derivation
scripts with pinned dataset versions, the full parameter sweeps, the raw logs, and the analysis
notebooks. Nothing decision-critical lives only in the artifact, because artifact inspection is
discretionary and the reviewers judge from the pages.

## Output format

```text
[Supplement status] ready / needs fixes / not ready
[Shape + budget] Regular | Experiments-&-Analysis | Vision — body within limit?
[Partition check] anything decision-critical outside the body? <none / move: what>
[Reproducibility] artifact runnable + provenance pinned + consistent with paper? yes/no
[Clean archive] (if double-blind) identity-free; no stray files? passed/issues
[Body dependency] <what a reviewer can decide without opening the artifact>
```
