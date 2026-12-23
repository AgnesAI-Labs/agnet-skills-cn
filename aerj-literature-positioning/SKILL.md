---
name: "aerj-literature-positioning"
name_ar: "تحديد موقع الأدبيات AERJ"
description: >-
  Use when positioning an American Educational Research Journal (AERJ) manuscript in the literature. AERJ readers span the whole field, so the paper must engage the literatures a general education-research audience expects and speak past its own subfield. Builds the positioning argument; it does not write the literature review for you.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aerj
  - literature
  - positioning
examples:
  - Use aerj literature positioning for this task
  - Help me apply aerj literature positioning to my current project
name_zh: "《American Educational Research Journal》文献定位"
description_ar: "يُستخدم عند تحديد موقع مخطوطة American Educational Research Journal (AERJ) في الأدبيات. يمتد قرّاء AERJ على المجال كله، لذا يجب أن تتناول الورقة الأدبيات التي يتوقعها جمهور أبحاث التعليم العام وأن تتجاوز مجالها الفرعي. يبني حجة التموقع؛ ولا يكتب مراجعة الأدبيات لك."
description_zh: "帮助《American Educational Research Journal》（AERJ）稿件面向整片教育研究领域定位：梳理领域争论与空白，连通政策、组织、公平及学习、教学、发展等读者期待的文献，而不是只和本子领域对话。"
examples_zh:
  - "审稿人说我只跟小圈子对话，帮我重写引言让 AERJ 全体读者都能进入对话"
  - "怎么组织文献综述才能既覆盖政策文献又覆盖学习科学文献？"
examples_ar:
  - "استخدم تحديد موقع الأدبيات AERJ لهذه المهمة"
  - "ساعدني في تطبيق تحديد موقع الأدبيات AERJ على مشروعي الحالي"
---

# Literature Positioning (aerj-literature-positioning)

An AERJ paper must locate itself in the **field-wide** conversation, not just a niche citation cluster.
The literature review establishes the gap, the stakes, and why this study advances understanding for a
general education-research reader.

## When to trigger

- Drafting or revising the literature/background section
- A reviewer said the paper "doesn't engage the relevant literature" or "talks only to insiders"
- Establishing the gap the study fills and why it matters broadly
- Reconciling literatures across subfields or methods

## How to position

1. **Map the conversation, not a pile of citations.** Organize by debate or construct, not by author.
   Show the reader the shape of what is known and where it disagrees.
2. **Engage what AERJ readers expect.** Cite the field-defining and lens-relevant work (policy /
   organizational / equity literatures; learning / teaching / development literatures), plus the
   methodological literature your design rests on.
3. **Name the gap precisely.** Not "little is known" — specify the unanswered question, the unresolved
   tension, or the untested mechanism your study addresses.
4. **Cross subfields deliberately.** Connect to at least one adjacent literature so the contribution
   reads as field-wide, not subfield-only.
5. **Set up the framework.** The review should hand off cleanly to `aerj-theory-and-framework`: the gap
   motivates the conceptual frame.

## The "so what for the field" test

Write one sentence a researcher in a *different* education subfield would underline. If the only people
who would care are already in your niche, broaden the framing or the literatures you engage.

## Anti-patterns

- Citation dumping with no synthesis or argument
- Reviewing only your own subfield's recent work; ignoring foundational or adjacent literatures
- A gap stated as "no one has studied X in this exact setting" with no broader stake
- Strawmanning prior work rather than engaging its strongest version
- Mismatched citations to the wrong education-research debate

## What AERJ reviewers expect a review to engage

Because AERJ readers span the whole field, referees probe whether the review reaches
beyond the author's home cluster. Map your citations against the literatures each lens's reviewers
treat as table stakes.

| Lens | Literatures referees expect engaged | Engaging-only-your-niche tell |
|---------|-------------------------------------|-------------------------------|
| Policy/institutional | Policy/governance, organizational, stratification/equity, plus the relevant methods literature | Only program-evaluation cites from one district context |
| Teaching/learning/development | Learning sciences, instruction/curriculum, developmental/cognitive, plus measurement literature | Only recent intervention RCTs in one content area |
| Either | The foundational statement of each construct you invoke | Citing textbook glosses instead of the canonical source |

## Worked positioning vignette (illustrative)

A quasi-experimental evaluation of a **dual-language immersion program** initially cites only recent
bilingual-education impact studies. A general AERJ reader cannot see why the field should care. The
positioning fix maps the paper onto two debates — *language-as-resource vs language-as-problem*
framing (a constructs debate) and *how schools allocate access to enrichment tracks* (a policy/institutional
stratification debate) — then names the precise gap: prior work estimates average effects but never
tests the access mechanism. With an illustrative effect of **0.22 SD** on biliteracy, the contribution
now reads as advancing a field-wide conversation about access, not a program report.

## Referee pushback and the venue-specific fix

- *"This talks only to insiders."* → Add the cross-subfield link sentence a researcher elsewhere
  would underline; reorganize by debate, not by author.
- *"The gap is just an empty cell in a table."* → Reframe the gap as an unresolved tension or untested
  mechanism with stakes for the field.
- *"You straw-man the prior literature."* → Engage the strongest version of the work you displace,
  then show what your design adds.

## Output format

```
【Conversation map】the 2–4 debates/constructs the paper sits within
【Gap】the precise unanswered question / unresolved tension
【Cross-subfield link】the adjacent literature engaged
【So-what-for-the-field】the underline-able sentence
【Hand-off】how the gap motivates the framework
【Next】aerj-theory-and-framework
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers (APA 7th) and literature tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — AERJ scope and field-wide literature expectations
