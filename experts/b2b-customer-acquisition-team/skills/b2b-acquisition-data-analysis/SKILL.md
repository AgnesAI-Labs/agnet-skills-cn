---
name: b2b-acquisition-data-analysis
name_zh: "B2B获客数据分析"
name_ar: "تحليل بيانات استقطاب عملاء الشركات"
description: "Analyze B2B acquisition across channels using real outreach, lead, meeting, opportunity, sales and cost data. Deduplicate at the right level, compare channel funnels and costs, and identify bottlenecks and follow-up experiments."
description_zh: "基于真实获客与销售记录分析 B2B 全渠道获客漏斗、去重转化与获客成本，覆盖网站/广告/内容入站、主动邮件/电话/社媒外联、展会活动、转介绍、渠道合作及混合路径。支持触达/联系人/账户/批次/商机五层粒度去重、外联与入站分渠道口径、CPL/CP-SQL/CAC 严格区分、小样本与未成熟周期护栏、流失瓶颈定位及下一轮可验证实验设计。"
description_ar: "حلّل استقطاب عملاء الشركات عبر القنوات باستخدام بيانات فعلية عن التواصل والعملاء المحتملين والاجتماعات والفرص والمبيعات والتكاليف. أزل التكرار، وقارن مراحل التحويل، وحدد مواطن التسرّب وتجارب التحسين."
category: "data"
category_name: "Data Analysis"
category_name_zh: "数据分析"
category_name_ar: "تحليل البيانات"
examples:
  - "Analyze our customer acquisition data and identify where prospects drop out."
examples_zh:
  - "帮我分析这份客户开发数据，找出转化漏斗的流失环节。"
examples_ar:
  - "حلّل بيانات استقطاب العملاء وحدد المراحل التي يتسرب منها العملاء المحتملون."
license: MIT
metadata:
  display_name_zh: "B2B获客数据分析"
  author: "kiki 77 (debraday885-lab)"
  version: "1.0.0"
---

# B2B 获客数据分析（B2B Acquisition Data Analysis）

本 Skill 面向 B2B 企业、外贸、SaaS、企业服务、渠道销售及增长运营，基于真实获客和销售记录分析从线索获取到成交的表现，支持单次活动复盘以及跨周期、跨渠道、跨团队和跨客群的获客质量与成本对比。

## 1. 适用范围与能力边界

### 适用场景
- 主动外联（开发信/邮件、电话、LinkedIn/社媒、WhatsApp/微信）的送达、回复、正向回复、会议与商机漏斗分析。
- 入站获客（官网询盘、广告、内容）、展会/活动线索、转介绍与渠道合作，以及多渠道混合获客的质量与成本（CPL / CP-SQL / CAC）对比。
- 按国家/地区、行业、ICP 分层、渠道、销售人员、活动批次、消息序列与时间 Cohort 拆分比较，定位漏斗流失环节并设计下一轮对照实验。

### 能力边界与核心护栏
- **严守五层粒度分离**：必须区分 `Touch（触达次数）`、`Contact（独立联系人）`、`Account（独立企业账户）`、`Campaign（活动批次）` 与 `Opportunity（商机）`。绝不把触达次数当独立客户数，绝不把同一公司多个联系人或一人多次触达重复计入分母。
- **分子/分母透明，缺字段绝不替算**：每项指标必须写明分子、分母、粒度与归因窗口。缺少送达、回复、正向回复、会议、成本或成交字段时，对应指标标记为 `not_computable`，严禁用发送量冒充送达量、用打开率替代核心成效、用线索成本（CPL）冒充获客成本（CAC）、或强行横比不同渠道不一致的分母。
- **邮件打开率不作为核心成效指标**：受苹果邮件隐私保护（MPP）与企业安全网关自动预加载影响，打开率极易虚高，仅可作辅助排查，不得单独用于评判触达效果。
- **未知来源单列，不强行归因**：入站或 CRM 记录缺少来源渠道时，单独归入 `unknown` 类别呈现，不猜测或摊派到其他渠道。
- **小样本、未成熟周期与非因果护栏**：样本不足或周期未成熟（存在延迟转化）时显式提示不可做确定性排名；观察性差异仅标为「待验证假设」并转化为下一轮对照实验，绝不将相关性直接说成因果；除非样本、职责和周期具备可比性，否则不自动评判个人销售绩效。
- **无数据不虚构，外部动作不越界**：未提供数据时只交付标准采集模板与口径字典，不编造示例分析结论；不负责潜客搜索、背调、开发信撰写、外联发送或未授权 CRM 读取与社交平台抓取。

