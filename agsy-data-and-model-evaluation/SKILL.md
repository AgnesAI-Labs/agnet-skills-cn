---
name: "agsy-data-and-model-evaluation"
name_ar: "تقييم البيانات والنموذج AgSy"
description: >-
  Use when evaluating the model and analyzing results for an Agricultural Systems (AgSy) manuscript so it survives expert systems review — independent model evaluation (observed vs. simulated, fit statistics), sensitivity and uncertainty analysis, and trade-off / scenario analysis across the system. Guides evaluation norms; it does not fabricate results or run the model.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - agsy
  - data
  - model
  - evaluation
examples:
  - Use agsy data and model evaluation for this task
  - Help me apply agsy data and model evaluation to my current project
name_zh: "《Agricultural Systems》数据与模型评估"
description_ar: "يُستخدم عند تقييم النموذج وتحليل النتائج لمخطوطة Agricultural Systems (AgSy) بحيث تصمد أمام مراجعة أنظمة الخبراء — التقييم المستقل للنموذج (المرصود مقابل المحاكى، إحصاءات الملاءمة)، وتحليل الحساسية وعدم اليقين، وتحليل المقايضات/السيناريوهات عبر النظام. يوجّه أعراف التقييم؛ ولا يختلق النتائج أو يشغّل النموذج."
description_zh: "评估《Agricultural Systems》论文的模型并分析结果：用独立观测数据检验模型、报告拟合统计量、开展敏感性与不确定性分析以及系统层面的权衡和情景比较，经得起系统建模专家审稿。"
examples_zh:
  - "帮我把农业系统模型的模拟值和观测值对比做成符合 AgSy 的评估分析"
  - "审稿人要敏感性和不确定性分析，我该报告哪些指标和情景？"
examples_ar:
  - "استخدم تقييم البيانات والنموذج AgSy لهذه المهمة"
  - "ساعدني في تطبيق تقييم البيانات والنموذج AgSy على مشروعي الحالي"
---

# Data & Model Evaluation (agsy-data-and-model-evaluation)

A model is only as credible as its **evaluation**. AgSy reviewers are systems-modelling experts: they
want to see the model tested against **independent** data, its **sensitivity and uncertainty**
characterized, and the **trade-offs** the system exhibits — not a single tuned run presented as truth.
Model description and choice live in `agsy-systems-framing-and-modeling`; this skill covers testing and
reporting.

## When to trigger

- Reporting how well the model reproduces observations
- Running sensitivity / uncertainty analysis
- Building scenario comparisons and trade-off analyses
- A reviewer asked for validation, sensitivity, uncertainty, or alternative scenarios

## Evaluation norms AgSy expects

1. **Independent evaluation.** Compare **observed vs. simulated** on data **not used for calibration**.
   Report standard fit statistics — **RMSE, RRMSE, bias/ME, modelling efficiency (NSE), index of
   agreement (d), R²** — and show the 1:1 plot. State what "good enough" means for the decision.
2. **Sensitivity analysis.** Identify the parameters/inputs that drive outputs (local one-at-a-time
   and, where feasible, global methods — **Morris, Sobol**). Report which assumptions matter most.
3. **Uncertainty.** Propagate uncertainty from inputs, parameters, and structure to the outputs that
   carry the conclusions. Present ranges/intervals, not point estimates dressed as certainty.
4. **Trade-off & scenario analysis.** This is where AgSy papers earn their place: compare scenarios or
   management/design options on **multiple objectives** (yield, profit, environment, risk) and show the
   **trade-offs and synergies** — Pareto fronts, trade-off curves, multi-indicator profiles.
5. **Scaling.** When you aggregate from field to farm to region, state how, and check that aggregation
   does not hide compensating errors.

## Stochastic & data-driven components
- For Monte Carlo, ABM, or stochastic weather/price generators: **set and report seeds**, run enough
  replicates, and report the distribution, not one realization.
- For surrogate/emulator or ML components: validate against the full model and report where they fail.

## Reproducibility while you work (not at the end)
- One **master workflow** regenerates every figure/table from inputs + model runs.
- Pin model version, parameter sets, and software versions; record calibration vs. evaluation splits.
- Keep table/figure numbers matched to script/model outputs — the data/code/model are deposited (see
  `agsy-reproducibility-and-data-policy`).

## Anti-patterns

- Calibrating and "validating" on the **same** data; reporting fit only on the training period
- A single tuned run with no sensitivity or uncertainty analysis
- Reporting R² alone (insensitive to bias) — pair it with RMSE/NSE/bias
- Scenario tables with no trade-offs surfaced (just "scenario B is best")
- Aggregating across scales without checking for compensating errors

## Evaluation completeness rubric (what an AgSy referee checks)

A systems referee scores the model section on five axes (**strong → weak**, a weak answer often draws a
major revision): independence (held-out sites/years → "validated" on calibration data); fit (RMSE+NSE+
bias+1:1 plot → R² only); sensitivity (global Morris/Sobol → one-at-a-time); uncertainty (propagated
intervals → a discussion mention); trade-offs (Pareto front → a "best scenario" sentence).

## Worked micro-example (illustrative numbers)

A bioeconomic whole-farm model evaluates climate-adaptation options for a mixed crop–livestock farm.
Numbers are **illustrative** — not real results.

- **Evaluation.** Calibrated on 2008–2015; held-out 2016–2020 gives margin RMSE = €185/ha, NSE = 0.74,
  bias = −€20/ha with the 1:1 plot; "good enough" is RRMSE < 15%, and the negative bias is flagged.
- **Sensitivity.** Sobol indices: rainfall (0.41) and price (0.27) dominate, so results are reported on
  a rainfall/price grid, not a single forecast.
- **Trade-off.** Option B raises margin +8% but N surplus +14%; D loses 3% margin but cuts N surplus
  22%. The Pareto front is plotted; the recommendation names the trade-off, not a single winner.

## Referee pushback → the AgSy-specific fix

- *"Not validated against independent data."* → Hold out sites/years, report the full fit panel on the
  held-out set, and state the decision-relevant tolerance.
- *"Trade-offs across objectives not quantified."* → Replace "best scenario" with a multi-objective
  table or Pareto front showing what each option gains and gives up.

## Calibration anchors (hedged where policy is volatile)

- Fit-statistic conventions (RMSE, RRMSE, NSE, bias, d) are community norms, not a fixed journal rule.
- "Independent evaluation" means data withheld from calibration; the exact bar is judged by referees.
- Whether a data/code/model deposit is required versus encouraged is an Elsevier research-data question
  — confirm against the journal's current author guidelines.

## Output format

```
【Evaluation data】independent of calibration? [Y/N]
【Fit statistics】RMSE / NSE / bias / d / R² + 1:1 plot
【Sensitivity】which inputs/parameters dominate
【Uncertainty】propagated to the conclusion-bearing outputs? [Y/N]
【Trade-offs】scenarios compared on multiple objectives (Pareto/curve)
【Reproducible】master workflow + pinned model/version + seeds? [Y/N]
【Next】agsy-figures-and-tables
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — calibration, sensitivity, uncertainty, and multi-objective packages
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — research-data/model reproducibility policy
