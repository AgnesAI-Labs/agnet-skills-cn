---
name: "prl-scope-fit"
name_ar: "ملاءمة نطاق PRL"
description: >-
  Use when deciding whether a physics result clears Physical Review Letters' importance-and-broad-interest gate, or whether it belongs in Physical Review A–E / PR Research. Diagnoses venue fit; does not write or frame the result.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - prl
  - scope
  - fit
examples:
  - Use prl scope fit for this task
  - Help me apply prl scope fit to my current project
name_zh: "《Physical Review Letters》期刊匹配"
description_ar: "يُستخدم عند تحديد ما إذا كانت نتيجة فيزيائية تجتاز بوابة الأهمية والاهتمام الواسع لدى Physical Review Letters، أو ما إذا كانت تنتمي إلى Physical Review A–E / PR Research. يشخّص ملاءمة المحفل؛ ولا يكتب النتيجة أو يؤطرها."
description_zh: "判断一项物理成果能否通过 Physical Review Letters（PRL）的「重要性与广泛兴趣」双重门槛，还是应投 Physical Review A–E 或 Physical Review Research：技能围绕结论是否实质推进领域、非本子领域物理学家是否关心来做选刊诊断。只判断期刊契合度，不撰写或框定结果。"
examples_zh:
  - "我这个凝聚态结果够不够 PRL 的重要性与广泛兴趣门槛，还是该投 PRB"
  - "帮我评估这篇物理评论快报备选稿件的广泛性，并提出若改投 PR Research 该怎么调整"
examples_ar:
  - "استخدم ملاءمة نطاق PRL لهذه المهمة"
  - "ساعدني في تطبيق ملاءمة نطاق PRL على مشروعي الحالي"
---

# PRL Scope Fit (prl-scope-fit)

## When to trigger

- You suspect the result is solid but may be "incremental" or "specialist"
- You cannot articulate why a physicist outside your subfield should care
- A coauthor asks "PRL or Phys. Rev. B?"
- An editor has previously bounced similar work on importance/breadth grounds
- Before investing in figures and prose, you want a go / no-go on venue

## The two-part gate (both must pass)

PRL publishes Letters across **all** of physics — condensed matter, AMO, particle/nuclear, gravitation/astro, statistical/soft, quantum information, and more. The gate is two tests, AND-ed:

1. **Importance** — Does the result substantially advance its field? A genuinely new effect, a decisive measurement, a qualitative resolution of an open problem, a method that unlocks previously inaccessible regimes.
2. **Broad interest** — Would physicists *outside* the immediate subfield want to know this? A result is broad if it changes how a neighboring community thinks, transfers a technique, or settles a question of general physical principle.

A correct, careful, but incremental result can **pass rigor and still fail the gate**. That is the most common PRL rejection mode and it is not a quality judgment — it is a venue judgment.

## Decision table

| Situation                                                              | Verdict                          |
|------------------------------------------------------------------------|----------------------------------|
| New phenomenon / qualitative surprise + clear cross-subfield relevance | PRL — strong fit                 |
| Decisive measurement settling an open, widely-discussed question       | PRL — strong fit                 |
| Method enabling a regime others could not reach, with general appeal    | PRL — fit (frame the breadth)    |
| Solid result, narrow audience, "next step" in an established program    | Phys. Rev. A–E (subfield match)  |
| Thorough archival study, full parameter sweeps, specialist detail       | Phys. Rev. B/D/E / PR Research   |
| Sound but inconclusive / preliminary; needs more data                   | PR Research or hold              |
| Confirmation of an expected result with no new principle                | Specialized PR journal           |

## How to stress-test the gate

- **The neighbor test**: name a specific physicist in a *different* subfield and state, in one sentence, why they would read this. If you cannot, broad interest is weak.
- **The headline test**: write the result as a one-line APS *Physics* highlight. If the headline is "we measured X more precisely," importance is likely incremental.
- **The displacement test**: what prior belief does this overturn, sharpen, or unlock? "Nothing, it extends" → specialist.
- **The self-citation test**: if the natural citing audience is only your own group and two others, breadth is narrow.

## Checklist

- [ ] The single most important claim is stated in one sentence
- [ ] Importance is articulated (new effect / decisive measurement / unlocked regime), not just "novel"
- [ ] Broad interest is named for a concrete out-of-subfield audience
- [ ] You can name the prior belief the result changes
- [ ] You have honestly considered whether PR A–E / PR Research is the better venue
- [ ] If borderline, you have a breadth argument ready for the cover letter

## Anti-patterns

- Equating *novel* with *important* — PRL rewards significance, not mere first-ness
- Claiming broad interest by listing applications that do not follow from the result
- Submitting a "letterized" version of a long specialist paper to dodge the breadth gate
- Ignoring that editors can decline a correct Letter purely on importance/breadth

## Output format

```
【Central claim】one sentence
【Importance】new effect / decisive measurement / unlocked regime / resolves open question
【Broad interest】named out-of-subfield audience + why they care
【Prior belief changed】...
【Verdict】PRL strong / PRL with breadth framing / retarget to PR A–E / PR Research
【Next】prl-results-framing (if PRL) or retarget venue
```

> Scope and venue norms are durable, but specific submission categories evolve — verify on the official APS / PRL author page.
