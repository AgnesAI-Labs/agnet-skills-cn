---
name: "anmath-length-management"
name_ar: "إدارة طول مخطوطة Annals of Mathematics"
description: >-
  Use when controlling the length of a pure-mathematics manuscript for Annals of Mathematics — math papers may be long, but every section must be necessary; this skill cuts bloat and padding while keeping the proof complete and gap-free. Late-stage; run after the proof and architecture are fixed.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - anmath
  - length
  - management
examples:
  - Use anmath length management for this task
  - Help me apply anmath length management to my current project
name_zh: "《Annals of Mathematics》篇幅控制"
description_ar: "يُستخدم عند التحكم في طول مخطوطة رياضيات بحتة لمجلة Annals of Mathematics — قد تكون أوراق الرياضيات طويلة، لكن يجب أن يكون كل قسم ضروريًا؛ تقلل هذه المهارة الحشو والزخم مع إبقاء البرهان كاملًا وبلا ثغرات. مرحلة متأخرة؛ تُشغَّل بعد تثبيت البرهان والهيكل."
description_zh: "控制 Annals of Mathematics 纯数学稿件的篇幅：数学论文可以长，但每一节都必须有必要，技能帮助删去背景冗赘和重复解释，同时保持证明完整无缺口，适合证明和结构定型后的后期。"
examples_zh:
  - "我的论文背景和预备知识比新结果还长，帮我删减冗余但不破坏证明完整性"
  - "这段论证太重复了，帮我看能不能精简又不用『显然成立』糊弄过去"
examples_ar:
  - "استخدم إدارة طول مخطوطة Annals of Mathematics لهذه المهمة"
  - "ساعدني في تطبيق إدارة طول مخطوطة Annals of Mathematics على مشروعي الحالي"
---

# Length Discipline (anmath-length-management)

## When to trigger

- The paper has grown long and you cannot defend every section's necessity
- Background or preliminaries dwarf the actual new mathematics
- The same idea is explained several times in different words
- You feel pressure to "say it is easy to see" to shorten a hard step — stop

## The principle: long is fine, bloated is not

Annals papers can be long — a deep result may require many pages. Length is **not** a defect.
**Bloat** is: material that does not advance the proof, padding, repetition, or restating
known background at textbook length. The test for every paragraph is necessity, not size.

| Question | If "no" → |
|----------|-----------|
| Does this paragraph advance the proof or its understanding? | Cut or compress it |
| Is this background needed to read *this* paper specifically? | Replace with a precise citation |
| Have I already said this elsewhere? | Delete the repetition |
| Could this routine computation be summarized + appendixed? | Move to appendix (anmath-supplementary) |
| Is this section's job stated in one line at its top? | If not, the section may be unfocused |

## Calibrating against verified Annals papers

There is no page limit to game at this venue. The verified landmarks in
`resources/exemplars/library.md` span roughly 50 pages (Zhang 2014) to about 100
(Marques–Neves 2014; Wiles 1995); what they share is density — nearly every page is new
mathematics or the minimum scaffolding a verifier needs. Because refereeing here is
line-by-line verification, often over a year, every non-essential page taxes the one
expert whose verdict decides the paper: cutting bloat shortens the verification
critical path.

## What to compress vs. what to keep

**Compress / cut**
- Textbook-level background that a citation handles
- Repeated re-statements of the strategy in slightly different words
- Over-long motivational prose that delays the mathematics
- Routine multi-page computations (summarize result in text, push detail to appendix)

**Never cut for length**
- The crux / new idea — it stays in full
- Any step a referee must check to believe the theorem
- Hypotheses, quantifiers, and constant dependence
- Precise statements of external results you invoke

> Shortening must never create a gap. If a step is long *because it is hard*, that length
> is earned — keep it. The forbidden shortcut is replacing a hard step with "it is easy to
> see" (see anmath-writing-style).

## Section-necessity pass

- For each section, write one sentence stating why it is necessary. If you cannot, the
  section is a candidate for merging, compressing, or appendixing.
- Check that preliminaries are proportionate to their use — recall only what the paper uses.
- Confirm appendices carry length relief, not hidden essentials.

## Worked micro-example: compressing preliminaries without creating a gap

**Before** (textbook restatement, roughly a page): "We now recall the theory of X,"
followed by a dozen displayed definitions and three re-proved lemmas from a standard
reference.

**After** (citation-anchored, six lines): "We use the theory of X as developed in
[R, §2–3], and recall verbatim the two statements we invoke: Theorem 2.4 of [R] and
Lemma 3.1 of [R], in the notation fixed above."

The cut keeps every statement the proof invokes and deletes only what the reader can
retrieve from [R] — no checkable step removed, no gap created.

## Checklist

- [ ] Every section has a one-line justification of necessity
- [ ] Length is calibrated against comparable verified Annals papers, not a page target
- [ ] Textbook background is replaced by precise citations
- [ ] No idea or strategy statement is repeated unnecessarily
- [ ] Routine long computations are summarized in text and detailed in an appendix
- [ ] No step was shortened in a way that introduces a gap
- [ ] The crux and all referee-checkable steps remain in full
- [ ] Overall length is defensible: every page earns its place

## Anti-patterns

- Padding preliminaries with background the paper never uses
- Restating the proof strategy three times to fill space
- Cutting a hard step to "it is easy to see" to hit a length target (a fatal gap)
- A 90-page paper where 30 pages are recycled background
- Burying the new contribution under disproportionate motivational prose
- Trimming hypotheses or constant-dependence statements to save lines

## Output format

```
【Total length】~N pages
【Sections without necessity justification】... → compress / merge / appendix
【Background to replace with citation】...
【Repetition removed】...
【Computations moved to appendix】... → anmath-supplementary
【Gap introduced by cutting?】no / FIX (return to anmath-writing-style)
【Next step】anmath-cover-letter
```
