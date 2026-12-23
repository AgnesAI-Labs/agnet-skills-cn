---
name: risk-metrics-calculation
name_ar: "حساب مقاييس المخاطر"
description: >-
  Calculate portfolio risk metrics including VaR, CVaR, Sharpe, Sortino, and
  drawdown analysis. Use when measuring portfolio risk, implementing risk
  limits, or building risk monitoring systems.
author: wshobson
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - risk
  - metrics
  - calculation
examples:
  - Use risk metrics calculation for this task
  - Help me apply risk metrics calculation to my current project
name_zh: "投资组合风险指标"
description_ar: "احسب مقاييس مخاطر المحافظ بما في ذلك VaR وCVaR ونسبة Sharpe ونسبة Sortino وتحليل التراجع. استخدمه عند قياس مخاطر المحفظة، أو تنفيذ حدود المخاطر، أو بناء أنظمة مراقبة المخاطر."
description_zh: >-
  计算投资组合的风险指标，包括 VaR、CVaR、Sharpe、Sortino 和回撤分析，适用于风险限额设置、风险监控仪表盘和风险调整收益评估。
examples_zh:
  - "帮我计算这个投资组合的 VaR、CVaR 和最大回撤"
  - "根据这份持仓数据算一下 Sharpe 和 Sortino 比率"
examples_ar:
  - "استخدم حساب مقاييس المخاطر لهذه المهمة"
  - "ساعدني في تطبيق حساب مقاييس المخاطر على مشروعي الحالي"
---

# Risk Metrics Calculation

Comprehensive risk measurement toolkit for portfolio management, including Value at Risk, Expected Shortfall, and drawdown analysis.

## When to Use This Skill

- Measuring portfolio risk
- Implementing risk limits
- Building risk dashboards
- Calculating risk-adjusted returns
- Setting position sizes
- Regulatory reporting

## Core Concepts

### 1. Risk Metric Categories

| Category          | Metrics         | Use Case             |
| ----------------- | --------------- | -------------------- |
| **Volatility**    | Std Dev, Beta   | General risk         |
| **Tail Risk**     | VaR, CVaR       | Extreme losses       |
| **Drawdown**      | Max DD, Calmar  | Capital preservation |
| **Risk-Adjusted** | Sharpe, Sortino | Performance          |

### 2. Time Horizons

```
Intraday:   Minute/hourly VaR for day traders
Daily:      Standard risk reporting
Weekly:     Rebalancing decisions
Monthly:    Performance attribution
Annual:     Strategic allocation
```

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

### Do's

- **Use multiple metrics** - No single metric captures all risk
- **Consider tail risk** - VaR isn't enough, use CVaR
- **Rolling analysis** - Risk changes over time
- **Stress test** - Historical and hypothetical
- **Document assumptions** - Distribution, lookback, etc.

### Don'ts

- **Don't rely on VaR alone** - Underestimates tail risk
- **Don't assume normality** - Returns are fat-tailed
- **Don't ignore correlation** - Increases in stress
- **Don't use short lookbacks** - Miss regime changes
- **Don't forget transaction costs** - Affects realized risk
