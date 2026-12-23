---
name: "hrm-theory-development"
name_ar: "تطوير نظرية HRM"
description: >-
  Use when the theoretical argument and hypotheses are the bottleneck for a Human Resource Management (Wiley "HRM") manuscript — building an HRM/OB mechanism (AMO, HR-system strength, signaling, social exchange) and deriving testable predictions a priori. Builds the theory; it does not run the analysis (hrm-data-analysis).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - hrm
  - theory
  - development
examples:
  - Use hrm theory development for this task
  - Help me apply hrm theory development to my current project
name_zh: "《Human Resource Management》理论构建"
description_ar: "استخدمه عندما تكون الحجة النظرية والفرضيات عنق الزجاجة لمخطوطة في Human Resource Management (Wiley «HRM») — بناء آلية HRM/OB (AMO وقوة نظام HR والإشارات والتبادل الاجتماعي) واشتقاق تنبؤات قابلة للاختبار مسبقًا. يبني النظرية؛ ولا يشغّل التحليل (hrm-data-analysis)."
description_zh: "为 Human Resource Management 稿件构建 HRM/组织行为学理论机制——如 AMO、HR 系统强度、信号理论、社会交换——并据此推导可检验的先验假设，避免只给预测不给机制或按结果倒推假设；不做实证分析。"
examples_zh:
  - "我的 HRM 稿子假设只写了 HPWS 与绩效正相关，帮我补上机制论证和理论推导"
  - "这篇 Human Resource Management 论文的调节假设没有理论依据，帮我用 HR 系统强度重构理论模型"
examples_ar:
  - "استخدم تطوير نظرية HRM لهذه المهمة"
  - "ساعدني في تطبيق تطوير نظرية HRM على مشروعي الحالي"
---

# Theory Development (hrm-theory-development)

## When to trigger

- Hypotheses read as bald predictions ("HPWS is positively related to performance") with no mechanism
- You have results and are tempted to write hypotheses around them (HARKing risk)
- The argument leans on one borrowed citation rather than a developed HRM logic
- A mediator (the "black box" between HR practices and outcomes) is in the data but not theorized
- A reviewer says "the theory is thin," "why would this practice produce this outcome?", or "the mechanism is a label, not an argument"

## The HRM theory bar

HRM publishes work that **explains how HR practices and systems shape attitudes, behavior, and performance — and under what conditions.** The contribution must be theoretical, empirical, and/or methodological, but even an empirically driven paper needs an articulated mechanism written *before* the results are known. Crucially, the theory should sit close enough to HR design that a **practice implication** falls out of it; pure psychological process with no HR-system anchor drifts toward PPsych/JAP.

For **qualitative / theory-building** work, HRM does not expect a priori hypotheses; it expects a grounded model with emergent propositions and the same demand for a transparent mechanism. For **critical reviews and meta-analyses**, the "theory" is the organizing framework that turns scattered findings into a cumulative HRM claim.

## The HRM theory toolkit (use the right lens)

| Mechanism family | What it explains | Process verb |
|------------------|------------------|--------------|
| **AMO** (ability–motivation–opportunity) | how a bundle of HR practices raises performance via three pathways | enables / motivates / affords |
| **HR-system strength** (Bowen & Ostroff) | how distinctive, consistent, consensual HR signals create a shared climate | signals / aligns |
| **Social exchange / POS** | why employees reciprocate investment with effort, commitment, citizenship | reciprocates / obligates |
| **Signaling** | how HR practices communicate intent to employees and applicants | signals / screens |
| **Ability/sorting & human capital** | how practices change the stock or flow of skills | selects / develops |
| **AMO + climate cross-level** | how unit HR systems shape individual outcomes through climate | cascades / shapes |

For each hypothesis, write the explicit chain: **antecedent (HR practice/system) → mechanism (named theory + process) → outcome (defined construct, stated level) → form/direction → boundary (moderator and *why* the slope changes).** Keep the theory at the level where the mechanism operates and flag cross-level mediation as such.

## Multilevel and "black box" discipline

- HRM's core debate is the **HR–performance black box**: do not assert a link without theorizing the intervening climate, attitudes, or capabilities, and do not infer the mechanism from a significant indirect effect alone.
- Beware **construct drift**: "HPWS," "high-commitment," "high-involvement," and "HR system" are not interchangeable — define yours and stay consistent.
- For multi-level theory, distinguish the **intended** HR system (espoused policy), the **implemented** system (what managers enact), and the **perceived** system (what employees experience); a great deal of HRM contribution lives in that gap.

## Checklist

- [ ] Every hypothesis has an explicit mechanism (named HRM/OB theory + process verb), not just a predicted sign
- [ ] The HR practice/system construct is defined and not conflated with adjacent labels
- [ ] Level of analysis is stated and consistent across argument and design; cross-level paths flagged
- [ ] Mediators (the black box) and moderators are theorized a priori with substantive reasons
- [ ] Hypotheses were fixed before analysis (no HARKing)
- [ ] A theoretical-model figure maps one-to-one to the hypotheses
- [ ] The mechanism is close enough to HR design that a practice implication is visible
- [ ] At least one rival explanation (e.g., reverse causality, selection) is named

## Anti-patterns

- **Label-as-theory**: invoking "social exchange" or "AMO" by name without using its actual logic
- **Bald predictions**: "practice X relates to outcome Y" with no *why*
- **Black-box skipping**: an HR→performance arrow with no theorized intervening process
- **HARKing**: every hypothesis supported and none surprising
- **Construct conflation**: HPWS / high-commitment / HR strength used as synonyms
- **Level confusion**: theorizing a unit-level climate effect but arguing it in individual-psychology terms
- **Practice-blind theory**: an elegant mechanism with no implication any HR function could act on

## Output format

```text
【Focal mechanism】AMO / HR-system strength / social exchange / signaling / human capital (process verb: ...)
【HR construct】practice / bundle / system — defined; level stated
【H1 (focal effect)】HR antecedent → mechanism → outcome; direction/form; level
【H2 (black box / mediation)】intervening climate/attitude/capability
【H3+ (boundary)】moderator + reason the slope changes
【Rival explanation addressed】reverse causality / selection / ...
【HARKing check】hypotheses fixed before analysis? yes/no
【Practice hook】what the theory implies for HR practice
【Next skill】hrm-literature-positioning, then hrm-methods
```
