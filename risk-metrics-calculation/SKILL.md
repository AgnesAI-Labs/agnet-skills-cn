---
name: risk-metrics-calculation
description: >-
  Calculate portfolio risk metrics including VaR, CVaR, Sharpe, Sortino, and
  drawdown analysis. Use when measuring portfolio risk, implementing risk
  limits, or building risk monitoring systems.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/quantitative-trading/skills/risk-metrics-calculation
category: data
category_name: Data Analysis
category_name_zh: 数据分析
tags:
  - risk
  - metrics
  - calculation
examples:
  - Use risk metrics calculation for this task
  - Help me apply risk metrics calculation to my current project
name_zh: 投资组合风险指标
description_zh: 计算 VaR、CVaR、Sharpe、Sortino 与最大回撤等组合风险指标，支撑风控限额与监控。
examples_zh:
  - 在当前任务中使用投资组合风险指标计算
  - 帮我将投资组合风险指标计算应用到当前项目中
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
