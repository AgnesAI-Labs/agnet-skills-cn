---
name: "eacl-topic-selection"
name_ar: "اختيار موضوع EACL"
description: >-
  Use when deciding whether a project is EACL-shaped or better routed to ACL, EMNLP, NAACL, AACL, TACL, Computational Linguistics, LREC-COLING, COLM, or an ML venue, covering the long-versus-short choice, the accept-Findings calculus, and how EACL's single ARR cycle and irregular cadence affect the routing decision.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - eacl
  - topic
  - selection
examples:
  - Use eacl topic selection for this task
  - Help me apply eacl topic selection to my current project
name_zh: "EACL 选题定位"
description_ar: "استخدمها عند تقرير ما إذا كان المشروع مناسبًا لـ EACL أو أفضل توجيهه إلى ACL أو EMNLP أو NAACL أو AACL أو TACL أو Computational Linguistics أو LREC-COLING أو COLM أو منصة ML، بما يغطي خيار الطويل مقابل القصير، وحساب قبول Findings، وكيف تؤثر دورة ARR الواحدة وإيقاع EACL غير المنتظم في قرار التوجيه."
description_zh: "判断一个 NLP 项目是否适合投 EACL，还是应改投 ACL、EMNLP、NAACL、TACL、LREC-COLING 等会议或期刊：涵盖长篇与短文取舍、进入 Findings 的收益计算，以及 EACL 单轮 ARR 周期对投稿决策的影响。"
examples_zh:
  - "我这个多语言低资源 NLP 项目该投 EACL 还是 EMNLP，长文还是短文更合适？"
  - "结合 EACL 只有一轮 ARR 的日程，帮我判断这篇论文投 EACL 的风险和备选会议"
examples_ar:
  - "استخدم اختيار موضوع EACL لهذه المهمة"
  - "ساعدني في تطبيق اختيار موضوع EACL على مشروعي الحالي"
---

# EACL Topic Selection

Use this before committing effort to route a project to the right venue. EACL is the ACL's
**European Chapter** meeting — all of CL/NLP is in scope, with a community and location that make
it a natural home for multilingual and lower-resourced-language work — but "could go to EACL" and
"is best at EACL" are different questions. Decide by fit, timing, and the alternatives.

## Is it EACL-shaped?

Strong EACL fits share a profile:

- A **well-scoped NLP question** answered with careful, often multilingual, controls.
- **Analysis, critique, resources, or evaluation-integrity** contributions are welcome, not only
  new systems — EACL best papers routinely go to these (see
  `../../resources/exemplars/library.md`).
- Work on **European and neighbouring-region languages** or lower-resourced settings has a
  receptive audience, though topical scope is not region-restricted.

## Route-elsewhere signals

| Signal | Better venue |
|---|---|
| Flagship-scale result wanting the largest audience | ACL |
| Empirical-methods framing, autumn timeline | EMNLP |
| North-American-hosted edition timing fits better | NAACL |
| Asia-Pacific community/timing fits better | AACL |
| Polished journal-length result, no page pressure | TACL or Computational Linguistics |
| Language-resource / corpus / multilingual dataset paper | LREC-COLING |
| Language-model-centric contribution | COLM |
| Core-ML method with NLP as one application | an ML venue (NeurIPS/ICML/ICLR) |

## Timing dominates the decision for EACL

- EACL draws from a **single ARR cycle with no fallback** (August 2026 for EACL 2027) and runs on
  an **irregular cadence**. So routing is not only about fit: if the one cycle does not fit your
  timeline, a sibling venue with a nearer cycle may be the rational choice even for an
  EACL-shaped paper.
- Conversely, if the cycle fits and the paper is EACL-shaped, the early-spring slot gets your
  result out ahead of the summer/autumn venues.

## Long vs short

```text
Choose short (4 pages) when:
  - one clean claim with decisive evidence
  - a focused analysis, resource, or negative result
Choose long (8 pages) when:
  - multiple contributions or a method needing full development
  - breadth (many languages/tasks) is itself the argument
A short idea padded to long reads as thin; a long idea cut to short reads as incomplete.
```

## The accept-Findings calculus

- **Findings of ACL: EACL** is archival and Anthology-published. Accept it when the work is solid
  but not top-tier for the main track and you value a timely, citable record; push for main or
  re-route when main-conference visibility is essential and the reviews support it.
- Because there is no next EACL cycle to retry, weigh a Findings offer against the real
  alternative (a different conference months later), not against an imaginary next EACL round.

## Output format

```text
[EACL fit] Strong / Marginal / Poor
[Why] <scope + community + contribution-type reasons>
[Timing check] <does the single ARR cycle fit? fallback venue if not>
[Better venue if any] <ACL/EMNLP/NAACL/AACL/TACL/CL/LREC-COLING/COLM/ML>
[Long vs short] <recommendation>
[Findings stance] <accept / push-for-main / re-route>
```
