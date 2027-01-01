---
name: news-sentiment-review
name_zh: 消息与情绪扫描
description: >-
  Scan company announcements, news, industry policy and macro events, then map fund flows
  and market sentiment: turnover, margin balance, institutional positioning, analyst rating
  changes and upcoming event dates. Separates disclosed facts from market interpretation and
  marks unverified claims. Use for event-driven analysis, policy impact, capital flow checks
  and sentiment temperature in a trading review.
description_zh: >-
  扫描公司公告、新闻、行业政策与宏观事件，并结合换手率、融资融券、机构持仓、分析师评级变动
  与未来事件日期刻画资金流向和市场情绪。区分已披露事实与市场解读，未证实信息明确标注。
  适用于事件驱动分析、政策影响、资金面检查与交易分析中的情绪温度判断。
category: research
category_name: Investment Research
category_name_zh: 投资研究
examples:
  - Scan announcements and news for this stock over the last 30 days.
  - What does this policy mean for the sector, and has the price already reacted?
  - Are institutions adding or trimming this name? Show me the flow data and its caveats.
examples_zh:
  - 扫描这只股票最近 30 天的公告和新闻。
  - 这项政策对板块意味着什么？股价是不是已经反映过了？
  - 机构在加仓还是减仓？给我资金数据以及口径上的注意事项。
author: agnes
version: 1.0.0
tags:
  - news
  - sentiment
  - fund-flow
  - policy
license: MIT
---

# 消息与情绪扫描（News & Sentiment Review）

目标：回答“最近发生了什么、这些事有没有被价格反映、资金和情绪在往哪个方向走”，为交易提案提供事件与时间窗口依据。

## 一、何时启用

- 梳理分析日前的公司公告、业绩预告、行业政策与宏观事件。
- 判断某条消息的影响方向、影响量级和是否已被价格反映。
- 查看资金流向、融资融券、机构持仓与分析师评级变化。
- 描述市场情绪与未来 4 周的事件日历。

## 二、时间窗口与来源

| 项目 | 规则 |
|---|---|
| 默认消息窗口 | 最近 30 天；重大事项回溯至最近一次财报或公告 |
| 未来事件 | 列出未来 4 周内的业绩披露、解禁、股东大会、政策窗口等 |
| 来源优先级 | 用户提供 > 已连接的资讯类 MCP > WebSearch > WebFetch |
| 来源等级 | 交易所公告与公司披露 > 权威财经媒体 > 券商研报 > 自媒体与传闻 |

- 团队中消息、政策与资金数据由主理人检索并写入任务简报；成员只使用简报中的信息，简报没有的标 `[MISSING]`。
- 需要自己检索时（主理人单独使用本技能）写明关键词与检索日期；拿不到信息标注 `[MISSING]`，不得虚构公告、研报或资金数字。
- 超过 90 天未更新的信息标 `[STALE]`。
- 自媒体、股吧与未证实传闻一律标注“未证实”，不作为结论依据。

## 三、消息面扫描

对每条重要消息记录五项：

| 字段 | 说明 |
|---|---|
| 日期 | 事件发生或公告日期 |
| 来源 | 公告编号、媒体名称或链接、检索日期 |
| 事实摘要 | 只写已披露的事实，不写解读 |
| 影响维度 | 业绩 / 估值 / 政策 / 情绪，以及影响方向（利好 / 利空 / 中性） |
| 是否已反映 | 当日或次日的价格与成交反应，判断是否已被消化 |

影响量级用“高 / 中 / 低”标注，并写一句理由（如涉及金额占营收比例、是否改变长期逻辑）。

## 四、资金面

| 指标 | 适用市场 | 口径提醒 |
|---|---|---|
| 主力 / 超大单净流入 | A 股 | 各行情软件定义不同，跨源不直接相加 |
| 北向资金持股市值变化 | A 股 | 以交易所或官方披露为准，注意披露节奏 |
| 融资余额与融资买入占比 | A 股、部分港股 | 反映杠杆情绪，滞后于价格 |
| 机构持仓与股东增减持 | A 股 / 港股 / 美股 | 定期报告披露，存在滞后 |
| 大宗交易折溢价 | A 股 | 折价显著可能反映减持意愿 |
| 卖空比例、期权持仓 | 美股 / 港股 | 用于观察空头与对冲需求 |

拿不到资金数据时，改用成交额、换手率、量比等可得指标描述，并说明替代关系与局限。

## 五、情绪温度

用四级刻度描述并给出依据：

| 温度 | 典型特征 |
|---|---|
| 偏冷 | 成交额萎缩、换手率低位、讨论热度低、评级下调 |
| 中性 | 成交与换手处于近期均值附近 |
| 偏热 | 成交额与换手率显著放大、利好集中出现、评级上调 |
| 过热 | 连续涨停或大幅波动、换手率极端、题材炒作与传闻主导 |

情绪判断必须写明依据指标与数值；区分短期情绪与中长期逻辑，不把情绪热度直接当作买入理由。

## 六、输出模板

```markdown
### 消息与情绪结论
一句话结论：消息面（偏多 / 偏空 / 中性）+ 情绪温度（偏冷 / 中性 / 偏热 / 过热）+ 是否已反映。

### 重要消息（窗口：____ 至 ____｜检索日期：____）
| 日期 | 来源 | 事实摘要 | 影响维度与方向 | 量级 | 是否已反映 |
|---|---|---|---|---|---|

### 资金与情绪指标
| 指标 | 数值 | 数据日期 | 来源 | 口径与局限 |
|---|---|---|---|---|

### 未来事件日历（未来 4 周）
| 日期 | 事件 | 类型 | 潜在影响 |
|---|---|---|---|

### 数据缺口
- [MISSING] / [STALE] 项及影响
```

## 七、质量检查

- [ ] 每条消息都有日期与来源，事实与解读分开。
- [ ] 资金指标写明了口径与数据日期，跨源数据没有直接相加。
- [ ] 情绪温度有数值依据，不只给结论。
- [ ] 未证实的传闻已标注，且未作为结论依据。
- [ ] 未来事件有具体日期，无法确认日期的标为待定。
- [ ] 缺失或过期信息已标 `[MISSING]` / `[STALE]`。
