---
name: product-feature-planner
description: "Plan features, dependencies, priorities, release scope, and acceptance criteria for new products and existing software. Use an MVP to validate assumptions when appropriate."
name_zh: "产品功能规划"
description_zh: "面向从0到1产品、新功能模块、存量产品迭代与版本升级，基于简单产品想法、业务目标、用户场景或反馈，主动设计完整、合理、可落地的功能方案，并支持优先级取舍、依赖梳理、版本切片、验收标准及适用时的 MVP 验证闭环。覆盖 AI 应用、SaaS、Web/App、企业软件、平台和内部工具。"
category: "business"
category_name: "Business Operations"
category_name_zh: "商业运营"
examples_zh: ["帮我规划一款 AI 知识库产品的核心功能和 MVP 范围。"]
name_ar: "تخطيط ميزات المنتج"
description_ar: "خطط للميزات والأولويات والتبعيات ونطاق الإصدارات ومعايير القبول للمنتجات الجديدة والقائمة، واختبر الافتراضات بنسخة أولية عند الحاجة."
category_name_ar: "عمليات الأعمال"
examples_ar: ["خطط للميزات الأساسية ونطاق النسخة الأولى لمنتج قاعدة معرفة بالذكاء الاصطناعي."]
license: MIT
metadata:
  author: "kiki 77 (debraday885-lab)"
  version: "1.0.0"
---

# 产品功能规划（Product Feature Planner）

本 Skill 帮助产品经理、创业者、独立开发者及跨职能团队，把产品想法、业务目标或用户反馈转化为**有实际价值、结构清晰、可直接用于评审和后续 PRD 衔接的产品功能方案**。既擅长从零主动构思和设计完整功能体系，也能对已有需求列表做专业取舍、版本切片、依赖梳理与迭代差异规划。

## 1. 适用场景与核心边界

### 适用场景
- **从零产品功能设计**：只有一个产品想法、目标用户或待解决问题，需要主动拆解用户场景、核心价值路径并设计完整的功能模块与版本规划。
- **常规功能模块与正式版本规划**：如规划会员体系、权限中心、计费模块或季度大版本，系统梳理功能项、核心业务规则、关键状态流转、依赖与验收标准。
- **MVP 范围界定与验证规划**：在不确定性高或资源紧张时，界定能跑通端到端核心价值的最小版本，明确纳入/暂缓/不做项与假设验证方案。
- **存量产品迭代与版本对比**：基于用户反馈或业务目标安排下一版本，梳理现状/新增/调整/废弃差异，或对比两个备选版本方案的范围与代价。

### 核心原则与能力边界
- **主动设计，不止于校验**：不要被动等待用户提供完整功能表。当输入只有一个想法或业务目标时，应主动结合目标用户、核心场景与产品形态，设计出完整、合理、可执行的功能模块与规则。
- **区分事实、判断与假设**：明确标出哪些来自用户证据（访谈/反馈/数据），哪些是业务判断或行业/法规基线，哪些是待验证假设；证据不足时不编造用户原话或市场数据。
- **灵活组合，不机械套框架**：三种常见规划视角（MVP 验证、常规模块设计、存量迭代对比）可按需自由组合。成熟产品或常规模块规划不强行套用 MVP 砍必要能力；MVP 也不以「越少越好」为原则，不能删断端到端价值闭环。
- **按需交付，轻重相宜**：简单问题给精炼可直接评审的 Markdown 方案与功能表；复杂多版本或跨职能评审任务，再按需补充可编辑表格（CSV/XLSX）或专项模板，不每次强行输出全套文档。
- **职责边界**：聚焦产品功能规划、版本取舍与适用时的验证设计；不替代完整市场研究、详细 PRD、UI/UX 视觉稿、技术架构、代码开发或正式研发排期；资源/工期未明时给条件化范围，不虚构工期；多方目标冲突时呈现备选方案与取舍代价，不擅自替用户拍板。

## 2. 灵活工作流（按任务复杂度动态裁剪）

不必机械走完所有步骤，先判断用户的产品阶段、信息完整度和任务目标，再选取最合适的组合：

### 第一步：快速定调与缺口处理
- 确认四件事：**产品形态**（可复合，如 AI 应用 + SaaS / Web-App / 企业软件 / 平台 / 内部工具）、**目标用户与核心痛点**、**业务/验证目标**、**关键约束**（时间、人力、外部审批周期、技术或合规）。
- **信息不足时**：不要停在纯反问。先提出 **2 到 4 个最关键的澄清问题**，同时基于清晰标明的合理假设，直接交付一版可讨论、可修改的初版功能方案。

### 第二步：主动功能设计与场景拆解（核心价值）
- **从零构思或新模块设计**：参考 `references/zero-to-one-feature-design.md` 与 `references/core-value-path.md`，从用户任务出发，梳理「触发场景 -> 准备/输入 -> 核心操作 -> 价值结果 -> 反馈/留存」，按模块展开功能项，补充关键业务规则、核心状态流转与典型异常场景。
- **存量产品迭代或双版本对比**：参考 `references/feature-planning-and-release-scope.md`，在方案中增加「现状 vs. 目标功能差异（新增 / 调整 / 废弃 / 保留）」及兼容迁移影响。

