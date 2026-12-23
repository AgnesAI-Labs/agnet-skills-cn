---
name: "conext-author-response"
name_ar: "رد مؤلفي CoNEXT"
description: >-
  Use when drafting ACM CoNEXT author responses, covering the initial-review rebuttal and — distinctively — the one-shot "major" revision response letter that must stay double-anonymous, map every "minimum necessary change" to a concrete tracked edit, and survive a single re-review by the original reviewers and a shepherd under PACMNET.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - conext
  - author
  - response
examples:
  - Use conext author response for this task
  - Help me apply conext author response to my current project
name_zh: "ACM CoNEXT 审稿回复"
description_ar: "استخدمه عند صياغة ردود مؤلفي ACM CoNEXT، ويغطي رد المراجعة الأولية — والمميز — خطاب رد المراجعة «الكبرى» لمرة واحدة الذي يجب أن يبقى مزدوج التعمية، ويربط كل «تغيير أدنى ضروري» بتعديل ملموس متتبع، ويصمد أمام مراجعة إعادة واحدة من المراجعين الأصليين وراعٍ تحت PACMNET."
description_zh: "起草 ACM CoNEXT 的两类作者答复：初审审稿回复与一次性的 major revision 回复信，后者须保持双盲、把每条最小必要修改对应到具体修订位置，以通过原审稿人和 shepherd 的唯一一次复审。"
examples_zh:
  - "CoNEXT 初审意见出来了，帮我写 rebuttal"
  - "CoNEXT 给了 one-shot major revision，帮我逐条对应修改并写回复信"
examples_ar:
  - "استخدم رد مؤلفي CoNEXT لهذه المهمة"
  - "ساعدني في تطبيق رد مؤلفي CoNEXT على مشروعي الحالي"
---

# CoNEXT Author Response

Use this after CoNEXT reviews are released. CoNEXT has **two distinct speaking turns**, and
conflating them is a common mistake: a short initial rebuttal, and — if you receive a **one-shot
major revision** — a full, journal-style **response letter** accompanying a revised paper that the
original reviewers re-read exactly once. Both must respect double-anonymity: the letter itself must
not reveal authors, institutions, testbeds, or repository ownership.

## Triage (both turns)

- Answer what affects the decision: significance, soundness, measurement quality, baseline fairness,
  clarity, and reproducibility.
- Use evidence that already exists or that the revision will concretely add — never a vague promise.
- Correct factual misreadings first; a reviewer who misread a figure or a testbed setup is often
  persuadable.
- Keep every word anonymous. Do not name your system's real name, your institution, your operator
  partner, a grant, or a private repository, even to strengthen a point.

## Turn 1 — the initial rebuttal

Short and decision-focused. One decision-critical point per reviewer beats an exhaustive reply.
Concede what is true, correct what is misread, and point to exactly where the answer lives in the
submitted paper or artifact. Do not paste large new results the reviewers cannot verify in the time
they have.

## Turn 2 — the one-shot major-revision response letter (the distinctive CoNEXT move)

A major revision is a genuine, **one-shot** revise-and-resubmit against a list of **minimum
necessary changes**. The letter is a **change ledger**: for every item on that list (and every
substantive reviewer request), either make the change and show it, or decline it with a reason.

```text
[MNC-1] Minimum-necessary change (quoted briefly)
        -> Action: DONE  | added the real-buffer testbed run, §5.2, Table 3; effect sizes reported
        -> Where: §5.2, Table 3; artifact/testbed/rq2/
[MNC-2] Minimum-necessary change
        -> Action: DECLINED (with reason) | the requested baseline needs operator telemetry we
           cannot release without breaking anonymity/agreement; added a limitation note instead (§6.1)
[R2.1]  Reviewer request (not on the MNC list)
        -> Action: PARTIAL | added the ablation; the larger multi-site deployment is out of scope
           for the revision window and is noted as future work
```

The rule that turns a one-shot revision into an acceptance: **no silent omissions.** A
minimum-necessary change that is neither done nor explicitly declined is exactly what the single
second read punishes. Assume a **shepherd** will check each item against the revised PDF.

## Reviewer pushback patterns

| Pushback | What it signals | CoNEXT-ready response |
|---|---|---|
| "Evaluated in simulation, not on real hardware" | Platform-realism doubt | Add a testbed/deployment run on the real target, or scope the claim and name the gap as a limitation |
| "The baseline is not tuned/fair" | Soundness doubt about the comparison | Re-run with an equal, documented configuration; report the new numbers, or justify the choice |
| "Does this generalize beyond one path/network?" | External-validity limit | Add vantage points or subjects, or scope the claim and name the limit |
| "The measurement is a proxy for the real outcome" | Construct-validity objection | Add the ground-truth subset or bound the proxy; state the residual threat plainly |
| "The artifact does not run / is missing" | Reproducibility gap | Fix and re-anonymize the artifact; describe the run path in the letter |
| "Contribution overlaps prior work X" | Novelty/delta doubt | Sharpen the delta sentence; add the missing comparison |

## Anonymity in the letter (easy to slip)

- Refer to your own prior work in the third person, as in the paper.
- Describe artifact and testbed changes without linking to an identity-revealing repository or an
  internal hostname; use the anonymized location.
- Do not thank a named collaborator, operator partner, or funder inside the response.

## Calibration

- Respond to the criterion the reviewer actually raised, not the one you would rather defend.
- Length and format norms for both turns, and the exact revision window, vary by cycle; confirm the
  current instructions before sending.
- The TPC discussion and the shepherd decide; write the letter as evidence for an advocate, and make
  the revised paper — not the letter — carry the argument.
- Remember it is **one shot**: there is no second revision round, so leave nothing on the change list
  unaddressed.

## Output format

```text
[Turn] initial rebuttal / one-shot major-revision response letter
[Priority issue] <reviewer concern>
[Decision dimension] significance / soundness / measurement quality / baselines / clarity / reproducibility
[Change ledger] <minimum-necessary change -> DONE/PARTIAL/DECLINED + where in paper/artifact>
[Anonymity check] <no identity leak in the letter: passed/issues>
```
