---
name: "car-contribution-framing"
name_ar: "تأطير مساهمة CAR"
description: >-
  Use when turning results into an explicit contribution for a Contemporary Accounting Research (CAR) manuscript — articulating what the paper adds to accounting knowledge and to practice/standard-setting, adapted to whether the contribution is archival evidence, an experimental mechanism, or an analytical insight. Frames the contribution; it does not position the literature (car-literature-positioning).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - car
  - contribution
  - framing
examples:
  - Use car contribution framing for this task
  - Help me apply car contribution framing to my current project
name_zh: "《Contemporary Accounting Research》贡献凝练"
description_ar: "تُستخدم عند تحويل النتائج إلى مساهمة صريحة لمخطوطة Contemporary Accounting Research (CAR) — التعبير عما يضيفه البحث إلى المعرفة المحاسبية وإلى الممارسة/وضع المعايير، مع التكيّف بحسب ما إذا كانت المساهمة دليلًا أرشيفيًا أو آلية تجريبية أو رؤية تحليلية. يؤطّر المساهمة؛ ولا يموضع الأدبيات (car-literature-positioning)."
description_zh: "把 Contemporary Accounting Research 稿件的实证结果凝练为明确的会计知识贡献与实践/准则启示，区分档案证据、实验机制或分析洞见三种路径，并在摘要中写出关键启示。"
examples_zh:
  - "我的 CAR 稿子结果有了但会计贡献说不清，帮我凝练 contribution"
  - "审稿人说贡献只是增量描述，帮我重写讨论和摘要启示"
examples_ar:
  - "استخدم تأطير مساهمة CAR لهذه المهمة"
  - "ساعدني في تطبيق تأطير مساهمة CAR على مشروعي الحالي"
---

# Contribution Framing (car-contribution-framing)

## When to trigger

- Results exist but the "so what for accounting" is thin or implicit
- A reviewer says "the contribution is incremental" or "this is descriptive"
- The discussion lists findings without stating what we now understand differently
- You need to state the contribution in the abstract's required "key implications"

## CAR weighs "interesting and intellectually rigorous" contributions

CAR explicitly seeks work that is *interesting and intellectually rigorous in all topic areas of accounting*. A strong CAR contribution changes how the field understands the production, properties, use, or consequences of accounting information — not merely that an association exists. State it as a claim the field did not previously hold, and frame it for both scholarship and the accounting community (preparers, auditors, investors, regulators/standard-setters), since accounting research is judged partly on real-world relevance.

## Frame the contribution by tradition

The *form* of a CAR contribution differs by research tradition, and the framing should make the form unmistakable:

- **Archival / capital-markets.** The contribution is new, credibly identified evidence about a relation among accounting constructs and outcomes (e.g., a real effect of disclosure, a property of earnings, an audit-quality consequence). Emphasize identification and the cross-sectional pattern that pins down the mechanism — not just statistical significance.
- **Experimental.** The contribution is *causal evidence on a process* — you show *why* and *when*, isolating a mechanism archival data cannot. Frame the mediator and boundary conditions as the contribution.
- **Analytical / modeling.** The contribution is an economic insight: a previously unappreciated trade-off, an equilibrium that rationalizes a puzzle, or a testable prediction. Frame the intuition and its empirical/institutional implications, not the proof.

## Make implications explicit

- One sentence: *because of this paper, we now understand X about accounting that we did not before.*
- Tie at least one implication to practice, standard-setting, or policy where credible.
- State boundary conditions honestly; over-claiming invites reviewer pushback.

## Checklist

- [ ] The core contribution is stated as a single, falsifiable claim about accounting
- [ ] The form matches the tradition (identified evidence / causal mechanism / economic insight)
- [ ] At least one credible practice/standard-setting/policy implication is drawn
- [ ] Boundary conditions and limits are acknowledged, not hidden
- [ ] The abstract's "key implications" sentence mirrors this framing

## Anti-patterns

- **Findings list** with no "what we now understand differently."
- **Significance ≠ contribution**: a small, well-identified effect with no conceptual payoff.
- **Practice hand-waving**: an implications paragraph untethered to the actual result.


## Contribution pass for Contemporary Accounting Research

Use this as a second-pass capability check. First lock the accounting construct, setting, identification or theory, and disclosure/market/organizational implication; then test whether the manuscript addresses accounting reviewers who expect accounting-specific constructs, credible design, and contribution to reporting, auditing, tax, or governance debates.

- **Primary move:** Translate the result into who learns what, which mechanism changes, and which rival explanation is ruled out; keep the claim narrower than the evidence.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against The Accounting Review for US flagship breadth, JAR for Chicago-style accounting research, JAE for economics/accounting interface; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Core contribution】one claim about accounting ...
【Form】archival evidence / experimental mechanism / analytical insight
【Practice/policy implication】...
【Boundary conditions】...
【Abstract implications line】...
【Next step】car-tables-figures or car-writing-style
```
