# B2B 客户开发策划 / B2B Customer Development Planner

面向开展企业客户销售的团队与个人，将业务目标转化为可执行的目标账户开发、客户分层、触达节奏、销售阶段和商机推进计划。

Turn B2B revenue or pipeline goals into an actionable customer development plan covering ICP and exclusion rules, Account/Contact segmentation, multi-channel outreach cadences, sales stage SOPs, capacity-checked funnel math, and weekly/monthly review trackers.

## 核心功能与适用场景 / Features & Use Cases

- **全场景 B2B 适配**：支持外贸出口、工业制造、B2B SaaS、企业服务、专业服务、批发分销、渠道合作等长短周期企业销售。
- **目标漏斗拆解与容量体检（`funnel-plan`）**：从营收、成交单数或合格商机目标倒推各阶段任务量；有历史数据时按实测转化率复算，缺数据时标注 Low/Base/High 试运行假设区间，并自动校验团队产能与销售周期滞后冲突。
- **Account / Contact 分离与五维名单分层（`segment-accounts`）**：读取真实潜客 CSV/JSON 名单，将同企业多联系人聚合到单一 Account，按企业匹配度、需求信号、潜在价值、时机、信息可信度打分，划分 Tier 1/2/3 与排除项，生成可直接导入跟进表或 CRM 的优先队列。
- **零基础冷启动（`cold-start`）**：即使没有客户名单、没有 CRM、没有历史数据，也能独立交付待验证 ICP 假设、名单获取与核验 SOP、首周日任务清单、四周推进计划及空白跟进表，绝不编造虚假企业或联系人。
- **多渠道触达节奏与销售阶段 SOP**：按销售模式和客单价匹配主动外联、入站跟进、展会活动、渠道引荐、寄样/拜访等组合，明确进入/退出标准、SLA、CRM 必填字段、停止条件与合规核查点。
- **开箱即用动态模板**：内置 6 表动态公式工作簿 `templates/account-development-plan.xlsx` 与 `templates/sales-sop.md`。

## 典型调用示例 / Example Prompts

- “我们做工业设备出口，帮我制定一个季度海外客户开发计划。”
- “根据这份目标企业名单，划分优先级并安排销售跟进节奏。”
- “帮我搭建从线索进入到成交/关闭的 B2B 销售 SOP。”
- “销售团队有 5 个人，目标每月新增 10 个有效商机，帮我拆解目标和动作。”
- “没有客户名单和 CRM，帮我制定一个四周可执行的客户开发计划。”

## 输入、输出与能力限制 / Inputs, Outputs & Limitations

- **最小输入**：产品/服务说明 + 开发目标（营收、商机数或重点客户推进目标）。
- **推荐补充**：目标市场/地区、ICP、已有企业名单（CSV/XLSX）、客单价、销售周期、团队人数与分工、可用渠道、历史转化率、CRM 阶段与合规限制。
- **输出交付物**：ICP 与排除条件、Account/Contact 分层规则与结果、漏斗与容量校验表、销售阶段及进出标准 SOP、多触点触达节奏表、CRM 字段与交接规范、首周/月度行动表及周月复盘表（支持 Markdown / CSV / 动态公式 XLSX）。
- **能力边界**：
  - 仅适用于 B2B 业务，不用于 B2C 消费者营销。
  - 不负责真实潜客全网检索与邮箱/职位验证，不保证联系人可达或成交。
  - 未配置授权连接器且未获用户明确指令时，不自动抓取第三方平台、发送外联消息或写入 CRM。

## 仓库与许可 / Repository & License

- **GitHub Repository**：`https://github.com/debraday885-lab/b2b-customer-development-planner`（待发布占位）
- **License**：本项目采用 [MIT License](./LICENSE)，`Copyright (c) 2026 kiki 77 (debraday885-lab)`。
