---
name: technical-indicator-analysis
name_zh: 技术指标分析
description: >-
  Compute and interpret technical indicators from OHLCV data: trend (SMA/EMA), momentum
  (MACD, RSI), volatility (Bollinger Bands, ATR), volume ratios, support and resistance
  levels, and a summary table with explicit parameters and calculation windows. Includes a
  standard-library Python script and formula reference. Use for trend checks, entry or stop
  levels, signal conflicts and technical review of a stock or index.
description_zh: >-
  基于 OHLCV 行情计算并判读技术指标：趋势（SMA/EMA）、动量（MACD、RSI）、波动（布林带、ATR）、
  量比、支撑阻力位，并输出写明参数与计算区间的汇总表。附带零依赖 Python 计算脚本与公式参考。
  适用于趋势判断、入场或止损价位、信号冲突解读与个股技术面复核。
category: research
category_name: Investment Research
category_name_zh: 投资研究
examples:
  - Compute SMA, MACD, RSI and ATR for this CSV and summarize the trend.
  - Where are the support and resistance zones for this stock right now?
  - Price is above the 20-day MA but MACD shows a bearish divergence. How should I read it?
examples_zh:
  - 用这份 CSV 算出 SMA、MACD、RSI 和 ATR，并总结当前趋势。
  - 这只股票现在的支撑位和阻力位大概在哪里？
  - 价格站上 20 日均线但 MACD 顶背离，这个信号该怎么解读？
author: agnes
version: 1.0.0
tags:
  - technical-analysis
  - indicators
  - python
  - trend
license: MIT
---

# 技术指标分析（Technical Indicator Analysis）

目标：把价格与成交量转换成**可复算、可引用**的技术面证据。每个结论都要能追溯到指标参数、计算区间与原始数据。

## 一、何时启用

- 判断趋势方向与强弱，确认当前处于上升、下行还是震荡。
- 为交易提案确定入场价、目标价、止损价的位置依据。
- 解读信号冲突（如价格新高的同时动量走弱）。
- 复核一份技术分析中的指标数值是否算对、口径是否一致。

只想要实时价格或某一天的涨跌幅时，不需要本 Skill，直接查询即可。

## 二、输入要求

| 字段 | 说明 |
|---|---|
| date | 交易日，按升序排列 |
| open / high / low / close | 价格，注明币种与复权方式（前复权 / 后复权 / 不复权） |
| volume | 成交量，注明单位（股 / 手） |

- 团队中数据由主理人取得并写入任务简报；成员只使用简报中的数据，简报没有的标 `[MISSING]`。
- 需要自己取数时（主理人单独使用本技能）按 workflow.md 的优先级获取；拿不到时向用户索取或标注 `[MISSING]`。
- `scripts/indicators.py` 由主理人或能执行代码的一方运行；没有执行工具的成员直接判读简报中给出的指标数值，不虚构计算结果。
- 先说明数据区间与样本数。一般至少需要 60 个交易日才能计算 60 日均线；样本不足时不强行给出长周期结论。
- 不同市场的交易日历、涨跌停、停牌与 T+1 规则会影响信号解读，计算前先确认。
- **非个股标的适配（场外公募 / QDII 联接基金）**：仅有单日单位/累计净值、无日内 OHLCV 与场内成交量时，明确技术面锚定底层指数或目标 ETF（注明 Price / Gross TR / Net TR 口径），不把单日净值混作 K 线 OHLC 或虚构量比与 ATR。

## 三、指标清单与判读

| 指标 | 默认参数 | 主要用途 | 常见判读 |
|---|---|---|---|
| SMA | 20 / 60 | 趋势方向与动态支撑阻力 | 价格在 20 日线上方且 20 日线上穿 60 日线偏多；反之偏空 |
| EMA | 12 / 26 | 更敏感的趋势跟踪 | 与同周期 SMA 对比，EMA 更快反映近期变化 |
| MACD | 12, 26, 9 | 动量与背离 | 柱体由负转正、DIFF 上穿 DEA 为金叉；顶背离 / 底背离需配合价格新高或新低确认 |
| RSI | 14 | 超买超卖与动量 | 70 以上偏热、30 以下偏冷；单边行情中 RSI 可长期钝化，不当反转信号单独使用 |
| 布林带 | 20, 2 | 波动区间与位置 | 带宽收窄代表波动收敛，可能酝酿方向选择；触轨不等于必然反转 |
| ATR | 14 | 波动幅度、止损宽度 | 用作止损距离参考（常见 1.5–2 倍 ATR），ATR 占价格比例越高波动越大 |
| 量比 | 5 日均量 / 20 日均量 | 量能变化 | 放量突破更有说服力；缩量上涨或下跌要说明含义 |

