---
name: "restud-rebuttal"
name_ar: "REStud — الرد على المحكمين"
description: >-
  Use when a referee report or R&R has arrived for a The Review of Economic Studies (REStud) manuscript and a point-by-point response letter plus aligned manuscript revisions are needed. Structures the revision and the letter; does not redo the science from scratch.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - restud
  - rebuttal
examples:
  - Use restud rebuttal for this task
  - Help me apply restud rebuttal to my current project
name_zh: "《The Review of Economic Studies》审稿回复"
description_ar: "يُستخدم عند وصول تقرير محكم أو قرار R&R لمخطوطة في The Review of Economic Studies (REStud) عند الحاجة إلى خطاب رد نقطة بنقطة وتعديلات متسقة على المخطوطة. يبني هيكل المراجعة والخطاب؛ ولا يعيد إجراء العلم من الصفر."
description_zh: "收到《The Review of Economic Studies》（REStud）的审稿报告或 R&R 后，组织逐条回复信并同步修改稿件：遵循先改稿件、后写回信的原则，协调多位审稿人的冲突意见，并针对该刊跨轮打磨论文的传统安排修改与答复。"
examples_zh:
  - "REStud 给了 R&R，帮我先修改稿件再组织逐条回复信"
  - "两位 REStud 审稿人意见冲突，回复信里怎么协调又不自相矛盾？"
examples_ar:
  - "استخدم REStud — الرد على المحكمين لهذه المهمة"
  - "ساعدني في تطبيق REStud — الرد على المحكمين على مشروعي الحالي"
---

# REStud Rebuttal (restud-rebuttal)

## When to trigger

- A decision letter with referee reports has arrived (R&R, or reject-and-resubmit)
- The user has a revised draft and needs the response letter
- The user is unsure which comments to concede, clarify, or push back on
- Multiple referees disagree and the response must reconcile them without contradiction

## REStud revision philosophy

REStud is known for **developing strong papers across rounds** with demanding referees. Treat the R&R as a collaboration, not a defense: the editor wants the paper to become publishable. The strongest response **revises the manuscript first, then writes the letter against the revised version** — never the other way around. Two REStud-specific facts to plan for: (1) referees are anonymous to you (the official guidelines do not ask authors to anonymize), so address "Referee 2" by number; (2) acceptance is conditional on the **Data Editor's pre-publication reproducibility check** (AEA DCAS, Zenodo deposit — see `restud-replication-package`), so a revision that adds empirical results must keep the replication package in lockstep — do not promise a number you cannot regenerate from the deposit. Push new proofs and bulky robustness into the **online appendix** and point to them from the letter.

## Triage every comment

Classify each referee point into one of four actions:

1. **Concede + fix.** The referee is right; make the change and say so plainly. Most comments are this. Conceding gracefully builds credibility for the few points you contest.
2. **Clarify.** The referee misread because the text was unclear. Fix the text so the *next* reader does not misread, then explain the clarification. Do not just say "the referee misunderstood" — that blames the reader.
3. **Push back (rarely).** The referee is wrong on substance. Push back only with evidence — a citation, a new result, a proof — and only on points that matter. Pick these battles sparingly.
4. **Decline (rarely, with reason).** A request is out of scope or would change the paper into a different paper. Decline respectfully, explain why, and offer the smaller version of what they want if possible.

## The response letter

Structure:

- **Cover note to the editor.** Thank the editor, summarize the main changes in a short paragraph, and flag any place where referees disagreed and how you reconciled them.
- **Per-referee sections.** For each referee, restate each comment (quoted or paraphrased faithfully), then the response: the action taken and **the exact location in the revised manuscript** (section, page, table number).
- **Tone:** professional, specific, non-defensive. Every "we have done X" must point to where.

Format each response as:

```
Comment R2.3: "[faithful quote of the referee's point]"
Response: We agree / We have clarified / We respectfully note ...
Change: [what changed] — see Section 4.2, p. 14, and new Table 5.
```

## Reconciling conflicting referees

When two referees want opposite things, do not silently satisfy one and ignore the other. State the tension to the editor, choose the resolution that serves the paper, and explain the choice. The editor adjudicates — give them what they need to back you.

## Checklist

- [ ] Manuscript revised *before* the letter was written
- [ ] Every comment triaged (concede / clarify / push back / decline)
- [ ] Each response cites the exact revised location (section, page, exhibit)
- [ ] Push-backs are evidence-backed and few
- [ ] Declines are respectful and offer a smaller alternative
- [ ] Conflicting referee requests reconciled explicitly for the editor
- [ ] Tone professional and non-defensive throughout

## Anti-patterns

- Writing the letter against the old draft, so "see p. 14" points to the wrong place
- "The referee misunderstood" with no text fix — blaming the reader
- Pushing back on many points; it reads as unwillingness to revise
- Conceding a point in the letter but not actually changing the manuscript
- Silently ignoring one of two conflicting referees
- A letter that argues the paper's importance instead of answering the comments

## Output format

```
【DECISION TYPE】R&R | reject-and-resubmit | minor revision
【COMMENTS TRIAGED】concede X / clarify Y / push-back Z / decline W
【MANUSCRIPT REVISED FIRST】yes / no
【CONFLICTS RECONCILED】[...]/none
【LETTER STATUS】drafted with exact-location cites
【NEXT SKILL】restud-submission (resubmit) | restud-robustness (if new results needed)
```
