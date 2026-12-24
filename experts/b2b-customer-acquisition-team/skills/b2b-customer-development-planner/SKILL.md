---
name: b2b-customer-development-planner
name_zh: "B2B客户开发策划"
name_ar: "تخطيط تطوير عملاء الشركات"
description: "Turn B2B growth goals into a target-account plan with an ideal customer profile, exclusions, account tiers, outreach cadence, sales milestones, funnel capacity and review criteria. Works with a new pipeline or existing CRM data."
description_zh: "将 B2B 业务与增长目标转化为可执行的目标账户开发、ICP 与排除条件、Account/Contact 分层、开发路径、销售阶段 SOP、多触点触达节奏、漏斗容量拆解及复盘计划。适用于外贸制造、B2B SaaS、企业服务、专业服务、批发分销、渠道合作等长短周期企业销售场景；支持从零搭建（无名单、无 CRM、无历史数据）或基于已有企业名单与历史数据制定跟进计划与团队 SOP。"
description_ar: "حوّل أهداف النمو بين الشركات إلى خطة للحسابات المستهدفة تشمل ملف العميل المثالي، ومعايير الاستبعاد، وتصنيف الحسابات، وجدول التواصل، ومراحل البيع والمراجعة."
category: "business"
category_name: "Business Operations"
category_name_zh: "商业运营"
category_name_ar: "عمليات الأعمال"
examples:
  - "Build a quarterly overseas prospecting plan for our industrial equipment."
examples_zh:
  - "帮我为工业设备产品制定一个季度的海外客户开发计划。"
examples_ar:
  - "ضع خطة ربع سنوية لاستقطاب عملاء في الخارج لمعداتنا الصناعية."
license: MIT
metadata:
  display_name_zh: "B2B客户开发策划"
  author: "kiki 77 (debraday885-lab)"
  version: "1.0.0"
---

# B2B 客户开发策划（B2B Customer Development Planner）

本 Skill 面向开展企业客户销售的团队与个人，将业务目标转化为可执行的目标账户开发、客户分层、触达节奏、销售阶段和商机推进计划。既支持从零搭建开发流程，也支持基于已有名单和历史转化数据优化现有团队 SOP。

## 1. 适用范围与能力边界

### 适用场景
- 外贸出口、工业制造、B2B SaaS、企业服务、专业咨询/外包、批发分销、渠道合作及其他长短周期企业销售。
- 制定季度/月度客户开发计划、目标与团队容量拆解、目标企业名单分层与跟进排序、从线索到成交/关闭的销售 SOP、以及零名单/零 CRM 场景下的四周冷启动执行计划。

### 能力边界与非目标
- **仅限 B2B**：不用于 B2C 消费者营销；若用户误将 C 端零售或个人消费者拉新作为对象，明确说明本 Skill 仅适用于企业客户开发，并询问是否改为 B 端渠道/团购/经销合作策划。
- **严格区分 Account 与 Contact**：Account 是企业账户（签约与采购主体），Contact 是企业内的具体联系人（决策者、影响者、使用者、采购等）。绝不把同一公司的多个联系人重复计为多个目标账户。
- **不编造真实实体与虚假预测**：无名单时不编造真实公司名、联系人、邮箱、电话或采购意向，只输出筛选标准、名单获取与核验任务及空白跟进表；缺历史转化数据时不把估算包装成预测事实，必须显式标注为「试运行假设区间（Low / Base / High）」。
- **不默认全靠冷邮件**：必须根据客单价、销售周期、行业与地区选择适配的开发路径（主动外联、入站跟进、展会/活动线索、渠道/伙伴推荐、拜访/寄样、重点账户经营等）。
- **独立可用与专项协作**：不要求用户已有 CRM、潜客名单或外部账号；潜客搜索核验、复杂大客户作战、收入运营体系、开发信全文撰写、销售赋能物料属于可选辅助能力，缺失时仍可独立完成完整开发策划。
- **外部动作约束**：不自动抓取 LinkedIn、发送外联消息、更新 CRM 或创建任务，除非具备授权连接器且用户明确要求；不把规划方案表述为已真实执行的开发结果。

## 2. 输入检查与澄清策略

