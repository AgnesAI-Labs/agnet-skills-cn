---
name: "pmla-revision-and-response"
name_ar: "المراجعة والرد في PMLA"
description: >-
  Use when revising a PMLA (Publications of the Modern Language Association) essay after a decision and writing the response to readers' reports. PMLA essays receive at least two substantive reports and the Editorial Board decides, so the revision must answer every reader while protecting the argument and keeping the manuscript anonymous. Structures the revision and response; it does not fabricate evidence.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - pmla
  - revision
  - response
examples:
  - Use pmla revision and response for this task
  - Help me apply pmla revision and response to my current project
name_zh: "《PMLA》修回与审稿回复"
description_ar: "استخدمه عند مراجعة مقال في PMLA (Publications of the Modern Language Association) بعد قرار وكتابة الرد على تقارير القراء. تتلقى مقالات PMLA تقريرين جوهريين على الأقل وتقرر هيئة التحرير، لذا يجب أن تجيب المراجعة عن كل قارئ مع حماية الحجة وإبقاء المخطوطة مجهولة. يبني هيكل المراجعة والرد؛ ولا يختلق الأدلة."
description_zh: "在 PMLA 收到决定后修改论文并答复读者报告：回应至少两份（常为三份）实质性报告和编辑委员会，在保护论证的前提下逐条回应并继续保持匿名，不能编造证据。"
examples_zh:
  - "收到 PMLA 的修改再投决定，读者意见彼此矛盾，帮我规划修改并逐条回复"
  - "帮我起草 PMLA 修订说明，在保持匿名和论证完整的前提下回应每位读者"
examples_ar:
  - "استخدم المراجعة والرد في PMLA لهذه المهمة"
  - "ساعدني في تطبيق المراجعة والرد في PMLA على مشروعي الحالي"
---

# Revision & Response (pmla-revision-and-response)

PMLA essays receive **at least two, often three, substantive reports**, and the **Editorial Board**
makes the final decision. A request to revise is a real opening — but it is not acceptance. The
response must move *every* reader toward yes, strengthen the argument, and keep the manuscript blind.

## When to trigger

- A decision arrived asking you to revise and resubmit (or revise for reconsideration)
- Readers disagree with each other and you must reconcile their reports
- A reader asks for changes that would alter the essay's claims or scope
- Writing the cover note summarizing the revision for the editor and Board

## Strategy

1. **Read the editor's letter as the rubric.** The editor signals which points are decisive; address
   those first and most fully. The editor and Board adjudicate disagreements among readers.
2. **Point-by-point, every report addressed.** Quote each comment, then respond. Never skip one —
   silence reads as non-compliance.
3. **Concede or respond explicitly, with reasons.** For each comment: do what was asked (say where —
   section/page, new passage, revised reading), or **disagree respectfully with a reason** grounded in
   the text, the argument, or the criticism. A well-argued disagreement is more persuasive than a
   capitulation that weakens the essay.
4. **Reconcile conflicting readers openly.** When one reader wants the opposite of another, say so,
   choose a principled path, and explain the tradeoff to the editor — don't silently satisfy one and
   ignore the other.
5. **Protect the contribution.** Deepen the close reading and sharpen the stakes; resist changes that
   dilute the significant-problem claim that earned the invitation to revise. Defend scope rather than
   over-claiming.
6. **Keep it anonymous.** The revised manuscript is still **blind-reviewed** — no name, third-person
   self-reference, clean metadata, cover sheet separate (see `pmla-submission`). Keep MLA style intact
   (see `pmla-citation-and-style`).

## Response-letter format

For each reader comment:

```
> [Quoted reader comment]

Response: [What we revised / why we respectfully differ].
Change: [Section / page / passage where the revision appears].
```

Open with a short **summary of the main changes** for the editor and Board; group by reader; end each
entry with the location of every change so the editor can verify quickly.

## What is distinctive about revising for PMLA

- **The invitation is the only door.** PMLA will not consider **revised versions of manuscripts it
  previously declined** — an invitation to revise is the essay's one resubmission channel. Use it
  fully.
- **You are persuading a committee.** Recommended essays go to the **Editorial Board**, which meets
  with the editor to decide. Write the opening summary so a Board member who has read only the
  reports can see what changed and why.
- **The word range still binds** — **6,000–9,000 words including discursive notes** (Works Cited and
  translations excluded). If a reader asked for expansion, budget the cut elsewhere first.
- **New AI-assisted content must be cited** at resubmission, exactly as at first submission.
- **Anonymity runs until the final decision** — the author's name stays withheld from readers,
  Board, and editor — so the response letter itself must not identify you.

## Worked micro-example (one response entry)

*Weak:* "We thank Reader 2 for this helpful suggestion and have revised accordingly." — no location,
no reasoning, nothing a Board member can verify.

*Strong (schematic):* "Reader 2 finds the storm-scene reading 'assertive.' We agree the inference
was compressed: section 3 now quotes the two lines at issue and walks from diction to claim
(pars. 4–6). We retain the genre claim Reader 2 questions; note 6 states the reasoning." One
concession, one reasoned stand, every change locatable.

## Anti-patterns

- Ignoring or merging away a comment without a visible response
- Capitulating to a request that breaks the essay's argument just to please a reader
- A defensive or dismissive tone toward readers
- "We thank the reader" with no actual change or argued reason
- Adding material that quietly contradicts the original claim without acknowledging it
- Letting a self-identifying revision or acknowledgment slip in and break anonymity

## Output format

```
【Editor's decisive points】addressed first? [list]
【Coverage】every reader comment answered? [Y/N]
【Concede vs respond】each tagged with reason + change location
【Reader conflicts】reconciled and explained to the editor? [Y/N]
【Contribution protected】no dilution of the significant-problem claim? [Y/N]
【Anonymity + MLA style intact】[Y/N]
【Next】resubmit via ScholarOne
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — reports per essay, Editorial Board decision, anonymity policy
