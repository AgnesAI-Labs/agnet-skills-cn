---
name: "ajs-literature-positioning"
name_ar: "تحديد موقع الأدبيات AJS"
description: >-
  Use when positioning an American Journal of Sociology (AJS) manuscript within the literature so it reads as in dialogue with current sociology. AJS reviewers are assigned by readers who locate the paper's substantive area and method, and the journal prizes engagement with live theoretical debates. Maps the conversation; it does not write the literature review.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ajs
  - literature
  - positioning
examples:
  - Use ajs literature positioning for this task
  - Help me apply ajs literature positioning to my current project
name_zh: "《American Journal of Sociology》文献定位"
description_ar: "يُستخدم عند تحديد موقع مخطوطة American Journal of Sociology (AJS) في الأدبيات بحيث تُقرأ كحوار مع علم الاجتماع الراهن. يُعيَّن محكّمو AJS من قِبَل قرّاء يحددون المجال الموضوعي للورقة ومنهجها، وتقدّر المجلة التفاعل مع النقاشات النظرية الحية. يرسم خريطة الحوار؛ ولا يكتب مراجعة الأدبيات."
description_zh: "帮助把 AJS 稿件放进当下社会学的理论对话中，应对编辑和匿名审稿人依据实质领域与方法分配审稿的机制，理清论文在活跃理论争论中的位置和贡献。"
examples_zh:
  - "我的文献综述像流水账，帮我按 AJS 的偏好重构成参与社会学理论争论的定位"
  - "帮我找出这篇论文属于哪场社会学对话，并说明它相对哪些学者推进了一步"
examples_ar:
  - "استخدم تحديد موقع الأدبيات AJS لهذه المهمة"
  - "ساعدني في تطبيق تحديد موقع الأدبيات AJS على مشروعي الحالي"
---

# Literature Positioning (ajs-literature-positioning)

At AJS the literature section is where you prove the paper is **in dialogue with current sociology** —
the exact thing the journal screens for. AJS's assignment editors read a **blinded** manuscript to
infer its substantive area and method and then find reviewers who speak to it; your positioning is the
signal they read. This skill maps the conversation and locates your contribution in it.

## When to trigger

- Drafting or restructuring the literature/positioning section
- A reader said the paper "ignores obvious work," "reinvents the wheel," or "isn't in the conversation"
- Writing a **Comment** that must engage one published AJS paper precisely and fairly
- Deciding which debates to foreground for a generalist sociology readership

## How to position for AJS

1. **Name the conversation.** State the live theoretical or empirical debate the paper joins, in terms
   a generalist sociologist recognizes — not just your subfield's internal dispute.
2. **Locate the gap as a tension, not a hole.** AJS rewards papers that resolve or reframe a tension
   in the literature, not ones that merely fill an empty cell.
3. **Engage the strongest prior work, fairly.** Cite the best versions of the views you challenge;
   reviewers (often cross-method) will know them.
4. **Set up the theoretical payoff.** Positioning should hand off cleanly to `ajs-theory-building`:
   the gap you name is the contribution you will make.

## Comment-and-Reply positioning (AJS-distinctive)

If you are writing a **Comment** on a published AJS article:

- Engage **that specific paper** precisely — quote/represent its claim faithfully before critiquing.
- Make the critique **substantive and general**: it should teach the field something, not score points.
- Anticipate the **author's Reply** — AJS publishes both; a fair Comment survives the Reply.

## Positioning move table (gap-as-tension, AJS-style)

AJS rewards papers that resolve or reframe a tension, not ones that fill an empty cell. Diagnose the referee complaint, then upgrade:

| Referee signal | The AJS-specific fix |
|----------------|--------------------|
| "Reinvents the wheel." | locate the live debate and the strongest prior work |
| "Engagement with the classics missing." | situate against and extend a foundational theory |
| "Straw-mans the literature." | engage the best version of the view you challenge |
| "Subfield-only." | reframe the tension for the whole discipline |

Because the Assignment Board infers area and method from a blinded manuscript, positioning is the signal it reads to recruit cross-method referees — a subfield-only map invites a poor match. Illustrative: a paper framed as "schema research has not examined online communities" reads as descriptive; reframed as a tension between durable-schema and interactionist accounts that the author's case adjudicates, it engages a debate the discipline recognizes.

## Anti-patterns

- A subfield-only literature wall that a generalist reviewer cannot follow
- Straw-manning the work you challenge (cross-method reviewers will notice)
- "No one has studied X" framing instead of a genuine theoretical tension
- Citing for coverage rather than to locate the argument
- A Comment that misreads the target paper or critiques a claim it did not make


## Positioning pass for American Journal of Sociology

Treat this skill as an executable review pass, not a prose hint. First lock the social process, data leverage, causal or interpretive warrant, and theoretical payoff; then judge whether the current manuscript answers the venue's real reader: sociology reviewers who value deep theory, durable empirical leverage, and careful social-mechanism claims.

- **Do the pass:** Build a three-column map: incumbent conversation, unresolved tension, and this manuscript's delta; include one sibling-venue omission that would make a referee doubt the fit.
- **Return a ledger:** give `claim / evidence / risk / manuscript location` rows, so the next agent can edit rather than rediscover the issue.
- **Sibling guard:** compare against ASR for broader empirical sociology, Social Forces for wider substantive range, Demography for population mechanisms; if a sibling owns the contribution, recommend re-routing before polishing format.
- **Stop condition:** do not give submission-ready advice until the pack's `resources/official-source-map.md` has been checked for volatile rules and the manuscript has one concrete fix for the largest venue-specific risk.

## Output format

```
【Conversation】the live sociological debate the paper joins
【Key prior work】the strongest views being engaged (fairly stated)
【Tension/gap】the unresolved problem (not just an empty cell)
【Our move】how the contribution resolves/reframes it → theory-building
【If Comment】the target AJS paper + the general lesson the critique teaches
【Next】ajs-theory-building
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers and literature tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — AJS "in dialogue with current sociology" and reviewer-assignment policy
