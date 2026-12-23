---
name: "vldb-topic-selection"
name_ar: "اختيار موضوع PVLDB"
description: >-
  Use when deciding whether a project belongs at VLDB and in which PVLDB category, applying the data-management-primitive test, choosing among Regular, EA&B, Scalable Data Science, and Vision papers, and routing against SIGMOD, ICDE, CIDR, EDBT, PODS, KDD, systems venues, and The VLDB Journal.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - vldb
  - topic
  - selection
examples:
  - Use vldb topic selection for this task
  - Help me apply vldb topic selection to my current project
name_zh: "VLDB 选题定位"
description_ar: "يُستخدم عند تحديد ما إذا كان المشروع ينتمي إلى VLDB وفي أي فئة من فئات PVLDB، مع تطبيق اختبار البدائية في إدارة البيانات، والاختيار بين أوراق Regular وEA&B وScalable Data Science وVision، وتوجيهه مقارنةً بـ SIGMOD وICDE وCIDR وEDBT وPODS وKDD والأماكن المختصة بالأنظمة ومجلة The VLDB Journal."
description_zh: "决定项目是否属于 VLDB 以及该投哪个 PVLDB 类别：用数据管理原语检验契合度，在 Regular、EA&B、Scalable Data Science 和 Vision 之间选择，并对照 SIGMOD、ICDE、CIDR、EDBT、PODS、KDD、系统会议和 The VLDB Journal 分流。"
examples_zh:
  - "我的索引结构论文该投 PVLDB 的 Regular 还是 Scalable Data Science？"
  - "帮我判断这篇数据系统工作该投 VLDB 还是 SIGMOD"
examples_ar:
  - "استخدم اختيار موضوع PVLDB لهذه المهمة"
  - "ساعدني في تطبيق اختيار موضوع PVLDB على مشروعي الحالي"
---

# VLDB Topic Selection

Use this before a line is written. Two decisions hide in "let's send it to
VLDB": whether the work is a data-management contribution at all, and which
PVLDB category gives it the friendliest reviewer expectations.

## The primitive test

VLDB rewards work whose core object is a **data-management primitive**:
storage layout, index, query optimization or execution, transaction and
consistency machinery, data integration and cleaning, streaming state, or the
data infrastructure under ML. Two probes:

- Strip the application narrative. Is what remains a reusable mechanism for
  managing data at scale? If what remains is a model architecture or an
  application result, the primitive is missing.
- Would the evaluation chapter naturally measure throughput, latency,
  scalability, or result quality on data systems? If the natural evaluation
  is task accuracy alone, an ML or applied venue fits better.

## Category routing inside PVLDB

| Your situation | Category | Watch out |
|---|---|---|
| New mechanism + built system + systems evidence | Regular Research (12 pp) | The default; full evaluation burden |
| Rigorous measurement of existing systems, no new system | EA&B (12 pp) | Reproducibility evaluation is mandatory; conclusions must generalize |
| Scale-forward data-science pipeline, practice first | Scalable Data Science (8 pp) | Must still show the data-management lesson, not just an application win |
| Argued agenda without a full system yet | Vision (6 pp) | Small budget; needs a genuinely new direction, not a survey |

Category budgets above are confirmed for Vol 20 (re-verified 2026-11-24);
re-check them on the guidelines page once Vol 21 is published.

## Neighborhood routing

| Signal in the project | Better home |
|---|---|
| Quarterly-round rhythm preferred; identical scope | SIGMOD (PACMMOD rounds) — the closest sibling; pick by calendar fit and portfolio, not prestige folklore |
| Formal results: complexity, expressiveness, bounds | PODS or ICDT |
| Provocative architecture argument, prototype-grade evidence | CIDR |
| Solid engineering contribution, broader engineering scope | ICDE or EDBT |
| Mining/learning contribution where data infra is incidental | KDD or an ML venue |
| OS/network mechanism that happens to touch storage | SOSP/OSDI, NSDI, EuroSys |
| Outgrown 12 pages; wants archival depth | The VLDB Journal or TODS |
| Deployed production system, lessons-forward | VLDB industrial track (separate call) |

The practical VLDB-vs-SIGMOD tiebreaker in this collection's experience:
PVLDB's monthly gate and 2.5-month revision suit projects whose evidence
matures unpredictably; SIGMOD's fixed rounds suit groups that plan in
quarters. Scope overlap is nearly total.

## Commitment checklist

```text
[ ] Primitive named in one sentence, no application words needed
[ ] Category chosen; its page budget fits the evidence plan
[ ] The one plot that would convince a builder is specified
[ ] Nearest three prior systems identified (see vldb-related-work)
[ ] If EA&B: willing and able to hand everything to the repro committee
[ ] Live volume's topics-of-interest list scanned for explicit fit
```

## Re-route triggers mid-project

- The system never gets built → Vision now, or CIDR.
- The interesting output became the measurement study → EA&B, embrace it.
- The contribution drifted into the model, not the data path → ML venue.
- Twelve pages cannot hold the proofs → PODS split or journal lane.

## Output format

```text
[Primitive] <one sentence> / absent (re-route)
[Category] regular / EA&B / SDS / vision — with page-budget check
[Venue ranking] <top choice + two alternates, one reason each>
[Convincer plot] <the decisive figure, described>
[Risk] <novelty / evidence scale / fit — the one that kills it>
[Next action] <build, measure, reframe, or switch venue>
```
