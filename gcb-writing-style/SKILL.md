---
name: "gcb-writing-style"
name_ar: "أسلوب الكتابة لمجلة GCB"
description: >-
  Use when drafting or polishing the prose of a Global Change Biology (GCB) manuscript so it reads for a broad ecology / biogeochemistry / Earth-system audience within the journal's length and abstract limits. GCB rewards a clear mechanism, quantified results, and global-change significance. Guides style; it does not ghost-write the science.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - gcb
  - style
examples:
  - Use gcb writing style for this task
  - Help me apply gcb writing style to my current project
name_zh: "《Global Change Biology》写作风格"
description_ar: "يُستخدم عند صياغة أو صقل نثر مخطوطة Global Change Biology (GCB) ليُقرأ لجمهور واسع في علم البيئة / الكيمياء الجيولوجية الحيوية / علوم نظام الأرض ضمن حدود الطول والملخص للمجلة. تكافئ GCB الآلية الواضحة والنتائج المكممة وأهمية التغير العالمي. يرشد إلى الأسلوب؛ ولا يكتب العلم نيابة عنك."
description_zh: "打磨 Global Change Biology 稿件文字，使其面向生态、生物地球化学和地球系统广泛读者：突出机理与全球变化意义、量化所有结果，并遵守篇幅和摘要上限。"
examples_zh:
  - "帮我把 GCB 稿件的摘要改成先讲机理和全球变化意义"
  - "这篇 Global Change Biology 论文超出字数上限，帮我精简同时保留关键数据"
examples_ar:
  - "استخدم أسلوب الكتابة لمجلة GCB لهذه المهمة"
  - "ساعدني في تطبيق أسلوب الكتابة لمجلة GCB على مشروعي الحالي"
---

# Writing Style (gcb-writing-style)

A GCB paper must read for a **broad global-change audience** — ecologists, biogeochemists, and
Earth-system scientists who are not specialists in your system. Lead with the **mechanism** and the
**global-change significance**, quantify everything, and stay within the length and abstract limits.
Verify exact caps on the live guidelines page before submission.

## When to trigger

- Drafting the abstract, introduction, or discussion
- Cutting an over-length manuscript to the word ceiling
- Making system-specific work legible to a general GCB reader
- Final language polish before submission

## What GCB rewards

1. **Mechanism up front.** State the driver, the response, and the mechanism in the abstract and the
   first paragraphs — not buried in the discussion.
2. **Global-change significance early.** Say why this matters for understanding biological responses to
   global change, beyond a single site/species.
3. **Quantified claims.** Effect sizes with intervals and units in the abstract and results; avoid vague
   "increased significantly" without magnitude.
4. **Structured, disciplined abstract.** 300-word limit; state aim,
   approach, key quantitative result, and conclusion; 6–10 keywords.
5. **Honest scope.** Be explicit about the system, scale, and extrapolation limits — generality claimed
   only as far as the evidence reaches.
6. **Plain, active prose.** Define jargon; expand acronyms on first use; write for a reader outside your
   subfield.

## Length & structure
- Respect the article-type word ceiling; Research Articles currently route to an up to 8,000-word cap.
  Cut method minutiae to supporting information.
- Standard IMRaD for Primary Research Articles; argument-led structure for Opinions/Perspectives.

## Sentence-level rewrites for a global-change audience

GCB prose fails most often at the sentence, not the structure. This table pairs the broad-readership
weakness with the rewrite a general ecologist/biogeochemist can parse.

| Weak sentence | Why it fails at GCB | Rewrite |
|---------------|---------------------|---------|
| "Warming significantly increased flux." | No magnitude, no mechanism | "Warming raised CO2 efflux by 28% (95% CI 19–37%) via faster microbial turnover." |
| "Results have broad implications." | Significance asserted, not shown | "The feedback weakens the land carbon sink across temperate grasslands." |
| "We used GLMMs on the NPP data." | Undefined acronym for a non-specialist | "We fitted mixed models to net primary productivity (NPP)." |
| "This is the first record for our site." | Local novelty, not advance | "This resolves why prior syntheses disagreed on the response." |

## Worked micro-example (illustrative)

An abstract opens: "Climate change is a major threat to ecosystems. We sampled a grassland and analysed
the data." It states no driver magnitude, no mechanism, no result — a general GCB reader learns nothing.
Rewritten to GCB style: "Experimental warming of +2.4 C accelerated soil CO2 efflux by 28% (95% CI
19–37%; illustrative), driven by faster microbial substrate turnover, weakening the soil-carbon sink
across temperate grasslands." Aim, approach, quantified result, mechanism, and global-change
significance now sit in the first lines, inside the abstract cap. Numbers illustrative.

## Reviewer pushback on prose and the fix

- "Significance buried" → move the global-change consequence into the abstract and the opening
  paragraph.
- "No magnitude" → attach an effect size, interval, and unit to every key claim.
- "Too specialist to follow" → define jargon, expand acronyms on first use, and write for a reader
  outside your subfield.

## Anti-patterns

- An abstract that describes methods but never states the quantitative result or mechanism
- Burying the global-change significance until the last paragraph
- "Significant" with no effect size, interval, or unit
- Subfield jargon and undefined acronyms that a general GCB reader cannot follow
- Overclaiming generality beyond the evidence's scale/system

## Output format

```
【Mechanism stated early】driver → response in abstract + intro? [Y/N]
【Significance early】global-change relevance up front? [Y/N]
【Quantified】effect sizes + intervals + units in abstract/results? [Y/N]
【Abstract】word count (300-word limit) + 6–10 keywords
【Length】within article-type ceiling? [Y/N]
【Accessible】jargon/acronyms defined for general reader? [Y/N]
【Next】gcb-cover-letter
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers and writing tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — word/abstract caps and article types
