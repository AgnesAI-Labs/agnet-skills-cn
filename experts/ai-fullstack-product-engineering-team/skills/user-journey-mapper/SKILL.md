---
name: user-journey-mapper
description: "Turn research, feedback, behavioral data, or scenarios into a user journey map with offline HTML, SVG, and editable JSON. Compare current and target journeys, service handoffs, and priority improvements."
name_zh: "用户旅程图生成"
description_zh: "面向数字产品、线下服务、零售电商、B2B客户生命周期与企业内部员工流程，将访谈记录、客服反馈、行为数据或场景描述整理并渲染为真实可打开、可阅读的可视化用户旅程图（默认离线 HTML 与 SVG，保留可编辑 JSON 源文件），识别关键时刻、跨渠道断点、前后台衔接问题与排序后的体验改进机会，支持 As-is 与 To-be 对照及服务蓝图视图。"
category: "creative"
category_name: "Design & Creative"
category_name_zh: "设计创意"
examples_zh: ["帮我根据用户反馈生成一份电商购物用户旅程图。"]
name_ar: "رسم رحلة المستخدم"
description_ar: "حوّل نتائج البحث والملاحظات والسيناريوهات إلى خريطة رحلة للمستخدم بصيغ HTML وSVG وJSON القابل للتحرير، وقارن الرحلة الحالية بالمستهدفة وحدد فرص التحسين."
category_name_ar: "التصميم والإبداع"
examples_ar: ["أنشئ خريطة لرحلة التسوق عبر الإنترنت بناءً على ملاحظات العملاء."]
license: MIT
metadata:
  author: "kiki 77 (debraday885-lab)"
  version: "1.0.0"
---

# 用户旅程图生成（User Journey Mapper）

本 Skill 帮助产品经理、UX/UI 设计师、用户研究员、服务设计师与运营/CX 负责人，把用户访谈、客服记录、行为数据、现有流程或初步假设场景，转化为**结构清晰、证据透明、真实可打开阅读的可视化用户旅程图**与可落地的体验优化方案。

## 1. 适用范围与核心边界

### 适用场景
- **数字产品任务旅程**：如新用户注册到首次完成核心任务、下单支付、AI 工具首次生成等单次或跨会期任务体验。
- **线下/跨渠道服务旅程**：如门店进店咨询购买售后、医疗/教育/金融跨线上线下全链路服务体验。
- **B2B 客户生命周期旅程**：从初次接触、评估试用、签约实施到续约扩购的多触点旅程与流失节点定位。
- **员工内部流程旅程**：如新员工入职、审批报销、工单协作等内部服务体验梳理。
- **现状与目标对照（As-is / To-be）**：对比当前体验断点与理想服务流程，明确前后台改动作与验证指标。

### 核心原则与能力边界
- **真实可视化优先**：除用户明确要求纯文字外，默认必须基于结构化数据实际渲染可打开的 **HTML / SVG 可视化旅程图**（并保留可编辑 `journey-data.json` 源文件以便修改阶段后一键重绘）；**不以 Markdown 表格或 Mermaid 源码替代可视化图**。
- **角色与粒度不混用**：明确区分用户任务、客户生命周期/服务与员工旅程；若同一业务涉及目标完全不同的多个角色（如买方与卖方、员工与 HR），应分别绘制，不强行揉成一条旅程。
- **严禁编造证据、原话与情绪**：清晰区分 `[实证]`（用户原话/行为数据/业务事实）、`[推断]` 与 `[假设]`。缺少研究证据时必须标明「假设版」并附待验证问题清单；**缺少情绪依据时隐藏情绪曲线泳道，绝不为了填满模板编造情绪分数或用户原话**。
- **区分用户旅程图与内部流程图**：当输入只有内部业务流程而缺少用户视角时，先说明差异，再以用户目标为主线重构阶段，将内部处理放入后台支持泳道。
- **独立可用与职责边界**：不要求外部研究工具或白板 MCP；负责旅程建模、视觉渲染与体验机会分析，不替代原始访谈/问卷执行、真实埋点采集、BPMN 工程流程图或最终 UI 视觉稿。

## 2. 灵活工作流（按资料完整度与复杂度动态适配）

