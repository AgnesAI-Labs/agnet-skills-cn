---
name: "ecj-referee-strategy"
name_ar: "استراتيجية محكّمي EJ"
description: >-
  Use when running a pre-submission pre-mortem on a The Economic Journal (EJ) manuscript to anticipate the broad-interest, identification, and mechanism objections a demanding general-interest referee will raise. Builds the threat list and pre-empts it; it does not write the R&R response (see ecj-rebuttal).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ecj
  - referee
  - strategy
examples:
  - Use ecj referee strategy for this task
  - Help me apply ecj referee strategy to my current project
name_zh: "《The Economic Journal》审稿人策略"
description_ar: "استخدمها عند إجراء تشريح مسبق قبل التقديم لمخطوطة The Economic Journal (EJ) لتوقّع اعتراضات الاهتمام الواسع والتحديد والآلية التي سيثيرها محكّم عام صارم. تبني قائمة التهديدات وتستبقها؛ ولا تكتب رد R&R (انظر ecj-rebuttal)."
description_zh: "在投 The Economic Journal 前做预演式挑错：从一位要求严格的通识型审稿人视角，预判广泛兴趣、识别策略和机制方面的质疑，列出威胁清单并在正文中提前化解。"
examples_zh:
  - "帮我从 The Economic Journal 审稿人的角度挑这篇稿子的问题：广泛兴趣够不够、机制有没有说清"
  - "投稿前做一次 pre-mortem，列出 EJ 审稿人最可能提出的五个质疑并给出应对"
examples_ar:
  - "استخدم استراتيجية محكّمي EJ لهذه المهمة"
  - "ساعدني في تطبيق استراتيجية محكّمي EJ على مشروعي الحالي"
---

# Referee Strategy & Pre-Mortem (ecj-referee-strategy)

## When to trigger

- Identification, model, and robustness are in place and you want to harden the paper before submitting
- You want to anticipate the report rather than react to it
- You sense a likely objection but have not addressed it in the text
- You are choosing how to frame the contribution to survive a demanding general-interest referee

## How EJ referees read

EJ referees read the paper as an **economic argument for a broad audience** and probe two things: is it credible, and is it of **broad interest** to economists at large? The prototypical EJ referee asks "so what — why should the wider profession care?" as hard as "is this identified?". They are unimpressed by a clean coefficient with no economic meaning or no general relevance, and they will name the alternative mechanism or the over-claimed generality. EJ review is **single-blind** (referees know who you are; you do not know them; verified 2026-06-20), so do not anonymize. Anticipating these objections is worth more than any extra robustness table, because a single unanswered first-order objection — especially "this is too narrow for EJ" — sinks the paper.

## The objection taxonomy (pre-empt each in the text)

1. **"Too narrow / not of broad interest."** — A result only one subfield would read. *Pre-empt:* `ecj-topic-selection` / `ecj-literature-positioning` — argue the general lesson and external relevance explicitly.
2. **"Where is the economics?"** — A reduced-form result with no model/mechanism. *Pre-empt:* `ecj-theory-model` — state the mechanism and the prediction it tests.
3. **"Your mechanism vs. the obvious alternative."** — A rival economic story produces the same sign. *Pre-empt:* `ecj-robustness` — a discriminating test.
4. **"Selection / endogeneity / weak design."** — Treatment or sample is endogenous; TWFE on staggered timing. *Pre-empt:* `ecj-identification` — defend the assumption, show falsification, use a modern estimator.
5. **"What identifies the parameter?"** (structural) — *Pre-empt:* explicit "what identifies what" + untargeted-moment validation.
6. **"Over-claimed generality."** — the headline asserts external validity the design cannot support. *Pre-empt:* bound the claim to what the evidence licenses (`ecj-robustness`).
7. **"Hard to read / exposition."** — a generalist gets lost. *Pre-empt:* `ecj-writing-style` — clear exposition is part of the EJ bar, not optional polish.

## Pre-mortem procedure

- Write the referee report you fear, in their voice, listing the three objections most likely to trigger a reject.
- For each, decide: fixable in text now (do it), needs new analysis (do it or scope it), or a genuine limitation (state it honestly and bound its damage).
- Identify the **one** first-order objection that would sink the paper — at EJ this is frequently "too narrow" or "no mechanism" — and make sure the manuscript answers it before a referee has to ask.
- Suggesting referees / handling COIs: name scholars who know the literature and would engage fairly; note conflicts honestly — the single-blind portal will flag obvious co-author/advisor ties.

## Checklist

- [ ] "Too narrow for EJ" pre-empted with an explicit broad-interest / general-lesson argument
- [ ] "Where is the economics?" answered by an explicit mechanism/model
- [ ] The leading rival mechanism named and tested against
- [ ] Selection/endogeneity threat defended with a falsification test; modern estimator where needed
- [ ] (Structural) parameter identification made transparent
- [ ] Generality claims bounded to what the evidence supports
- [ ] Exposition checked so a generalist can follow the argument
- [ ] The single most dangerous objection identified and pre-empted in the text

## Anti-patterns

- Submitting a narrow result and hoping the referee overlooks the broad-interest bar
- Anonymizing for a single-blind journal, or suggesting referees with a conflict the portal will catch
- A robustness section that never tests the *leading* rival mechanism
- Assuming broad importance instead of demonstrating it
- Hiding a known limitation rather than bounding it (referees find it anyway)
- Treating exposition as cosmetic when at EJ it is part of the decision

## Output format

```
【Feared report】the 3 objections most likely to trigger reject
【First-order threat】the single objection that would sink it (often "too narrow" / "no mechanism")
【Pre-empt plan】per objection: fix-in-text / new-analysis / state-as-limitation
【Broad-interest + rival-mechanism status】addressed? [y/n]
【Exposition pass】a generalist can follow it? [y/n]
【Next】ecj-submission
```
