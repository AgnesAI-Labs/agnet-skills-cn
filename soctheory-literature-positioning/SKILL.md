---
name: "soctheory-literature-positioning"
name_ar: "تحديد موقع الأدبيات في Sociological Theory"
description: >-
  Use when locating a Sociological Theory (ST) manuscript in a tradition and conversation — naming whose theory you extend, challenge, or synthesize, and avoiding sibling-journal misattribution. Positions the argument; it does NOT build the concepts (soctheory-theory-construction) or frame the novelty (soctheory-contribution-framing).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - soctheory
  - literature
  - positioning
examples:
  - Use soctheory literature positioning for this task
  - Help me apply soctheory literature positioning to my current project
name_zh: "《Sociological Theory》文献定位"
description_ar: "استخدمه عند تحديد موقع مخطوطة Sociological Theory (ST) في تقليد ومحادثة — تسمية نظرية من تبني أو تتحدى أو تدمج، وتجنّب النسبة الخاطئة إلى المجلات الشقيقة. يحدّد موقع الحجة؛ ولا يبني المفاهيم (soctheory-theory-construction) أو يؤطّر الجِدّة (soctheory-contribution-framing)."
description_zh: "把《Sociological Theory》稿件放进它所延续、挑战或综合的理论传统与学术对话中，避免把参考文献排成扁平清单或误认近亲期刊，并在选文上理解 ST 与其他社会学刊的归属差别。"
examples_zh:
  - "帮我按 ST 的文献定位写清我的理论在跟哪些传统对话"
  - "审稿人问我在跟谁的理论争辩，帮我梳理并重写定位段"
examples_ar:
  - "استخدم تحديد موقع الأدبيات في Sociological Theory لهذه المهمة"
  - "ساعدني في تطبيق تحديد موقع الأدبيات في Sociological Theory على مشروعي الحالي"
---

# Literature Positioning: Which Tradition, Which Conversation (soctheory-literature-positioning)

## When to trigger

- The theoretical problem is set, but you cannot name the conversation it lives in
- Reviewers would ask "whose theory are you arguing with?"
- Your references read as a flat list rather than a positioned intervention
- You are unsure whether a famous paper you lean on was even published in ST (a real trap)

## Why positioning is decisive at ST

At a theory journal, the first reviewer question is *what tradition are you intervening in and
how?* ST work almost always enters one (or bridges two) of the live conversations in
sociological theory and makes a deliberate move within it: **extend**, **challenge**,
**reconstruct**, or **synthesize**. A paper that does not place itself reads as freestanding
speculation and is desk-reject-prone. Reed's "Justifying Sociological Knowledge" (ST 2008,
26(2):101–129) is a reminder that the tradition you stand in also fixes the *warrant* you owe.

## Map the live conversations

ST is pluralistic. Identify which stream(s) your problem belongs to and read the recent ST
pieces in it — reviewers are usually drawn from exactly that stream.

| Conversation | Touchstones (durable, not volatile) | Typical move |
|--------------|-------------------------------------|--------------|
| Field theory | Bourdieu; field/capital/habitus | reconceptualize a field's logic |
| Social mechanisms / analytical sociology | mechanism-based explanation | specify a new mechanism |
| Pragmatism / cultural-cognitive | habit, problem-situations, dual-process | re-theorize action/culture |
| Cultural sociology | meaning, classification, performance | sharpen a cultural concept |
| Systems theory | Luhmann; communication, differentiation | extend a systems distinction |
| Relational sociology | transactions, ties, processes | shift substance → relation |
| Metatheory / philosophy of explanation | warrant, interpretation, abduction | clarify a logic of inference |

## The four positioning moves

1. **Extend** — accept a tradition's premises and push its concepts into new terrain.
2. **Challenge** — show a tradition's concept is incoherent, under-specified, or wrong, and repair it.
3. **Reconstruct (history of theory)** — re-read a classic (Weber, Durkheim, Simmel, Bourdieu)
   so that the tradition does new work today.
4. **Synthesize** — bridge two conversations so their combination yields propositions neither
   could state alone.

State your move explicitly: "We *extend* field theory by…", not "We draw on Bourdieu."

## Sibling-journal misattribution guard (verify before citing)

Theory readers know the canon, and a wrong venue attribution costs credibility immediately.
Several papers people "remember" as ST were published elsewhere:

- **Emirbayer, "Manifesto for a Relational Sociology" — _American Journal of Sociology_ 1997,
  NOT ST.**
- **Gross, "A Pragmatist Theory of Social Mechanisms" — _American Sociological Review_ 2009,
  NOT ST.**
- **Martin, "What Is Field Theory?" — _American Journal of Sociology_ 2003, NOT ST.**
- **Lizardo, "Improving Cultural Analysis" — _American Sociological Review_ 2017, NOT ST**
  (his _dual-process_ paper, Lizardo et al. 2016, IS in ST).

When in doubt, confirm the venue on `journals.sagepub.com` (ST is `stx`) before listing a paper
as ST. See `resources/exemplars/library.md` for a web-verified ST set.

## Checklist

- [ ] The conversation(s) the paper intervenes in are named
- [ ] The positioning move is explicit (extend / challenge / reconstruct / synthesize)
- [ ] The recent, live ST conversation is cited — not only the classics
- [ ] Every attributed paper's venue is verified (no ST/ASR/AJS mix-ups)
- [ ] The references read as a positioned intervention, not a flat list
- [ ] Classical sources (Weber/Durkheim/Simmel/Bourdieu) are read in service of the move, not name-dropped

## Anti-patterns

- "We draw on Bourdieu/Luhmann/pragmatism" with no specified move
- A reference list that surveys everything and intervenes in nothing
- Citing a sibling-journal paper as if it appeared in ST (canon error)
- Engaging only seminal works and ignoring the current ST conversation
- Positioning against a strawman version of the tradition

## Output format

```
【Conversation(s)】[field theory / mechanisms / pragmatism / cultural / systems / relational / metatheory]
【Positioning move】extend / challenge / reconstruct / synthesize
【Whose theory】[named tradition + key interlocutors]
【Venue check】all attributions verified (ST vs. ASR/AJS): yes / fix [...]
【Recent ST conversation cited】yes / add [...]
【Next step】soctheory-theory-construction
```
