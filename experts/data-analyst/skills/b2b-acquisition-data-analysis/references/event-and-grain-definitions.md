# 事件与分析粒度定义（Event & Grain Definitions）

在 B2B 获客分析中，绝大多数数据错误都源于「粒度混用」（例如把发送 5 封跟进邮件算成触达 5 个客户，或把同公司 3 位联系人算成 3 家企业）。分析前必须先锁定以下五层粒度。

## 1. 五层核心粒度表

| 粒度层级 | 唯一标识（推荐主键） | 统计含义 | 适用指标 | 严禁混用的错误示例 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 触达层（Touch / Event）** | `touch_id` / 行号 | 每一次发送、拨号、私信、点击或表单提交动作 | 总发送量、送达率、退信率、触达频次分布 | 用总发送次数当独立联系人回复率的分母 |
| **2. 联系人层（Unique Contact）** | `contact_id` 或归一化 `email`/`phone` | 去重后的单个业务联系人 | 独立联系人回复率、正向回复率、联系人会议预约率 | 同一人发 4 封邮件回 1 封，误算为 1/4=25% 而不标注触达口径 |
| **3. 企业账户层（Unique Account）** | `account_id` 或归一化 `domain`/`company_name` | 去重后的独立目标企业 | 账户级会议率、账户级 SQL 转化率、跨渠道重叠账户数 | 同公司 3 人回复误算为 3 家企业产生商机 |
| **4. 活动批次层（Campaign / Batch）** | `campaign_id` / `sequence_id` | 某次外联序列、广告计划、展会或内容活动 | 批次间转化对比、批次成本、A/B 测试复盘 | 混算不同时间窗与不同客群的批次而不标注 |
| **5. 商机层（Opportunity / Deal）** | `deal_id` / `opportunity_id` | 立项跟进的采购商机（一家企业可有多个商机） | SQL->报价率、赢单率（赢单/已关闭商机）、平均客单价、销售周期 | 用赢单数除以全部在途商机（含未关闭）冒充赢单率 |

## 2. 渠道类型标准分类

先识别渠道再选漏斗，不强行把不同来源塞进同一分母：
- `outbound`：主动邮件/开发信、外呼电话、LinkedIn/社媒主动私信、WhatsApp/微信主动开发。
- `inbound`：官网表单/询盘、SEM/信息流广告、SEO/内容下载、免费试用注册。
- `event`：行业展会扫码、线下沙龙、线上 Webinar 报名与参会。
- `referral_channel`：老客转介绍、生态伙伴推荐、区域渠道/经销商引入。
- `unknown`：缺少来源标记或无法追溯的记录（必须单列，严禁强行归因到某一渠道）。

## 3. 最小必要字段清单

- **外联最小必采**：`campaign_id`、`account_id`（或 `company_name`/`domain`）、`contact_id`（或 `email`）、`sent`、`delivered`、`bounced`、`replied`、`positive_reply`、`meeting_booked`、`meeting_held`、`sql`、`deal_won`、`deal_closed`、`event_date`。
- **入站/展会/混合最小必采**：`channel`、`channel_type`、`lead_id`/`contact_id`、`account_id`、`mql`、`sql`、`deal_won`、`deal_closed`、`revenue`、`event_date` + 同周期渠道费用表（`channel`, `spend`）。
