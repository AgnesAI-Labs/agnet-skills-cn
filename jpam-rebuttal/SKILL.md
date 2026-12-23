---
name: "jpam-rebuttal"
name_ar: "الرد على المحكّمين في JPAM"
description: >-
  Use when writing the response to a Journal of Policy Analysis and Management (JPAM) revise-and-resubmit — converting cross-disciplinary referees (an identification reviewer and a policy reviewer) without diluting the credible core, and keeping the editor confident the revision is convergent. Structures the response letter; it does not fabricate new results.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jpam
  - rebuttal
examples:
  - Use jpam rebuttal for this task
  - Help me apply jpam rebuttal to my current project
name_zh: "《Journal of Policy Analysis and Management》审稿回复"
description_ar: "استخدم هذه المهارة عند كتابة الرد على قرار المراجعة وإعادة التقديم في Journal of Policy Analysis and Management (JPAM) — إقناع المحكّمين من تخصصات متقاطعة (محكّم للتحديد السببي وآخر للسياسات) دون إضعاف الجوهر الموثوق، وإبقاء المحرر واثقاً من أن المراجعة متقاربة. تهيكل خطاب الرد؛ ولا تختلق نتائج جديدة."
description_zh: "收到 JPAM 的修改再投决定后，起草回应跨学科审稿人的回复信与修改计划，既要满足识别审稿人与政策审稿人的不同要求，又要守住可信核心并让编辑相信修改方向一致。"
examples_zh:
  - "收到 JPAM 的大修决定，帮我起草给识别审稿人和政策审稿人的回复信"
  - "两个 JPAM 审稿人意见相反，帮我协调并规划修改"
examples_ar:
  - "استخدم الرد على المحكّمين في JPAM لهذه المهمة"
  - "ساعدني في تطبيق الرد على المحكّمين في JPAM على مشروعي الحالي"
---

# R&R Rebuttal (jpam-rebuttal)

A JPAM **R&R is a strong signal**, but at a cross-disciplinary venue the response letter must satisfy
**two kinds of reviewer at once** — one focused on identification and one on policy relevance — while the
editor adjudicates. Move *every* reviewer toward yes, protect the credibly identified result from
dilution, and keep the deposited replication materials in sync with the revised exhibits.

## When to trigger

- An R&R decision arrived and you are planning the revision + response letter
- An identification reviewer and a policy reviewer want different (sometimes opposite) things
- A reviewer requests analyses that would change the paper's claims or its cost-benefit conclusion
- Writing the cover note to the editor summarizing the revision

## Strategy

1. **Read the editor's letter as the rubric.** The editor signals which points are decisive; solve those
   first. The editor adjudicates disagreements between the identification and policy reviewers.
2. **One point-by-point response, every comment addressed.** Quote each comment, then respond. Silence
   reads as non-compliance.
3. **Concede or rebut explicitly, with evidence.** For each: say what you did (with the new text/table
   number) or push back **respectfully with a reason** (design, data, or theory). A well-argued
   disagreement is respected more than a hollow capitulation that weakens the paper.
4. **Reconcile the two reviewer types openly.** When the identification reviewer wants more robustness and
   the policy reviewer wants a bolder takeaway, do not satisfy one by overclaiming to the other — add the
   robustness *and* keep the implication calibrated, and explain the tradeoff to the editor.
5. **Protect the credible core.** Add robustness, cost-benefit sensitivity, and scope conditions; resist
   changes that push the policy claim beyond what the design identifies.
6. **Keep anonymity intact** in the revised manuscript (still double-blind) and **update the replication
   package** so every new table/figure remains reproducible (see `jpam-transparency-and-data`).

## Response-letter format

For each reviewer comment:

```
> [Quoted reviewer comment]

Response: [What we did / why we respectfully disagree].
Change: [Section/page/table-figure number where the revision appears].
```

Open with a short **summary of the main changes** to the editor; group by reviewer; end each entry with
the location of the change so the editor can verify quickly.

## Triage table for a JPAM R&R

| Comment signal | Who owns the call | Default move in the response |
|----------------|-------------------|------------------------------|
| Editor flags it as decisive | editor | solve first, headline it in the cover note |
| Identification reviewer wants more robustness | author | run it; show the result is not knife-edge |
| Policy reviewer wants a bolder/broader claim | author | extend the implication only as far as the design + scope conditions allow |
| Two reviewers want opposite things | editor | pick a principled path, explain the tradeoff openly |
| Reviewer questions the cost-benefit assumptions | author | add sensitivity analysis; do not present a point ratio as certain |

## Anti-patterns

- Ignoring or merging away a comment without a visible response
- Overclaiming to satisfy the policy reviewer, breaking the identification reviewer's trust
- Capitulating to a request that weakens the design just to please a reviewer
- Defensive or dismissive tone toward referees
- Letting revised exhibits drift out of sync with the deposited replication package

## Output format

```
【Editor's decisive points】addressed first? [list]
【Coverage】every reviewer comment answered? [Y/N]
【Concede vs rebut】each tagged with evidence + change location
【Two-reviewer reconciliation】identification vs policy resolved + explained? [Y/N]
【Core protected】implication still calibrated to the design? [Y/N]
【Anonymity + package updated】[Y/N]
【Next】resubmit via Wiley Research Exchange
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — decision categories and review-model guardrails
- [`../../../shared-resources/empirical-methods/reviewer-objection-checklist.md`](../../resources/shared/empirical-methods/reviewer-objection-checklist.md) — pre-empt the identification objections before they recur
