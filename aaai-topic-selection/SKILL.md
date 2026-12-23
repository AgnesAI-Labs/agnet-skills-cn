---
name: "aaai-topic-selection"
name_ar: "اختيار الموضوع AAAI"
description: >-
  Use when deciding whether a project is a strong AAAI submission across its broad AI scope, should be reframed or routed to a dedicated track such as AI for Social Impact or AI Alignment, or should instead go to IJCAI, NeurIPS, ICML, ICLR, AISTATS, UAI, ACL, CVPR, KDD, CHI, ICRA, or another specialist venue.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aaai
  - topic
  - selection
examples:
  - Use aaai topic selection for this task
  - Help me apply aaai topic selection to my current project
name_zh: "AAAI 选题定位"
description_ar: "يُستخدم عند تقرير ما إذا كان المشروع تقديمًا قويًا لـ AAAI عبر نطاقه الواسع، أو ينبغي إعادة تأطيره أو توجيهه إلى مسار مخصص مثل الذكاء الاصطناعي للأثر الاجتماعي أو مواءمة الذكاء الاصطناعي، أو يجب توجيهه بدلًا من ذلك إلى IJCAI أو NeurIPS أو ICML أو ICLR أو AISTATS أو UAI أو ACL أو CVPR أو KDD أو CHI أو ICRA أو أي محفل متخصص آخر."
description_zh: "判断一个项目是否适合作为 AAAI 投稿，是否应重构或改投 AI for Social Impact、AI Alignment 等专门 track，或更适合 IJCAI、NeurIPS、ICML、ICLR、ACL、CVPR 等专业会议，并给出匹配与分流建议。"
examples_zh:
  - "帮我判断这个研究是投 AAAI 主会好，还是改投 NeurIPS 更合适"
  - "我的论文偏应用部署，AAAI 会不会觉得 AI 贡献不够？"
examples_ar:
  - "استخدم اختيار الموضوع AAAI لهذه المهمة"
  - "ساعدني في تطبيق اختيار الموضوع AAAI على مشروعي الحالي"
---

# AAAI Topic Selection

Use this while the project is still movable. AAAI is broad across artificial intelligence, so a
strong submission should make an AI contribution that is intelligible beyond a narrow subfield.

## Strong AAAI signals

- Clear AI problem and contribution: method, theory, system, benchmark, dataset, evaluation, social
  impact, alignment, human-AI interaction, planning, reasoning, learning, NLP, vision, robotics, or
  knowledge representation.
- Evidence that supports a general AI claim, not only a local application result.
- Responsible treatment of ethics, safety, privacy, fairness, social impact, or misuse when the
  paper touches those areas.
- Reproducibility path strong enough for checklist scrutiny.
- Narrative clear enough for Phase 1 reviewers from adjacent AI areas.

## Weak AAAI signals

- Pure application deployment with little AI insight.
- Benchmark bump without mechanism, analysis, or robust comparison.
- Closed system with no reviewable evidence.
- Paper better framed as statistics, NLP, vision, HCI, robotics, or systems for a specialist venue.
- Policy-sensitive claims with thin ethics or stakeholder analysis.

## Routing logic

- Prefer IJCAI for broad AI work with an international AI community emphasis.
- Prefer NeurIPS, ICML, or ICLR for stronger ML method/theory or representation-learning framing.
- Prefer AISTATS or UAI for statistics, uncertainty, causal, or probabilistic emphasis.
- Prefer ACL, CVPR, KDD, CHI, ICRA, or systems venues when the contribution is domain-specific.
- Prefer a workshop if evidence is preliminary but the idea is timely.

## Fit-versus-route table

AAAI's breadth is an asset only when the contribution reads as general AI, not a narrow benchmark
result. Use the dominant signal to decide between AAAI and a specialist venue.

| Project shape | AAAI fit | Better route if not |
| --- | --- | --- |
| New planning or KR mechanism | strong, core AAAI turf | UAI for pure uncertainty |
| ML method with broad insight | plausible | NeurIPS/ICML for deep theory |
| Domain deployment, thin AI | weak | KDD, CHI, or ICRA |
| Stakeholder-facing impact work | strong via AI for Social Impact | domain policy venue |

## Broad-AI contribution stress test

Before routing to AAAI, rewrite the project in three forms. If any form collapses into a dataset name
or a leaderboard delta, the submission needs reframing or a specialist venue.

| Stress-test form | Strong answer | Weak answer |
| --- | --- | --- |
| One-sentence AI problem | names a general reasoning, learning, planning, representation, evaluation, alignment, or human-AI problem | names only an application domain |
| Contribution type | method, theory, benchmark, dataset, evaluation, system, social-impact analysis, or alignment intervention | "we apply model X to task Y" |
| Transfer argument | explains why the insight should matter across tasks, models, settings, or stakeholders | only says one benchmark improves |
| Evidence shape | mechanism, ablation, comparison, human/stakeholder evidence, or formal result tied to the claim | one table with no diagnostic support |
| Limitation | states where the approach should not be expected to work | hides the narrowness until the appendix |

If the strong answer is hard to write, do not force AAAI fit. Route the paper to the community whose
reviewers naturally value the main evidence: ML method/theory, uncertainty/statistics, NLP, vision,
robotics, HCI, systems, or the application domain.

## Route decision ledger

Keep a short ledger for borderline projects. It should contain:

- **Dominant contribution:** the one contribution type the paper wants to be judged on.
- **Primary reviewer:** the AAAI-adjacent reviewer who can fairly evaluate it.
- **Secondary reviewer:** the cross-area reviewer who must still understand the first page.
- **Must-have evidence:** the result, theorem, ablation, artifact, user/stakeholder evidence, or
  benchmark analysis without which AAAI fit fails.
- **Better venue if missing:** the specialist venue that becomes stronger if the must-have evidence
  cannot be added before submission.

Use the ledger to prevent ambiguous framing such as "AAAI because it is broad" or "specialist venue
because reviewers will know the dataset." Broad scope is useful only when the claim is stated at the
right abstraction level.

## Worked vignette

A team has a fairness-aware allocation system for a city service. The AI insight is a constraint
formulation, and the stakes are social. Walking the signals: the contribution generalizes beyond the
one city (strong signal) and is policy-sensitive (needs stakeholder evidence). Verdict: AAAI fit is
strong, routed to AI for Social Impact rather than the Main Track, with harm and stakeholder analysis
treated as required evidence, not an afterthought.

## Output format

```text
[AAAI fit] strong / plausible / weak / no
[Track route] Main / AI for Social Impact / AI Alignment / other
[Core AI contribution] <one sentence>
[Evidence required] <experiment, theory, artifact, stakeholder analysis>
[Best venue route] AAAI / IJCAI / NeurIPS / ICML / ICLR / AISTATS / UAI / domain venue
```