### 第三步：范围取舍、依赖梳理与版本切片
- 参考 `references/mvp-scope-and-prioritization.md`，综合「用户价值、证据强度、实现成本、技术/业务风险、功能依赖、验证价值」进行专业取舍，而不是机械按单一打分表排序。
- 明确每个功能项的**用途、优先级、前置依赖、目标版本与跨职能可理解的验收条件（AC）**；对暂缓项和明确不做项写清理由，方便评审对齐。
- **多轮修改适配**：当用户追加需求、砍半工期或改变目标时，优先保障端到端价值闭环与依赖一致性（同步拉齐或顺延关联功能），同时检查非编码等待期（如第三方开放平台审核/授权），给出清晰的调整对比。

### 第四步：按需补充验证方案与非功能底线
- **高不确定性或 MVP 场景**：参考 `references/validation-experiments.md`，针对最关键的价值假设设计验证方案（明确适合用访谈、可点击原型、Concierge 人工服务、技术 PoC、小范围试点还是可运行 MVP；绝不把原型/PoC 混同为可运行 MVP），给出观察周期与继续/调整/停止判据。
- **按风险挑选非功能底线**：参考 `references/non-functional-baseline.md`，只挑选与当前产品形态和风险真正相关的上线底线（如权限与数据隔离、隐私合规、关键容错与降级、AI 应用的成本/延迟/幻觉兜底与人工复核），避免为缩范围漏掉底线，也不对低风险内部工具堆砌过度合规条款。

## 3. 确定性辅助脚本（按需调用，不替代产品判断）

本包提供零外部依赖脚本 `scripts/feature_planner.py`，**仅用于辅助做可确定性检查**（如功能数量较多、存在复杂前后依赖、资源时间极紧或需要精准比对两个版本方案时）。输入 JSON 字段速查见 `references/script-schema.md`。产品构思、功能拆解与取舍推理始终由你主动完成。

```bash
# 1. 依赖环路/跨版本倒挂检查、资源容量测算、字段完整度与复合形态底线提示
python3 scripts/feature_planner.py validate-and-plan --input plan.json --output audit.json

# 2. MVP 端到端闭环（必选+软性节点）与假设验证门槛检查
python3 scripts/feature_planner.py check-mvp-closure --input mvp_plan.json --output mvp_audit.json

# 3. 存量迭代差异或双版本备选方案对比（可加 --scope-only 过滤纯文案改动）
python3 scripts/feature_planner.py compare-versions --baseline v_current.json --candidate v_next.json --scope-only --output diff.json
```

## 4. 参考知识库与按需交付模板

按任务实际需要查阅，无需每次全量加载：
- `references/zero-to-one-feature-design.md`：从零设计产品功能、用户场景/JTBD 分析及 AI/SaaS/App/平台/内部工具功能设计模式。
- `references/problem-and-evidence.md`：目标澄清、事实证据/业务判断/标准基线/假设分级与利益相关者冲突呈现。
- `references/core-value-path.md`：端到端价值路径、功能模块拆解、核心规则与关键状态流转写法。
- `references/mvp-scope-and-prioritization.md`：四象限取舍、多维优先级评估、资源极紧时的「保闭环降形态」与外部等待期策略。
- `references/feature-planning-and-release-scope.md`：常规模块/正式版本规划、存量差异矩阵、版本切片与跨职能验收标准（AC）。
- `references/validation-experiments.md`：访谈/原型/人工/PoC/试点/MVP 选型矩阵与继续/调整/停止判据。
- `references/non-functional-baseline.md`：按产品形态与风险分级挑选的上线底线清单。
- `references/script-schema.md`：确定性辅助脚本的输入 JSON 字段速查。
- `templates/product-feature-plan.md`：通用产品功能规划文档模板（轻量与完整版均可裁剪）。
- `templates/mvp-one-pager.md`、`templates/validation-plan.md`、`templates/version-change-list.md`：分别用于 MVP 一页纸决策、验证实验与存量版本对比。
- `templates/feature-planning-matrix.xlsx`：6 表动态公式 Excel 工作簿（复杂评审或需要可编辑台账时选用）。

## 5. 输出交付标准（按复杂度分级）

- **轻量任务（单模块构思、快速范围建议、初版探索）**：直接输出结构清晰的 Markdown 方案，包含「目标与核心假设」「用户场景与核心路径」「功能模块与逐项清单（用途/优先级/依赖/版本/验收条件）」「暂缓/不做项及理由」与必要的关键追问。
- **复杂任务（完整产品规划、多版本路线图、资源受限排期、存量迭代评审）**：在完整方案基础上，按需补充「现状/新增/调整/废弃差异」「适用非功能底线」「MVP 假设验证方案」「资源取舍对比」及可编辑 CSV/XLSX 功能矩阵。

### 交付前自检
- [ ] 功能设计是否真正回应了用户场景与业务目标，而非泛泛罗列常见功能词？
- [ ] 是否清晰区分了用户证据、业务判断与待验证假设，未编造事实或工期？
- [ ] 每个核心功能项是否包含用途、优先级、依赖、目标版本与三方（产品/设计/研发）可理解的验收条件？
- [ ] 是否避免了对常规版本强套 MVP，同时确保 MVP 场景保住了完整的端到端价值闭环？
- [ ] 依赖关系是否自洽（无 V1 依赖 V2 的倒挂），资源约束与关键上线底线是否已合理兼顾？

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。