完整公式与边界处理见 `references/indicator-formulas.md`。

## 四、用 Python 计算

随包提供零依赖脚本 `scripts/indicators.py`。若会话可执行 `shell` 且环境具备 `python3`，运行：

```bash
python3 scripts/indicators.py prices.csv            # 文本表 + 汇总
python3 scripts/indicators.py prices.csv --json     # JSON，便于二次处理
```

Windows 可尝试 `py -3 scripts/indicators.py prices.csv` 或 `python scripts/indicators.py prices.csv`。

CSV 表头需包含 `date,open,high,low,close,volume`。脚本输出每根 K 线的 SMA20/60、EMA12/26、MACD（DIFF / DEA / 柱）、RSI14、布林上中下轨、ATR14、5 日与 20 日均量，以及汇总指标（区间涨跌幅、最大回撤、区间高低点、ATR 占收盘价比例、量比）。

环境不允许运行脚本（无 `shell` 或没有可用 Python）时，用等价方法手工计算，并在报告中注明所用方法与参数；不得虚构计算结果。

## 五、支撑阻力与失效条件

支撑位、阻力位用以下四类依据交叉确定，给出**价格区间**而非单一数字：

1. 近期摆动高低点（写明回溯的交易日数量）。
2. 均线位置（20 日、60 日）。
3. 成交密集区（某价格带成交额或换手显著放大）。
4. 整数关口与前高的心理位。

每个阻力或支撑都要给出失效条件，例如“收盘跌破 58.20 元即视为短线支撑失效”。失效条件将直接被交易员用于推导止损价。

## 六、信号冲突的写法

同时出现多空信号时，按以下顺序处理并在报告里写清：

1. 时间周期高者优先：周线趋势与日线信号冲突时，说明日线属于回调还是转折。
2. 量价确认优先：放量配合的信号权重高于缩量信号。
3. 位置优先：超买区的金叉与超卖区的金叉意义不同。
4. 写明“两种解读都成立时，需要什么条件来证伪”。

## 七、输出模板

```markdown
### 技术面结论
一句话结论：当前趋势（上升 / 下行 / 震荡）+ 关键位置（偏高 / 合理 / 偏低）。

### 数据与参数
数据来源：…｜区间：起止日期｜样本：N 根日线｜复权：前复权｜指标参数：SMA20/60、EMA12/26、MACD(12,26,9)、RSI14、BOLL(20,2)、ATR14

### 指标汇总表
| 指标 | 最新值 | 信号 | 说明 |
|---|---|---|---|
| 收盘价 |  | — |  | 
| SMA20 / SMA60 |  | 多 / 空 / 中性 |  |
| MACD (DIFF / DEA / 柱) |  |  |  |
| RSI14 |  |  |  |
| 布林带（上 / 中 / 下） |  |  |  |
| ATR14（占价格 %） |  | — | 止损宽度参考 |
| 量比（5 日 / 20 日） |  |  |  |

### 支撑与阻力
| 类型 | 价格区间 | 依据 | 失效条件 |
|---|---|---|---|

### 冲突信号与解读
- 信号 A vs 信号 B：优先级理由，证伪条件

### 数据缺口
- [MISSING] / [STALE] 项及影响
```

## 八、质量检查

- [ ] 每个指标写明参数、计算区间与样本数。
- [ ] 结论引用的指标数值与表格一致，且由同一份数据算出。
- [ ] 支撑阻力给区间并写明失效条件。
- [ ] 冲突信号已解释，而不是只挑支持结论的信号。
- [ ] 数据缺失或过期已标 `[MISSING]` / `[STALE]`，没有凭记忆填数。