## 2. 输入检查与三态自适应策略

1. **有明细记录（CSV / JSON，或先转换的 XLSX）**：XLSX 先按工作表导出为 CSV 并核对日期与编号，再调用 `scripts/metrics_calculator.py analyze-detail` 执行去重聚合、分渠道漏斗与成本复算、分维度对比及异常/小样本/成熟度检查，交付可复算表格（CSV/XLSX）+ 图文分析报告。
2. **仅有汇总记录（无逐行明细）**：调用 `scripts/metrics_calculator.py analyze-summary`，仅计算当前字段明确支持的指标，清晰说明无法去重或无法计算的指标及限制（例如缺成本或零赢单时不推断 CAC）。
3. **无任何数据**：调用 `scripts/metrics_calculator.py export-template` 并结合 `templates/metrics-dictionary.md`、`templates/acquisition-performance-report.xlsx` 交付标准数据采集模板，列出后续要计算各类指标所需的最小字段，绝不编造数据。

## 3. 核心执行流程

按以下 8 步推进，先确认渠道与数据粒度，再选择对应漏斗，不强行串联不同来源：

1. **确认分析目标、统计窗口与口径**：明确分析周期、时区、归因窗口、数据来源与业务问题（单活动诊断 / 混合渠道对比 / 漏斗流失 / 成本复盘）。
2. **识别渠道类型与数据粒度**：将数据按渠道类型归类（`outbound` 外联、`inbound` 入站、`event` 展会活动、`referral_channel` 转介绍与渠道、`unknown` 未知来源），明确记录是触达层、联系人层、账户层还是商机层。参考 `references/event-and-grain-definitions.md`。
3. **执行数据质量体检**：检查缺失事件、重复记录、退信、无效联系人、缺失时间戳、状态定义冲突及跨渠道重叠账户。参考 `references/deduplication-and-cohorts.md`。
4. **按渠道启用对应指标口径并复算**：
   - **外联渠道（仅外联启用）**：送达率（送达/发送）、退信率（退信/发送）、独立联系人回复率（有回复独立联系人/成功送达独立联系人；缺送达时若仅按发送口径必须显式注明）、正向回复率（正向回复独立联系人/成功送达独立联系人，可另报正向回复/全部回复并注明口径）、会议预约率、会议举行率（实际举行/已预约）、合格商机转化率（按账户与会议后双口径注明分母）、赢单率（赢单/已关闭商机）。参考 `references/outreach-metrics.md`。
   - **入站/展会/渠道与成本口径**：分别定义曝光/访问、线索、MQL、SQL、商机、成交阶段；有统一周期费用数据时，严格区分 CPL（单线索成本）、CP-SQL（单合格商机成本）、CAC（单新增客户成本）与收入/投入比。参考 `references/inbound-and-acquisition-metrics.md`。
5. **多维度分组对比**：按国家/地区、行业、ICP 分层、渠道、销售人员、活动批次、消息序列及时间 Cohort 分组比较。
6. **样本量与周期成熟度审计**：对小样本分组与距截止日不足一个销售周期的未成熟 Cohort 打标警示，阻止错误排名。参考 `references/benchmark-and-limitations.md`。
7. **定位流失瓶颈与证据归因**：严格区分 5 类根因（名单与送达质量问题、客群匹配问题、触达响应问题、会议质量问题、销售推进问题），每条结论绑定可核对数据证据。
8. **输出优化假设与下一轮实验设计**：将瓶颈转化为可验证的下一轮测试（明确变量、对照组、目标样本量、观察周期与成功判据），并交付可复算结果表。

## 4. 工具脚本与模板调用说明

以下命令以 skills/b2b-acquisition-data-analysis 为工作目录。也可从团队根目录使用完整脚本路径。本包内置零外部依赖的 Python 脚本 `scripts/metrics_calculator.py`，用于确保去重、分渠道指标与成本计算可复核：

