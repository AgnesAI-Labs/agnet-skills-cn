# B2B 获客数据分析 / B2B Acquisition Data Analysis

面向 B2B 企业、外贸、SaaS、企业服务、渠道销售及增长运营，基于真实获客和销售记录分析从线索获取到成交的表现，支持外联、入站、展会活动、转介绍、渠道合作及混合路径的可复算漏斗与成本分析。

Analyze B2B acquisition and sales records across outbound, inbound, events, referrals, and hybrid motions with strict grain separation (Touch, Contact, Account, Campaign, Opportunity), transparent numerator/denominator definitions, CPL/CP-SQL/CAC cost accounting, small-sample and cohort maturity guards, and experiment design.

## 核心功能与适用场景 / Features & Use Cases

- **五层粒度去重复算（`analyze-detail`）**：自动区分触达次数（Touch）、独立联系人（Unique Contact）、独立企业（Unique Account）、活动批次与商机；精准处理一人多次触达、一家公司多联系人及跨渠道重叠账户。
- **外联与入站分渠道口径**：外联渠道按送达/退信/独立回复/正向回复/会议预约与举行/SQL/赢单核算，自动屏蔽邮件打开率误导；入站/展会/渠道按线索/MQL/SQL/赢单核算，未知来源单列不强行归因。
- **严格区分 CPL、CP-SQL 与 CAC**：按统一周期与归因口径计算单线索成本、单合格商机成本、单客户获取成本与收入/投入比，缺成本或零赢单时标记 `not_computable`，绝不把 CPL 当 CAC。
- **小样本、未成熟周期与瓶颈诊断**：自动检测小样本分组与延迟转化未成熟 Cohort，防止错误排名；定位名单/送达、客群匹配、触达响应、会议质量与销售推进 5 类瓶颈并输出下一轮对照实验假设。
- **汇总模式与无数据模板（`analyze-summary` / `export-template`）**：仅提供汇总数据时只计算支持指标并标明限制；无数据时交付采集模板与口径字典，绝不虚构分析。
- **动态公式工作簿**：内置 6 表动态公式模板 `templates/acquisition-performance-report.xlsx` 与 `templates/metrics-dictionary.md`。

## 典型调用示例 / Example Prompts

- “分析最近一个月的开发信数据，找出回复率低的原因。”
- “比较不同国家、行业和销售人员的正向回复率与会议转化。”
- “根据 CRM 导出数据分析从首次触达到商机的漏斗流失。”
- “比较两批外联活动，判断哪种目标客群和触达节奏更值得继续测试。”
- “帮我比较官网询盘、展会和开发信的获客质量及成本。”

## 输入、输出与能力限制 / Inputs, Outputs & Limitations

- **最小输入**：获客或 CRM 明细/汇总数据及统计目标（至少包含周期与触达/线索分母）；无数据时直接输出采集模板。
- **推荐补充**：`account_id`、`contact_id`、`campaign_id`、渠道、发送/送达/退信/回复/正向回复/会议/SQL/报价/赢单/关闭状态、金额、成本与时间戳。
- **输出交付物**：数据质量与口径说明、分渠道漏斗与成本对比表、分维度与成熟度标注、关键流失证据、下一轮实验计划，以及可复算 CSV/XLSX。
- **能力边界**：不负责潜客搜索、背调、开发信撰写或邮件发送；不把相关性直接说成因果；不对未授权数据或不可比个人绩效做自动评判。

## 仓库与许可 / Repository & License

- **GitHub Repository**：`https://github.com/debraday885-lab/b2b-acquisition-data-analysis`（待发布占位）
- **License**：本项目采用 [MIT License](./LICENSE)，`Copyright (c) 2026 kiki 77 (debraday885-lab)`。
