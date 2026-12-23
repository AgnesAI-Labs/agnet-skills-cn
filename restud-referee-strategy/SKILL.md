---
name: "restud-referee-strategy"
name_ar: "REStud — استراتيجية المحكمين"
description: >-
  Use when anticipating the referee pool and their likely objections for a The Review of Economic Studies (REStud) manuscript, and when pre-empting those objections in the paper before submission. Maps reviewers and hardens the paper against them; does not write the rebuttal (that is restud-rebuttal).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - restud
  - referee
  - strategy
examples:
  - Use restud referee strategy for this task
  - Help me apply restud referee strategy to my current project
name_zh: "《The Review of Economic Studies》审稿人策略"
description_ar: "يُستخدم عند توقع مجموعة المحكمين واعتراضاتهم المحتملة على مخطوطة في The Review of Economic Studies (REStud)، وعند استباق تلك الاعتراضات في الورقة قبل الإرسال. يرسم خريطة المراجعين ويحصّن الورقة ضدهم؛ ولا يكتب الرد (وهو مهمة restud-rebuttal)."
description_zh: "投稿《The Review of Economic Studies》（REStud）前预判可能的审稿人群体及其质疑：结合该刊审稿人可见作者身份的特点，决定建议或回避哪些审稿人、哪些稳健性检验提前放进正文、哪些留作后续补充，并主动直面设计或模型中的薄弱点。"
examples_zh:
  - "投稿 REStud 前帮我预判审稿人可能的攻击，并规划哪些稳健性检查提前放进正文"
  - "REStud 投稿表里建议和回避审稿人怎么写？帮我想一份策略"
examples_ar:
  - "استخدم REStud — استراتيجية المحكمين لهذه المهمة"
  - "ساعدني في تطبيق REStud — استراتيجية المحكمين على مشروعي الحالي"
---

# REStud Referee Strategy (restud-referee-strategy)

## When to trigger

- Before submission, to pre-empt the objections a demanding referee will raise
- When choosing suggested / opposed referees in the submission form
- When deciding which robustness checks to include up front vs. hold in reserve
- When the design or model has a known soft spot you want to confront proactively

## How REStud refereeing works

REStud's official submission guidelines ask for author names and affiliations on the title page and do not describe blind review, so assume referees can see who you are while you cannot see them (see `restud-submission`). Papers are handled by editors drawn from the active frontier; the Joint Managing Editors (2026: Jan De Loecker, KU Leuven, IO/applied econometrics; Antonio Penta, UPF, micro theory / mechanism design; Jakub Steiner, Zurich/CERGE-EI, behavioral/information economics) span both theory and applied work, reflecting the journal's balanced identity — so anticipate either a theory-leaning or an applied-leaning reader depending on who handles you. REStud is also known for **demanding referees** and for **constructively developing strong papers across rounds**. Two implications:

1. The first report is rarely an accept; a strong paper typically earns an R&R with substantive requests. Plan the submission so the *first* report's requests are ones you can satisfy, not ones that kill the paper.
2. Referees expect state-of-the-art design (empirics) or complete, correct proofs (theory). The fastest path to rejection is a soft spot the referee can name in one sentence that you did not address.

## Mapping the referee pool

- **Identify the 3–5 most likely referees.** They are the inner-ring authors from `restud-literature-positioning` — the people whose work you are closest to. Assume the referee *is* the author of the nearest paper.
- **For each, predict the objection.** "This author will ask why we don't use their estimator / their data / their setting." Pre-empt it in the text.
- **Predict the methodological referee.** Beyond the topic expert, REStud often uses a methods-focused referee. For empirics, that means the modern-estimator and inference objections; for theory, the assumption-minimality and proof-completeness objections.

## Pre-empting, not hiding

- Address the single most plausible alternative explanation **in the main text**, not buried in an appendix.
- For the design's soft spot, include the diagnostic that confronts it (the placebo, the sensitivity bound, the alternative estimator) rather than hoping it goes unnoticed.
- Cite the likely referee's relevant work where genuinely relevant — not as flattery, but because their result is part of the positioning.

## Suggested / opposed referees

- **Suggested:** scholars who know the subfield, have relevant publications, and are not collaborators or advisors (conflicts disqualify them). Aim for genuine experts, not friends.
- **Opposed:** only with a real conflict (direct competitor with a working paper on the same question, a personal conflict). Over-listing opposed referees signals defensiveness.
- Verify the current submission system's referee-suggestion fields and limits on the journal's official page.

## Sequencing checks for the first round

Because REStud develops papers across rounds, structure the submission so the first report is survivable:

- **Front-load the design's hardest diagnostic.** Put the placebo / sensitivity bound / alternative estimator in the main text, so the referee sees you already did it.
- **Hold a reserve.** Keep one or two additional robustness exercises ready but not in the paper, so an R&R request can be answered with new evidence rather than a promise.
- **Anticipate the "scope" request.** Demanding referees often ask to extend the result (another setting, another mechanism, a generalization of the model). Decide in advance which extensions are feasible and which would turn it into a different paper.
- **Map theory and empirics consistency.** If the paper has both, the referee will check that the model's assumptions match the estimation sample — confirm this before they do.

## Checklist

- [ ] 3–5 likely referees identified from the inner-ring literature
- [ ] Predicted objection written for each, and pre-empted in the text
- [ ] Methods-referee objections (estimator / inference / proof-completeness) addressed
- [ ] Most plausible alternative explanation confronted in the main text
- [ ] Design soft spot has a diagnostic that addresses it
- [ ] Suggested referees are real experts, not collaborators
- [ ] Opposed referees limited to genuine conflicts

## Anti-patterns

- Submitting without asking "who referees this, and what will they want?"
- Hiding the design's soft spot and hoping the referee misses it (a demanding REStud referee will not)
- Suggesting friends as referees — editors discount obviously friendly suggestions
- Listing many opposed referees, which reads as defensiveness
- Treating the first report as a verdict rather than the start of a development process

## Output format

```
【LIKELY REFEREES】[author — predicted objection — pre-empted? where]
【METHODS-REFEREE RISKS】[estimator / inference / proof gaps]
【SOFT SPOT】<the one-sentence objection> — confronted in: <section>
【SUGGESTED REFEREES】[experts, non-conflicted]
【OPPOSED REFEREES】[genuine conflicts only, or "none"]
【NEXT SKILL】restud-submission
```
