---
name: "tar-contribution-framing"
name_ar: "تأطير المساهمة في TAR"
description: >-
  Use when results exist but the accounting contribution is thin or implicit for a The Accounting Review (TAR) manuscript — turning findings into an explicit statement of what the field now knows, with credible bounds and implications. Frames the contribution; it does not build the mechanism (tar-theory-development) or position against the literature (tar-literature-positioning).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - tar
  - contribution
  - framing
examples:
  - Use tar contribution framing for this task
  - Help me apply tar contribution framing to my current project
name_zh: "《The Accounting Review》贡献凝练"
description_ar: "استخدمه عندما توجد النتائج لكن المساهمة المحاسبية رقيقة أو ضمنية لمخطوطة في The Accounting Review (TAR) — تحويل النتائج إلى بيان صريح لما يعرفه المجال الآن، بحدود وتداعيات موثوقة. يؤطّر المساهمة؛ ولا يبني الآلية (tar-theory-development) أو يحدّد الموقع مقابل الأدبيات (tar-literature-positioning)."
description_zh: "针对《The Accounting Review》（TAR）稿件结果已有但会计学贡献偏薄或没讲明的情况，把发现提炼成“本领域由此知道了什么”的明确陈述，配可信的边界与外推含义，并避免设计撑不起的因果或外部效度过度宣称。"
examples_zh:
  - "审稿人说我的 TAR 稿件贡献增量太小，帮我把贡献段落改得更有会计学分量"
  - "我有一堆结果，不知道哪个才是会计学贡献，帮我按 TAR 的标准凝练出来"
examples_ar:
  - "استخدم تأطير المساهمة في TAR لهذه المهمة"
  - "ساعدني في تطبيق تأطير المساهمة في TAR على مشروعي الحالي"
---

# Contribution Framing (tar-contribution-framing)

## When to trigger

- Results are in but the intro/discussion does not say what the field *learns*
- A reviewer writes "contribution is incremental" or "so what for accounting?"
- You have several findings and are unsure which one is the contribution
- You are tempted to overclaim causality or external validity the design cannot support

## TAR's single bar: significance of the contribution

TAR's overriding publication criterion is the **significance of the contribution to the accounting
literature**. Method openness means a clean identification or an elegant model is necessary but not
sufficient — the paper must change how accounting researchers (and, where relevant, standard-setters,
auditors, regulators, or managers) think. Frame the contribution as a *new answer to a disputed
question*, not a new dataset or a confirmed prior.

## Write the contribution explicitly, in three registers

1. **To the literature.** Name the conversation (from `tar-literature-positioning`) and state the
   marginal insight: "We show that [accounting construct] affects [outcome] through [channel],
   which prior work could not separate from [rival]." Tie it to the friction in
   `tar-theory-development`.
2. **To measurement / method (if applicable).** A new accounting measure, a cleaner identification of
   a long-debated effect, or an analytical result that reconciles conflicting empirics can itself be
   the contribution — state it as such.
3. **To practice / policy (where warranted).** Implications for disclosure regulation, auditing
   standards, tax policy, or internal control — but only as far as the design supports; do not turn a
   single-setting estimate into a policy mandate.

## Calibrate the claim to the evidence

- Match the **causal language** to the identification: "causes" only with credible identification;
  otherwise "is associated with," and say why association is still informative.
- State the **boundary conditions**: the setting, period, and population the estimate speaks to.
- Acknowledge what the design **cannot** rule out, and frame it as a scoped limitation, not a fatal one.
- Avoid the inflation move of restating significance as importance — significance is not magnitude.

## Discussion-section structure

- Lead with the contribution sentence, not a summary of results.
- Reconcile your finding with the conflicting prior results you flagged in positioning.
- Give concrete implications for the next accounting study and, where earned, for practice/policy.
- Close with honest limitations that a reviewer would otherwise raise.

## Checklist

- [ ] One sentence states what the accounting field now knows that it did not
- [ ] The contribution is a new answer, not a new sample or a confirmed prior
- [ ] Causal/associational language matches the identification strength
- [ ] Boundary conditions (setting/period/population) are stated
- [ ] Practice/policy claims stay within what the design supports
- [ ] The discussion reconciles the finding with conflicting prior work

## Anti-patterns

- **Significance-as-importance**: "p < 0.01, therefore important."
- **Data-as-contribution**: "we use a novel/larger dataset" with no new insight.
- **Overclaiming causality** from an associational design.
- **Policy overreach**: a single-setting estimate framed as a regulatory prescription.
- **Buried contribution**: the "so what" appears only in the last paragraph, if at all.

## Output format

```
【Contribution (1 sentence)】the field now knows ...
【To literature】resolves the dispute between ... and ...
【To method/measure】(if any) ...
【To practice/policy】(only if earned) ...
【Causal calibration】causes / associated-with — matches identification? yes/no
【Boundary conditions】setting / period / population ...
【Next step】tar-tables-figures, then tar-writing-style
```
