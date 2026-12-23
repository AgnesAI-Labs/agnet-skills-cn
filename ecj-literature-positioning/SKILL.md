---
name: "ecj-literature-positioning"
name_ar: "تحديد موقع أدبيات EJ"
description: >-
  Use when writing or repairing the introduction and related-work framing for a The Economic Journal (EJ) manuscript — situating the contribution for a broad economics readership with author-date citations. Frames positioning and the intro arc; it does not run the empirics or build the model.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ecj
  - literature
  - positioning
examples:
  - Use ecj literature positioning for this task
  - Help me apply ecj literature positioning to my current project
name_zh: "《The Economic Journal》文献定位"
description_ar: "استخدمها عند كتابة أو إصلاح المقدمة وتأطير العمل ذي الصلة لمخطوطة The Economic Journal (EJ) — وضع الإسهام في سياق قرّاء اقتصاد واسعين باستشهادات مؤلف-تاريخ. تؤطّر الموقع وقوس المقدمة؛ ولا تجري التجارب أو تبني النموذج."
description_zh: "为 The Economic Journal 稿件撰写或修复引言与文献综述：面向广泛经济学读者用作者-年份引用清楚定位贡献，梳理引言叙事弧线，让非本领域读者也能看出论文对话的是哪一支文献。"
examples_zh:
  - "我的 EJ 论文引言像文献清单，帮我重写成能说清经济学贡献和定位的叙事"
  - "这篇稿子投 The Economic Journal，帮我检查引言和文献综述对广泛读者的可读性"
examples_ar:
  - "استخدم تحديد موقع أدبيات EJ لهذه المهمة"
  - "ساعدني في تطبيق تحديد موقع أدبيات EJ على مشروعي الحالي"
---

# Literature Positioning & Introduction (ecj-literature-positioning)

## When to trigger

- The related-work section reads as an annotated list ("X did A. Y did B.")
- The introduction never states crisply what economics learns from this paper
- A reader outside your subfield cannot tell which literature the paper contributes to or why they should care
- You are unsure whether you have engaged the work the result speaks to across fields, not just your niche

## What EJ wants from positioning

EJ introductions are economic arguments aimed at a **broad international readership**, not literature catalogs for a subfield. Because EJ's defining bar is **broad interest plus a substantial contribution**, the intro must make a generalist economist — not only your closest five competitors — finish the first pages knowing: the economic question, why it matters widely, what was already known, the precise gap, and what you do about it. Positioning is judged on whether you placed the paper against the **right** literature *and* explained the stakes in terms a non-specialist grasps.

A frequent EJ failure is an intro written **for the subfield**: dense with niche citations and acronyms, with the broad relevance assumed rather than argued. Connect to the wider economic conversation (the theory or policy question the result bears on), then locate the precise contribution. EJ has a long history across all fields, so the canonical antecedent may be foundational and decades old — engage it, do not only cite the recent applied frontier.

## The EJ introduction arc (five moves)

1. **Hook / question** — the economic question and why it matters, in plain terms a generalist grasps in one paragraph.
2. **What we know** — the established understanding and the framing theory (author-date: the canonical references plus the live frontier), with enough context for an outsider.
3. **The gap / tension** — the specific thing prior work got wrong, conflated, or left untested. Be precise: a conflated channel, an untested prediction, a missing force.
4. **This paper** — what you do (model and/or identification), in two or three sentences, mechanism first.
5. **Findings + contribution** — the result, its economic interpretation, and the **broad, portable lesson**. Preview the mechanism evidence, not just the headline number.

A short "related literature" paragraph can follow, but the contribution must already be clear from moves 1–5. For a **short paper** (AER:Insights-style), compress this arc to roughly one page — the moves stay, the scaffolding shrinks.

## Positioning checklist

- [ ] The paper names the one or two literatures it contributes to, not five it merely touches
- [ ] The broad relevance is argued, not assumed — an outsider knows why to care by page two
- [ ] The framing theory / canonical antecedent the result speaks to is cited and engaged
- [ ] The gap is stated as an economic shortcoming, not "no one has used this data"
- [ ] **Author-date** citations throughout, consistent and complete (verify EJ's current reference style on the official page)
- [ ] Every claim about prior work is fair and would survive that author refereeing the paper
- [ ] The contribution is differentiated from the closest 2–3 papers explicitly
- [ ] The mechanism appears in the intro, not buried in section 5

## Anti-patterns

- A "related work" list with no synthesis and no stated tension
- An intro written for the subfield that assumes broad relevance instead of arguing it
- Citing only the recent applied frontier while ignoring the foundational theory the result confirms or overturns
- Overclaiming "first to show" when prior theory predicted it — credit the prediction, claim the test
- Strawmanning the closest competitor to manufacture a gap
- An intro that explains *what you did* before establishing *why economics needed it*

## Output format

```
【Target literatures】1... 2...
【Broad-relevance hook】why an outsider cares (one sentence)
【Framing theory engaged】refs (author-date; canonical antecedent if any)
【Gap / tension】the precise economic shortcoming in prior work
【Closest 3 papers】and how this differs from each
【Intro arc check】moves 1–5 present? [y/n each]
【Length mode】full-length / short-paper (one-page) intro
【Next】ecj-identification (or ecj-theory-model if model leads)
```
