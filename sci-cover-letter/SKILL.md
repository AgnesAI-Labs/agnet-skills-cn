---
name: "sci-cover-letter"
name_ar: "خطاب التغطية لمجلة Science"
description: >-
  Use when writing the editor-facing cover letter for Science (AAAS) — a tight, significance-forward pitch, not a summary, that lets the editor decide within two minutes whether the paper clears the broad-interest bar and should go out for external review.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - sci
  - cover
  - letter
examples:
  - Use sci cover letter for this task
  - Help me apply sci cover letter to my current project
name_zh: "《Science》投稿信"
description_ar: "يُستخدم عند كتابة خطاب التغطية الموجه إلى المحرر لمجلة Science (AAAS): عرض مكثف يبرز الأهمية لا ملخص، يتيح للمحرر أن يقرر خلال دقيقتين ما إذا كانت الورقة تتجاوز معيار الاهتمام الواسع وتستحق الإرسال للمراجعة الخارجية."
description_zh: "撰写 Science（AAAS）给编辑看的投稿信：不是论文摘要，而是两分钟内讲清广泛科学意义的说服性陈述，帮助稿件通过编辑初筛进入外审。"
examples_zh:
  - "帮我写一封 Science 投稿信，突出这项工作的广泛意义"
  - "编辑两分钟内要判断值不值得送审，帮我改一封有说服力的投稿信"
examples_ar:
  - "استخدم خطاب التغطية لمجلة Science لهذه المهمة"
  - "ساعدني في تطبيق خطاب التغطية لمجلة Science على مشروعي الحالي"
---

# Cover Letter & Editor Pitch (sci-cover-letter)

## When to trigger

- Ready to submit and need the editor-facing letter.
- The current letter is a formality ("please find enclosed…") with no argument.
- You need to argue *broad significance* explicitly to survive triage.

## What the cover letter is for

Science editors triage fast. The letter must let an editor decide, in **under two minutes**, that the paper is plausibly broad enough to review. It is a **significance argument**, not a summary.

## Structure (≈ 250–400 words, one page)

1. **Opening claim (2–3 sentences).** The one-sentence advance (`sci-framing`) plus why it matters to a broad audience. Lead with the result, not the background.
2. **Why Science specifically (2–3 sentences).** Why this is general-interest, not specialist — what communities beyond your own will care and why now (`sci-framing` why-now trigger).
3. **What's new vs. prior work (2–3 sentences).** The decisive distinction from the closest prior papers, including any concurrent work. Pre-empt "isn't this known?".
4. **Format & logistics (short).** "We submit this as a Research Article. The work has not been published and is not under consideration elsewhere." If requesting the extended online format, say why the additional length is merited.
5. **Optional: suggested/excluded reviewers**, competing interests, related submissions, and any embargo/press considerations.

## The significance paragraph test

The editor should be able to copy your second paragraph into a referee-invitation email. If it reads as specialist or hedged, rewrite it.

## Logistics to include

- [ ] Statement of originality and exclusivity (not published / not under review elsewhere).
- [ ] Manuscript type (Research Article; standard vs extended online format) and rough length.
- [ ] Competing interests declaration (or "none").
- [ ] Related manuscripts (yours) in press/under review, if any.
- [ ] Suggested reviewers (a few) and opposed reviewers with brief reason, if applicable.
- [ ] Any prior submission/transfer history if relevant.

## Tone

- Confident, specific, quantified — but not grandiose. Editors discount "groundbreaking/unprecedented".
- No jargon walls; a chemistry editor should grasp a biology letter and vice versa.
- Short paragraphs; the whole letter fits on one page.


## Cover-letter pass for Science

Use this as a second-pass capability check. First lock the broad discovery claim, decisive evidence, uncertainty/limitations, and why the result belongs in a general-science weekly; then test whether the manuscript addresses general-science reviewers and editors who ask whether the result changes a broad field, is technically decisive, and can be understood outside the subdiscipline.

- **Primary move:** Make the letter a routing document: discovery, breadth, decisive evidence, policy/field implication, and compliance in one editor-facing argument.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against Nature for similar broad-scope novelty, PNAS for academy-wide breadth, specialist journals when the claim is field-internal; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Before/after: the significance paragraph

The second paragraph is the one an editor pastes into a referee invitation. Make it copy-ready:

- **Weak (summary register):** "In this manuscript we report the results of our study of protein T, which we characterized using cryo-EM and functional assays, revealing several interesting features of its conformational cycle."
- **Strong (significance register):** "We show that transporter T uses a previously unseen occluded intermediate to move substrate — a gating step that current models of secondary active transport omit. Because this state is conserved across the superfamily, the finding revises how a broad membrane-biology and biophysics community should model transport, and it explains prior anomalous kinetics that had no mechanistic account."

The strong version names the advance, the breadth (who beyond the subfield cares), and the consequence (what changes) — in three sentences an editor can forward unedited.

## Common cover-letter failure modes (and the fix)

| Failure mode | Why it triggers a bounce | Fix |
|--------------|--------------------------|-----|
| Reads as an abstract | Editor learns *what* you did, not *why it's broad* | Lead paragraph 2 with the consequence for a field |
| Superlatives, no numbers | Editors discount "groundbreaking" | Replace each adjective with a quantity or a decisive comparison |
| Omits concurrent work | Looks naive or evasive | One sentence: "Concurrent work X did Y; we differ by Z" |
| No originality statement | Administrative bounce | Add the not-published / not-under-review line explicitly |
| Buries the hook after logistics | Hook is missed in a 2-minute read | First sentence carries the advance |

## Output format

```
【One-line advance restated】 "..."
【Broad-significance paragraph】 reviewer-invitation-ready? yes/no
【Novelty vs closest prior/concurrent work】 stated? yes/no
【Manuscript type + length】 ...
【Logistics checklist】 originality / COI / suggested-opposed reviewers / related subs
【Next】 sci-submission
```

## Anti-patterns

- **Do not** summarize the abstract; argue significance instead.
- **Do not** use unsupported superlatives — quantify the advance.
- **Do not** omit the originality/exclusivity statement.
- **Do not** bury the hook below logistics; the first sentence carries the advance.
