# B2B 获客数据分析口径字典与采集模板（Metrics Dictionary）

> 使用说明：若当前尚无可用数据，请先按本模板导出或登记最近 30-90 天记录；分析时严格按本字典统一分子、分母与粒度。

## 一、最小明细采集字段表（CSV / Excel 列名标准）

| 列名 | 必填度 | 粒度 | 说明与标准值 |
| :--- | :---: | :--- | :--- |
| `event_date` | 必填 | Touch/Lead | 事件日期（`YYYY-MM-DD`），用于周期窗口与 Cohort 成熟度判断 |
| `channel` | 必填 | 渠道 | 具体渠道名（如 `cold_email` / `website_form` / `trade_show` / `linkedin` / `unknown`） |
| `channel_type` | 必填 | 渠道大类 | `outbound` / `inbound` / `event` / `referral_channel` / `unknown` |
| `campaign_id` | 推荐 | Campaign | 活动、广告计划、展会或外联批次标识 |
| `account_id` | 推荐 | Account | 企业唯一 ID（缺失时用归一化 `domain` 或 `company_name` 聚合） |
| `company_name` | 必填 | Account | 企业名称 |
| `contact_id` | 推荐 | Contact | 联系人唯一 ID（缺失时用归一化 `email` 或姓名+公司聚合） |
| `country_region` | 可选 | 分组维度 | 国家或地区 |
| `industry` | 可选 | 分组维度 | 行业细分 |
| `icp_tier` | 可选 | 分组维度 | `Tier 1` / `Tier 2` / `Tier 3` |
| `owner` | 可选 | 分组维度 | 负责销售/SDR |
| `sent` / `delivered` / `bounced` | 外联必填 | Touch | `1` 或 `0`（仅外联启用；入站留空） |
| `replied` / `positive_reply` | 外联必填 | Contact | `1` 或 `0`（剔除自动回复；正向回复与总回复分列） |
| `mql` | 入站推荐 | Lead | `1` 或 `0`（营销合格线索） |
| `meeting_booked` / `meeting_held` | 通用推荐 | Contact/Account | `1` 或 `0`（区分预约与实际举行） |
| `sql` | 通用推荐 | Account/Opp | `1` 或 `0`（销售认可的合格商机） |
| `deal_id` | 通用推荐 | Opportunity | 商机唯一标识（用于准确去重与赢单率计算） |
| `deal_closed` / `deal_won` | 通用推荐 | Opportunity | `1` 或 `0`（赢单率分母必须为已关闭商机） |
| `revenue` | 可选 | Opportunity | 赢单金额（注明币种，仅 `deal_won=1` 计入） |

## 二、配套渠道费用表（计算 CPL / CP-SQL / CAC 时必填）

| `channel` | `period_start` | `period_end` | `spend` | `currency` | `cost_scope` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `website_form` | `2026-10-01` | `2026-12-22` | `60000` | `CNY` | 媒体投放+落地页直接费 |
| `trade_show` | `2026-10-01` | `2026-12-22` | `85000` | `CNY` | 展位+差旅+物料直接费 |
| `cold_email` | `2026-10-01` | `2026-12-22` | `15000` | `CNY` | 名单工具+发信工具直接费 |

## 三、核心指标标准公式速查

1. **送达率** = 送达触达数 / 发送触达数（仅外联）
2. **退信率** = 退信触达数 / 发送触达数（仅外联）
3. **独立联系人回复率** = 有实质回复的独立联系人 / 成功送达的独立联系人（缺送达时标注发送口径）
4. **正向回复率** = 有正向回复的独立联系人 / 成功送达的独立联系人（另报：正向回复 / 全部回复）
5. **会议举行率** = 实际举行会议数 / 已预约会议数
6. **合格商机转化率（账户级）** = 产生 SQL 的独立企业数 / 被触达（或进入渠道）的独立企业数
7. **赢单率** = 赢单商机数 / 已关闭商机数（不含未关闭在途商机）
8. **CPL** = 渠道总投入 / 独立线索数，需提供 lead_id；触达联系人不替代线索
9. **CP-SQL** = 渠道总投入 / 合格商机（SQL）数
10. **CAC** = 渠道总投入 / 新增赢单客户（Account）数（零赢单或缺费用时标不可计算）