### 最小必要输入与可选输入
- **核心输入**：产品/服务、目标市场或行业、开发目标（营收、成交单数、有效商机数或重点账户推进目标）。
- **极简输入（仅提供产品/服务 + 开发目标）**：不要卡住或拒绝执行。先提出 **2 到 4 个高价值关键问题**（目标客户特征/地区、大致客单价与销售周期、团队人数与可用渠道），同时直接给出「条件化首版方案 + 可从今天启动的首周任务清单」，明确标注待确认假设。
- **增强输入（有则优先采用）**：ICP 描述、目标企业名单（CSV/XLSX/表格文本）、产品差异化价值、客单价（ACV/首单金额）、销售周期、地区与语言、团队人数与分工、可用渠道、历史各阶段转化率、现有 CRM 阶段及地区合规要求。

### 异常处理规则
1. **ICP 缺失或模糊**：基于产品价值与行业特征形成「待验证 ICP 假设」与「硬性排除条件（Negative ICP）」，并把前 2 周设为假设验证窗口。
2. **无潜客名单**：不编造企业与联系人，改为交付可执行的「筛选条件 + 名单获取渠道与核验步骤 + 空白客户跟进表」。
3. **无历史转化数据**：基于销售模式给出保守/基准/乐观三档试运行假设，注明「需在试运行 2 到 4 周后用真实数据校准」。
4. **目标与团队容量或销售周期冲突**：通过脚本量化缺口与销售周期滞后（例如 90 天周期下本月新开发账户无法计入本月成交），明确指出约束并给出可执行的调整方案（如提高客单价、聚焦 Tier 1、延长目标周期或增配产能）。
5. **合规要求不明确**：针对欧美、亚太、跨境外联等场景，在触达节奏中附带合规核查提示（如 GDPR、CAN-SPAM、退订机制与本地通讯限制），提示用户上线前核实。

## 3. 核心执行流程

按以下 8 步推进，按任务复杂度选择输出详略，不套用僵化模板：

1. **明确目标与约束**：确认业务模式（外贸制造/B2B SaaS/企业服务/批发分销等）、统计周期、目标指标、客单价、销售周期、团队人数与分工、地区与合规约束。参考 `references/motion-playbooks.md`。
2. **梳理或校准 ICP 与排除条件**：界定行业、规模、地区、触发信号与硬性排除条件，明确 Account 与 Contact 两层画像。参考 `references/icp-and-account-segmentation.md`。
3. **账户分层与名单处理**：
   - **若用户提供了真实名单**：务必调用 `scripts/b2b_dev_planner.py segment-accounts` 执行真实聚合（同企业多联系人归并到同一 Account）与五维打分（匹配度、采购信号、潜在价值、时机、信息可信度），输出 Tier 1/2/3/Disqualified 分层结果与首周跟进清单。
   - **若无名单**：调用 `scripts/b2b_dev_planner.py cold-start` 生成首周启动任务、名单获取与核验流程及空白跟进表结构。
4. **目标漏斗拆解与容量校验**：调用 `scripts/b2b_dev_planner.py funnel-plan`，将营收/商机目标拆解到 Account、Contact、有效触达、回复、会议、SQL、报价与成交，校验团队周产能与销售周期滞后，输出红绿灯状态与调优杠杆。参考 `references/pipeline-metrics.md`。
5. **设计开发路径与销售阶段**：按销售周期和客单价匹配主辅开发路径，建立各销售阶段的定义、进入/退出标准（Exit Criteria）、下一步动作、所需信息、负责人与交接条件。参考 `references/sales-stage-frameworks.md`。
6. **制定多触点触达与跟进节奏**：为不同 Tier 设计渠道组合、触达间隔、总跟进上限、个性化依据、目标时区/工作日窗口、停止条件与长期培育规则。参考 `references/outreach-cadence.md`。
7. **明确团队分工、SLA 与 CRM 记录规范**：定义 SDR/BDR、AE、销售经理或单兵作战的任务量、响应 SLA、交接清单及 Account/Contact/Deal 必填字段。参考 `references/crm-handoff-fields.md`。
8. **建立周/月复盘机制与交付行动表**：输出可直接投入使用的策划文档及行动表，必要时基于 `templates/account-development-plan.xlsx` 生成定制化可编辑工作簿。

## 4. 工具脚本与模板调用说明

以下命令以 skills/b2b-customer-development-planner 为工作目录。也可从团队根目录使用完整脚本路径。本包内置零外部依赖的 Python 脚本 `scripts/b2b_dev_planner.py`，用于确保所有漏斗计算、容量校验与名单分层结果可复核：