1. **确认主体、目标与边界**：锁定旅程主体/角色、具体场景、用户目标与起止节点；资料极简时先提 2 到 3 个关键澄清问题，同时基于明示假设直接产出「假设版初稿」。参考 `references/journey-types.md`。
2. **梳理证据与标注级别**：从访谈、客服记录、评论或数据中提取原话与事实，给每项关键发现标明 `evidence`（实证）、`inference`（推断）或 `assumption`（假设）。参考 `references/evidence-and-assumptions.md`。
3. **拆解阶段、触点与痛点/断点**：按用户完成目标的真实顺序划分阶段，填充每阶段用户目标、核心行为、触点/渠道、关键时刻（MOT）、体验痛点与跨渠道断点（等待、重复操作、信息不一致、前后台脱节）。仅在有依据或明确标注假设时填充情绪值；涉及线下/跨渠道/B2B 交付时按需补充前台互动、后台支持与支持系统泳道。参考 `references/journey-mapping-methods.md`。
4. **推导并排序机会点（及 As-is / To-be 对照）**：将痛点转化为具体可执行的改进机会，结合影响范围、严重程度、证据强度与实施条件排序，并补充对应的体验指标或业务指标；若需理想流程设计，补充 To-be 目标变化与前后台协同动作。参考 `references/opportunity-prioritization.md`。
5. **生成结构化数据并实际渲染可视化图**：按 `schemas/journey-data.json` 组织结构化 JSON，调用 `scripts/render_journey_map.py` 渲染离线自包含 HTML（内嵌 SVG 情绪曲线与可导出 SVG）及可选 Markdown 源文件。
6. **渲染后质量自检与迭代**：执行脚本 `audit` 并检查生成成品（标题、主体与起止边界、证据图例、阶段列与情绪曲线对齐、长旅程分段浏览、无文本裁切或重叠、数据与图一致）。用户要求增删阶段、切换角色或补充证据时，更新 JSON 重新渲染即可稳定更新。

## 3. 确定性渲染与自检脚本

本包内置零外部依赖 Python 脚本 `scripts/render_journey_map.py`，输入结构详见 `schemas/journey-data.json`：

```bash
# 1. 审计结构化旅程数据（检查必填边界、证据标注、无依据情绪误填与长文本溢出风险）
python3 scripts/render_journey_map.py audit --input journey.json --output audit.json

# 2. 渲染可打开的离线 HTML 旅程图 + 独立 SVG（并可选导出 Markdown 源文件）
python3 scripts/render_journey_map.py render --input journey.json --html journey_map.html --svg journey_map.svg --md journey_map.md
```

## 4. 参考库、Schema 与模板

按任务实际需要查阅，无需机械全量加载：
- `schemas/journey-data.json`：标准旅程数据 JSON 结构与字段说明（调用渲染脚本前直接对照）。
- `references/journey-types.md`：数字产品任务、客户生命周期/服务、B2B 客户与员工旅程的粒度与多角色拆分。
- `references/evidence-and-assumptions.md`：实证/原话/数据/推断/假设四类标注与不编造情绪红线。
- `references/journey-mapping-methods.md`：阶段、触点、关键时刻、情绪曲线与服务蓝图前后台方法。
- `references/opportunity-prioritization.md`：痛点归因、机会点排序、As-is/To-be 对照与体验/业务指标。
- `templates/journey-map.html`：开箱即用的可视化旅程图成品样式参考。
- `templates/journey-map-table.md`、`templates/as-is-to-be.md`、`templates/service-blueprint.md`：纯文字或协同文档场景下的结构化模板。

## 5. 输出交付规范

- **默认交付**：真实可打开的 HTML（及可选独立 SVG）可视化旅程图 + 可编辑 `journey-data.json` 源文件 + 精炼的核心洞察摘要（关键断点、Top 优先机会点、待验证假设清单）。
- **按需扩展**：若用户要求 As-is/To-be 对照或前后台服务蓝图，在可视化图中直接开启对应泳道并辅以简明对照说明；若用户明确要求纯文字，才仅输出结构化 Markdown 表格。

### 交付前自检
- [ ] 是否实际渲染了可打开的 HTML/SVG 可视化图（除非用户明确只要纯文字），并保留了可修改 JSON 源文件？
- [ ] 旅程主体、目标与起止边界是否清晰？多角色是否已拆分？
- [ ] 是否区分了实证/原话、分析推断与假设？无情绪依据时是否已隐藏情绪曲线而非编造数值？
- [ ] 图中阶段顺序、文字排版、图例与情绪曲线是否对齐清晰，无重叠、无裁切且数据与分析一致？
- [ ] 改进机会是否与具体阶段痛点一一对应，并附带可跟踪的验证指标或待验证问题？

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。
