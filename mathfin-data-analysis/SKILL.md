---
name: "mathfin-data-analysis"
name_ar: "التحليل العددي للتمويل الرياضي"
description: >-
  Use when designing or auditing the numerical-experiments part of a Mathematical Finance (Wiley) manuscript — at this theory-first venue that means illustrative computation that SUPPORTS a proof (convergence, error bounds, qualitative behavior), never empirical data analysis. Keeps numerics rigorous, reproducible, and subordinate to the theorems.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - mathfin
  - data
  - analysis
examples:
  - Use mathfin data analysis for this task
  - Help me apply mathfin data analysis to my current project
name_zh: "《Mathematical Finance》数值实验"
description_ar: "استخدمه عند تصميم أو تدقيق جزء التجارب العددية في مخطوطة Mathematical Finance (Wiley) — في هذه المنصة النظرية أولاً يعني ذلك حسابًا توضيحيًا يدعم برهانًا (التقارب، حدود الخطأ، السلوك النوعي)، وليس تحليل بيانات تجريبيًا أبدًا. يحافظ على صرامة الحسابات العددية وقابليتها للتكرار وخضوعها للنظريات."
description_zh: "设计或审计数理金融稿件的数值实验部分：该刊以理论为先，数值计算只能用于支撑证明，如收敛性、误差界和定性行为，而非实证数据分析；帮助保持数值严谨、可复现并从属于定理。"
examples_zh:
  - "帮我给这篇数理金融论文的收敛性数值实验设计设置和误差指标"
  - "审稿人说我的数值部分像实证金融，帮我改成支撑定理的展示"
examples_ar:
  - "استخدم التحليل العددي للتمويل الرياضي لهذه المهمة"
  - "ساعدني في تطبيق التحليل العددي للتمويل الرياضي على مشروعي الحالي"
---

# Numerical Experiments (mathfin-data-analysis)

## Note on framing

This is a **theory-first** journal. *Mathematical Finance* explicitly states that **numerical
experiments are welcome only when accompanied by a rigorous analysis** supporting the
theoretical developments, and that **routine application of computational methods to financial
data will not be considered**. So "data analysis" here is *not* empirical estimation — it is
numerical work that illustrates or stress-tests a theorem. This skill is deliberately lighter
than its empirical-journal counterpart.

## When to trigger

- You want to add simulations or a numerical scheme to a proof-based paper
- A referee may ask whether your theorem "does anything" beyond existence
- You need to show convergence, accuracy, or qualitative behavior predicted by the theory

## How to keep numerics journal-appropriate

1. **Tie every experiment to a result.** Each figure/table should illustrate a specific
   theorem, proposition, or rate (e.g., "Monte Carlo error decays at the proven $O(n^{-1/2})$
   rate", "the free boundary matches the smooth-fit characterization").
2. **State the method precisely.** Discretization scheme (Euler–Maruyama, Milstein, PDE
   finite-difference/finite-element), step sizes, number of paths, variance reduction,
   truncation of the domain — enough that the experiment is reproducible.
3. **Report error, not just output.** Where the theory gives a rate or bound, show the
   empirical rate against it; show convergence as the grid refines.
4. **Choose parameters with financial meaning** (volatilities, maturities, strikes) so the
   illustration speaks to the modelling problem.
5. **Keep numerics subordinate.** They support the theory; they are never the contribution.
   Do not let a numerical section grow into a stand-alone empirical study.

## Reproducibility (light but real)

- Pin software/library versions; set and **report random seeds** for any Monte Carlo.
- Make illustrative code reproducible; consider archiving it (Zenodo/GitHub) and citing it.
- Include a **Data Availability Statement** even if no external data are used (see
  mathfin-replication-and-data-policy).

## Matching scheme to result type

| Result being illustrated | Natural scheme | What the exhibit must report |
| --- | --- | --- |
| Strong/weak SDE convergence rate | Euler–Maruyama or Milstein with halving steps | log–log error slope against the proven order |
| BSDE well-posedness or rate | Backward Euler / least-squares Monte Carlo / deep BSDE solver | terminal error and driver residual across grids |
| Optimal stopping / free boundary | Binomial tree or PDE variational-inequality solver | boundary location against the smooth-fit characterization |
| Rough-volatility approximation | Hybrid scheme for fractional kernels; Markovian lift | implied-vol skew slope against the proven power law |
| Duality gap = 0 | Primal candidate and dual bound computed independently | gap shrinking as the discretization refines |
| Mean-field limit | N-player simulation vs. McKean–Vlasov solver | distance to the limit decaying in N at the stated rate |

## Worked micro-example: convergence exhibit for a rough-volatility paper

Suppose Theorem 3.2 proves that a Markovian multi-factor approximation of a rough volatility
model converges at a rate governed by the Hurst parameter H. The journal-appropriate exhibit:
simulate both models with the same Brownian increments, plot the implied-volatility error
against the number of factors on log axes, draw the theoretical slope as a reference line, and
caption with the scheme, step size, path count, seed, and the theorem number. What would NOT
fit: calibrating the approximation to index-option data and reporting fit quality — that turns
an illustration into the empirical study the journal screens out.

## Pre-submission numerics audit

- Every exhibit names the theorem, proposition, or rate it illustrates — no orphan plots.
- The observed rate is computed (regression slope), not eyeballed, and stated next to the
  proven one.
- Degenerate sanity cases (zero volatility, Black–Scholes limit, H → 1/2) reproduce known
  closed forms before the general runs are trusted.
- The numerical section would survive deletion: the theorems stand alone without it.

## Anti-patterns

- A numerical study with no theorem behind it (out of scope for this journal).
- Plots with no error/convergence analysis where the theory promises a rate.
- Unstated scheme, step size, or path count — irreproducible.
- Calibrating to real market data and presenting it as the paper's result.

## Output format

```
【Experiment】what it illustrates (which theorem/rate)
【Method】scheme + step/paths + variance reduction
【Error reported】empirical vs. theoretical rate/bound
【Parameters】financial values used
【Reproducibility】seeds + versions + code location
【Next step】mathfin-tables-figures
```