```bash
# 1. 明细数据去重、分渠道漏斗、成本与分维度诊断
python3 scripts/metrics_calculator.py analyze-detail --input records.csv --costs costs.json --group-by channel,country_region --as-of 2026-12-22 --sales-cycle-days 60 --output report.json --export-clean clean_accounts.csv

# 2. 仅汇总数据模式（缺字段标 not_computable，不强行推算）
python3 scripts/metrics_calculator.py analyze-summary --input summary_input.json --output summary_result.json

# 3. 无数据模式（导出标准采集模板字段规范）
python3 scripts/metrics_calculator.py export-template --scope mixed --output collection_schema.json
```

### 配套参考库与模板
- `references/event-and-grain-definitions.md`：五层粒度定义、实体主键规范与跨表关联原则。
- `references/outreach-metrics.md`：外联漏斗全部指标分子/分母、正向回复双口径与打开率失真说明。
- `references/inbound-and-acquisition-metrics.md`：入站/展会/混合渠道漏斗、CPL/CP-SQL/CAC 边界与未知来源单列规则。
- `references/deduplication-and-cohorts.md`：一人多触达、一企多联系人、跨渠道重叠去重与时间 Cohort 成熟度规则。
- `references/benchmark-and-limitations.md`：小样本阈值、延迟转化处理、5 大瓶颈诊断树与对照实验设计模板。
- `templates/acquisition-performance-report.xlsx`：6 表动态公式报告模板（含外联漏斗、入站混合成本、分维样本校验、瓶颈实验与口径字典）。
- `templates/metrics-dictionary.md`：可直接发给业务/运营团队的数据采集与指标口径字典。

## 5. 默认输出规范

1. **数据质量与口径声明**：说明数据范围、记录行数、去重后的独立联系人与独立企业数、跨渠道重叠数、缺失字段、不可计算指标清单、统计窗口与时区。
2. **分渠道漏斗与成本对比表**：外联与入站/展会/渠道分开列明各自适用漏斗及分子/分母；有成本时独立列出 Spend、CPL、CP-SQL、CAC 与收入/投入比，无数据项标 `N/A（不可计算）`。
3. **分维度对比与成熟度标注**：列出国家/行业/批次/销售人员/Cohort 对比表，对小样本或未成熟周期明确标出警示。
4. **关键流失瓶颈与数据证据**：按 5 类瓶颈逐项指出问题环节与量化证据，不凭打开率下结论，不把相关性写成因果。
5. **优化假设与下一轮实验计划**：给出可执行的下一轮测试表（假设、改动变量、对照方式、最小样本量、观察周期、跟踪指标）。
6. **可复算数据交付**：有明细时同步交付清洗去重后的 CSV 或动态公式 Excel 工作簿；无数据时交付空白采集模板。

## 6. 交付前自检清单

- [ ] 每个指标是否都标明了分子、分母、粒度与时间窗口？
- [ ] 是否正确区分了触达次数、独立联系人、独立账户与活动批次，没有重复计数？
- [ ] 外联回复率是否优先按「独立送达联系人」计算？正向回复率是否与总回复率清晰区分？
- [ ] 是否把 CPL、CP-SQL 与 CAC 严格分开？缺成本或零赢单时是否标为不可计算？
- [ ] 是否对高退信、缺字段、未知渠道、小样本与未成熟周期给出了显式标注？
- [ ] 是否避免了把邮件打开率当核心成效指标，以及把观察性差异直接说成因果？

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。

## 指标输入补充

- 明细 CPL 需要明确的 `lead_id`，CAC 需要 `new_customer=1` 标记及同周期费用。联系人、赢单次数与新增客户数可能不同。
- 汇总模式分别提供 `leads` 和 `new_customers`。缺失时对应成本指标不可计算。
- `deal_id` 用于商机去重。缺少 ID 且存在商机记录时，先补齐数据。
- `--as-of` 排除截止日之后的记录。按 `cohort_month` 分组使用账户首次观测触达月份作为近似值，实际获客日期需另行核实。
- 缺失状态和数值 0 的含义不同。缺少关键状态时，应保留不可计算标记。
