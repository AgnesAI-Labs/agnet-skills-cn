# CRM 记录字段与团队交接规范（CRM & Handoff Fields）

即使团队目前尚未采购专业 CRM（仅使用 Excel / 飞书多维表格 / Google Sheets），也应按以下三层字段结构建表，以便未来无缝迁移。

## 1. Account（企业账户层）必填字段

| 字段名 | 说明 | 示例值 |
| :--- | :--- | :--- |
| `account_id` | 企业唯一标识（避免重名混淆） | `ACC-0001` |
| `company_name` | 企业标准全称 | `Apex Industrial GmbH` |
| `website_or_domain` | 官网或主域名（用于去重） | `apex-industrial.de` |
| `country_region` | 国家/地区与时区 | `Germany (CET)` |
| `industry` | 细分行业 | `Precision Machinery` |
| `company_size` | 规模区间（人数或年营收） | `100-500 employees` |
| `account_tier` | 分层结果 | `Tier 1 / Tier 2 / Tier 3 / Disqualified` |
| `icp_score` | 五维综合分（0-100） | `82` |
| `account_owner` | 责任销售 | `Zhang Wei` |
| `account_status` | 账户当前状态 | `Target / Active Outreach / Opportunity / Customer / Nurture / Disqualified` |

## 2. Contact（联系人层）必填字段

| 字段名 | 说明 | 示例值 |
| :--- | :--- | :--- |
| `contact_id` | 联系人唯一标识 | `CON-0001` |
| `account_id` | 关联所属企业 `account_id` | `ACC-0001` |
| `full_name` | 姓名 | `M. Weber` |
| `job_title` | 职位 | `Head of Procurement` |
| `buying_role` | 采购角色 | `Decision Maker / Champion / Evaluator / Procurement` |
| `preferred_channel` | 首选合规渠道 | `Email / Phone / LinkedIn / WhatsApp / WeChat` |
| `verification_status` | 信息核验状态 | `Verified / Unverified / Bounced / Opt-Out` |
| `last_touch_date` | 最近一次触达日期 | `2026-12-22` |
| `touch_count` | 本轮已触达次数 | `3` |

## 3. Deal / Opportunity（商机层）必填字段

| 字段名 | 说明 | 示例值 |
| :--- | :--- | :--- |
| `deal_id` | 商机唯一标识 | `OPP-2026-001` |
| `account_id` | 关联企业 | `ACC-0001` |
| `primary_contact_id` | 主推动联系人 | `CON-0001` |
| `source_motion` | 来源路径 | `Outbound / Inbound / Trade Show / Partner Referral` |
| `sales_stage` | 当前销售阶段 | `S2-Discovery / S3-SQL / S4-Demo / S5-Proposal` |
| `estimated_value` | 预期订单/年合约金额与币种 | `USD 45,000` |
| `expected_close_date` | 预计签约日期 | `2027-03-15` |
| `next_step` | 下一步具体动作（动词+双方责任） | `Send 2 test units & confirm spec call` |
| `next_step_date` | 下一步截止日期（防停滞必填） | `2026-12-29` |
| `close_reason` | 关闭/丢单原因（S7 必填） | 见下方标准枚举 |

## 4. 关键交接核查表（Handoff Checklists）

### 交接点 A：SDR / BDR -> AE（进入 S3 合格商机）
- [ ] 已确认企业匹配 ICP 且无硬性排除项。
- [ ] 已记录至少 1 个明确业务痛点或采购触发事件。
- [ ] 已明确参会联系人职位与决策链位置。
- [ ] 已预约带明确议程的下一步会议（双方确认日历/时间）。
- [ ] 已在记录中写清此前触达历史与客户核心关注点，避免 AE 重复提问。

### 交接点 B：AE / 销售 -> 交付 / 客户成功 / 跟单（S6 赢单后）
- [ ] 合同/PO、价格条款、付款节点与交付清单已归档。
- [ ] 同步客户签约时的核心期望指标、特殊定制承诺与潜在风险点。
- [ ] 介绍双方对接人并安排启动会（Kick-off）。

## 5. 标准关闭/丢单原因枚举（Closed-Lost / Nurture Reasons）

复盘时必须统一口径，禁止只填「客户不要了」：
1. `No Response - Cadence Completed`（走完触达节奏无回复）
2. `Timing / No Current Budget`（时机未到/本期无预算，可转培育）
3. `Price / Margin Mismatch`（价格或利润空间不匹配）
4. `Product / Technical Gap`（产品功能、参数或认证不满足）
5. `Competitor Selected`（选择竞品，需注明竞品名称）
6. `Disqualified - Bad ICP Fit`（核实后不符合 ICP）
7. `Opt-Out / Compliance Restriction`（客户退订或合规受限）