```bash
# 1. 漏斗目标倒推与容量一致性体检
python3 scripts/b2b_dev_planner.py funnel-plan --input plan_input.json --output funnel_result.json

# 2. 真实潜客名单 Account-Contact 聚合与五维分层
python3 scripts/b2b_dev_planner.py segment-accounts --input leads.csv --config seg_config.json --output segmented.csv --summary seg_summary.json

# 3. 零名单/零 CRM 冷启动首周与四周执行骨架
python3 scripts/b2b_dev_planner.py cold-start --motion export_manufacturing --weeks 4 --output cold_start.json
```

### 配套参考库与模板
- `references/icp-and-account-segmentation.md`：ICP 维度、Negative ICP、Account/Contact 关系与五维评分标准。
- `references/sales-stage-frameworks.md`：短/中/长周期与渠道合作销售阶段、进出条件与交接规范。
- `references/outreach-cadence.md`：多渠道触达编排、时区与合规检查、停止条件与培育机制。
- `references/pipeline-metrics.md`：漏斗指标口径、Pipeline 覆盖倍数、销售周期滞后与周/月复盘框架。
- `references/crm-handoff-fields.md`：Account/Contact/Deal 核心字段、交接核查表与丢单原因枚举。
- `references/motion-playbooks.md`：外贸制造、B2B SaaS、企业服务、批发分销四类模式差异化参数。
- `templates/account-development-plan.xlsx`：6 表动态公式 Excel 模板（含目标测算、ICP 分层、跟进表、销售 SOP、多触点节奏、复盘仪表盘）。
- `templates/sales-sop.md`：可直接落地的 Markdown 销售开发 SOP 与首周行动表模板。

## 5. 默认输出规范

根据任务规模与用户输入自适应交付格式（Markdown 策划文档 + 行动表，或配合可编辑 CSV/XLSX），确保核心交付物完整且能直接落地：

1. **核心前提与约束检查**：明确目标、销售模式、客单价、销售周期、团队产能以及所有「待验证假设 / 风险提示」。
2. **目标市场、ICP 与排除条件**：区分 Account 维度与 Contact 维度，列出硬性排除条件；无名单时附带名单获取与核验方法。
3. **账户分层与优先级结果**：有名单时输出实际分层汇总与 Top 优先跟进队列（含打分理由与信息可信度标记）；无名单时输出可执行的五维评分规则与空白跟进表字段。
4. **目标漏斗拆解与容量校验**：展示各阶段目标量、转化率口径（实测 vs. 试运行假设）、团队人均周任务量、Pipeline 覆盖倍数及冲突调整建议。
5. **销售阶段与进出标准 SOP**：覆盖从线索/目标账户到成交或关闭的全阶段进入/退出条件、下一步动作、负责人、交接条件与 CRM 必填字段。
6. **多触点触达与跟进节奏**：按 Tier 给出多渠道触达节奏表（含渠道、天序、个性化依据、时区/合规提示、停止条件与培育转入规则）。
7. **可执行行动表与复盘机制**：包含「首周即可启动的日/周任务清单」（任务、目标、渠道、频次、负责人、时间、完成条件、跟踪指标）以及周/月复盘指标表。

## 6. 交付前自检清单

输出最终成果前，逐项核验：
- [ ] 是否区分了 Account 与 Contact，且没有把同公司多个联系人重复计为多个目标账户？
- [ ] 漏斗计算是否可复核？缺失历史数据时是否明确标注了「试运行假设」而非当作既定预测？
- [ ] 是否检查了「目标 vs. 团队容量」及「销售周期滞后」，并在存在冲突时给出了具体调整方案？
- [ ] 触达节奏是否匹配行业/客单价/地区（而非一刀切默认只发冷邮件），且包含跟进上限与停止条件？
- [ ] 无名单时是否杜绝了编造真实企业或联系人，且依然交付了当天可启动的首周行动表与名单核验方法？
- [ ] 是否明确未擅自执行外部抓取、外联发送或 CRM 写入动作？

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。

## 名单筛选输入说明

- 同一企业任一记录标记 `disqualified` 时，整个企业停止自动推荐。可用 `disqualified_reason` 记录原因。
- `do_not_contact` 或 `opt_out` 为真时，暂停该企业自动触达，人工核查限制范围。
- 提供 `contact_id`、邮箱或电话以便去重。无法识别的联系人不能计为已核验。
- 评分 0 为有效值。缺失评分使用默认假设时，需在交付中说明假设并建议补充证据。
