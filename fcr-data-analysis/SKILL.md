---
name: "fcr-data-analysis"
name_ar: "تحليل بيانات FCR"
description: >-
  Use when executing and reporting the statistical analysis for a Field Crops Research (FCR) manuscript — mixed models for multi-environment, block-design, and split-plot designs, genotype-by-environment (G×E) and stability analysis, estimated marginal means with SED/LSD, and crop-model evaluation. FCR requires data analysed with appropriate statistics that match the design and address the objectives. Guides analysis norms; it does not fabricate results.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - fcr
  - data
  - analysis
examples:
  - Use fcr data analysis for this task
  - Help me apply fcr data analysis to my current project
name_zh: "《Field Crops Research》数据分析"
description_ar: "استخدم عند تنفيذ وإبلاغ التحليل الإحصائي لمخطوطة Field Crops Research (FCR) — النماذج المختلطة للتصاميم متعددة البيئات والقطاعات وتصاميم القطع المنقسمة، وتحليل التفاعل الوراثي-البيئي (G×E) والاستقرار، والمتوسطات الهامشية المقدّرة مع SED/LSD، وتقييم نماذج المحاصيل. تشترط FCR تحليل البيانات بإحصاءات مناسبة تطابق التصميم وتلبي الأهداف. يرشد معايير التحليل؛ ولا يلفّق نتائج."
description_zh: "规范 FCR 稿件的统计分析：适配多环境、区组和裂区设计的混合模型，G×E 交互与稳定性分析，估计边际均值与 SED/LSD，以及作物模型评估，让统计方法与试验设计相匹配。"
examples_zh:
  - "多环境田间试验的数据该用什么混合模型来分析？"
  - "帮我算各品种的 G×E 稳定性和估计边际均值"
examples_ar:
  - "استخدم تحليل بيانات FCR لهذه المهمة"
  - "ساعدني في تطبيق تحليل بيانات FCR على مشروعي الحالي"
---

# Data Analysis (fcr-data-analysis)

FCR requires that **data be analysed with appropriate statistics** and that results be **concise and
address the objectives**. For field-crop work that almost always means **mixed models** that respect
the design (blocks, split-plots, environments) — not a one-way ANOVA on pooled plots. Analysis
execution lives here; design decisions live in `fcr-experimental-design`.

## When to trigger

- Building the analysis and results section from trial or modelling data
- A reviewer asked for the correct error structure, G×E modelling, or proper means separation
- Reconciling main effects with interactions across environments
- Evaluating a crop model against observations

## Analysis norms FCR expects

1. **Match the model to the design.** Use a **linear mixed model** with the error structure implied by
   the layout: blocks, whole-plot vs. sub-plot errors (split-plot), environment as a factor, and
   correct **random effects** (e.g., environment, block, genotype-within-environment). A wrong error
   term inflates significance.
2. **G×E done properly.** Test and interpret genotype/treatment × environment; where ranking matters,
   use **Finlay–Wilkinson**, **AMMI**, or **GGE biplot** stability analysis. Report whether the
   treatment effect is consistent or environment-dependent.
3. **Means separation the right way.** Report **estimated marginal (adjusted) means** with **SE / SED
   or LSD** at a stated α; avoid bare means with significance stars and avoid over-using multiple-range
   tests on quantitative factors — fit a **response curve** instead (N, water, density).
4. **Report uncertainty and effect size.** Give the magnitude of the agronomic effect (e.g., kg ha⁻¹,
   % yield change) with intervals, and its **agronomic** meaning — not just p-values.
5. **Check assumptions.** Residual diagnostics, variance homogeneity across environments, and
   transformation/weighting where needed; consider **spatial models** for heterogeneous fields.
6. **Meta-analysis.** If synthesising published trials, use proper meta-analytic models (effect sizes,
   heterogeneity, weighting) — not vote-counting.

## Crop-model evaluation

- Report fit statistics on **independent validation** data: RMSE, **nRMSE**, mean bias, modelling
  efficiency (EF), and (with care) R²; show observed-vs-simulated with the 1:1 line.
- Separate calibration from validation; state cultivar coefficients and model version.

## Reproducibility while you work

- One analysis script regenerates every table and figure from the (raw or constructed) data.
- **Set and report seeds** for any stochastic/bootstrap/simulation step; pin software/package versions.
- Keep table/figure numbers matched to script outputs (supports the data-availability deposit — see
  `fcr-reporting-and-data-policy`).

## Error-structure decision table (match the model to the layout)

The fastest way a methods reviewer rejects an analysis is a mismatch between the test and the trial's
blocking structure. Read off the error terms the design implies.

| Design | Fixed effects | Random / error terms |
|--------|---------------|----------------------|
| RCBD, one environment | treatment | block |
| Split-plot | whole-plot factor, sub-plot factor, interaction | block; **whole-plot error**; sub-plot (residual) error |
| MET (RCBD per site) | treatment | environment, environment×treatment, block-in-environment |
| Alpha-lattice | treatment | replicate, incomplete-block-in-replicate |
| Repeated measures over time | treatment, time, interaction | plot (subject); within-plot correlation |

## Worked analysis vignette (illustrative)

*Illustrative; the inference logic matters, not the exact values.* Take the split-plot MET above — a new
wheat cultivar vs. a check, 5 N rates, **8 environments, 4 blocks each**. A naive one-way ANOVA on the
pooled plots tests cultivar against the residual and reports p < 0.001 for a **0.6 t ha⁻¹** advantage —
the classic inflated result: cultivar is a sub-plot factor, but the *environment×cultivar* interaction
is the right yardstick for a general claim. The mixed model (cultivar and N fixed; environment,
block-within-environment, and environment×cultivar random) shows the advantage is **~0.9 t ha⁻¹ at 3
high-N sites but ~0.1 t ha⁻¹ (n.s.) at the 2 low-rainfall sites** — a real G×E.
Report **adjusted means with SED** per environment, fit an **N response curve** rather than pasting
a/b/c letters on the 5 rates, and frame the conclusion conditionally. Same data, opposite paper: the
second survives review because error structure and G×E are honored.

## Anti-patterns

- One-way ANOVA on pooled plots, ignoring blocks/split-plot/environment structure
- Pseudoreplication: treating sub-samples within a plot as independent replicates
- Mean-separation letters (a/b/c) slapped on a quantitative dose — fit a curve
- Reporting significance without effect size, interval, or agronomic interpretation
- Pooling environments and hiding a strong G×E interaction

## Output format

```
【Model】mixed model: fixed = ___, random = ___, error structure = ___
【G×E】tested? consistent vs. environment-dependent? stability method
【Means】adjusted means + SED/LSD at α; response curve where quantitative
【Effect size】magnitude (units) + interval + agronomic meaning
【Diagnostics】assumptions checked? spatial model if needed? [Y/N]
【Model eval (if any)】RMSE/nRMSE/EF on independent data
【Next】fcr-figures-and-tables
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — mixed-model and G×E packages (lme4, asreml, metan, SpATS) and crop-model tools
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — appropriate-statistics and concise-results expectations
