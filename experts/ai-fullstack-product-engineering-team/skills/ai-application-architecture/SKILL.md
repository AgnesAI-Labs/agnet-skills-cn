---
name: ai-application-architecture
description: "Design or review AI application architecture, component boundaries, data flow, technology choices, evaluation, security, deployment, and implementation. Cover chat, retrieval, agents, workflows, and multimodal systems."
name_zh: "AI应用技术架构设计"
description_zh: "根据业务需求与实际技术条件，设计 AI 应用的系统架构、技术选型、组件边界、数据流、AI 质量评估、安全可靠性、部署方式与实施路径。支持从零新建、存量系统 AI 改造、现有架构评审优化、局部模块架构设计及多轮增量调整；覆盖对话、内容创作、知识库、工作流、Agent、多 Agent、多模态、实时语音、企业私有化与本地桌面等可组合场景，按需交付 Markdown 方案、Mermaid 图与可选结构化校验。"
category: "development"
category_name: "Developer Tools"
category_name_zh: "开发工具"
examples_zh: ["帮我设计一个 AI 客服系统的技术架构。"]
name_ar: "هندسة تطبيقات الذكاء الاصطناعي"
description_ar: "صمّم أو راجع بنية تطبيقات الذكاء الاصطناعي وحدود المكونات وتدفق البيانات وخيارات التقنية والتقييم والأمان والنشر، بما يشمل المحادثة والاسترجاع والوكلاء."
category_name_ar: "أدوات المطوّرين"
examples_ar: ["صمّم البنية التقنية لنظام خدمة عملاء يعمل بالذكاء الاصطناعي."]
license: MIT
metadata:
  author: "kiki 77 (debraday885-lab)"
  version: "1.0.1"
---

# AI应用技术架构设计（AI Application Architecture Design）

本 Skill 帮助开发者、技术负责人、产品经理与架构师将业务目标或现有系统需求，转化为**有依据、不过度设计、可直接用于研发拆解实施**的 AI 应用技术架构方案。

## 1. 适用场景与分工边界

- **工作模式（自动识别，无需用户手动指定）**：
  - **从零设计（greenfield）**：从产品想法或需求文档出发设计整体架构与实施路线。
  - **存量改造（brownfield）**：在现有业务系统中增加 AI 能力，明确**保留 / 改造 / 新增 / 弃用**与平滑迁移路径。
  - **架构评审（review）**：诊断现有 AI 架构的瓶颈、安全隐患、过度设计与可靠性缺陷，输出分优先级改造建议。
  - **局部设计与多轮调整（partial / incremental）**：用户仅询问某一模块（如长任务异步反馈机制）或调整单一条件（如“云端模型改为本地部署，其余不变”）时，精准聚焦变更面与影响范围，**禁止强行重做整套无关架构**。
- **与其他专项 Skill 的分工（可独立完成，也可协同复用）**：
  - 本 Skill 负责整体架构统筹、应用类型与模式判断、技术栈选型、组件与数据流、AI 质量评估机制与部署演进。
  - 若已有模型对比推荐、Agent 运行时深挖、知识库搭建细则、API 详设、精确成本测算或产品功能规划结论，直接继承并保持一致；未安装或未提供时，本 Skill 独立给出完整整体级方案，不阻塞执行。
- **能力边界与诚实原则**：
  - 区分**设计方案、代码实现与真实环境验证**；没有部署、压测或线上监控证据时，不得声称已验证容量、延迟或可用性指标。
  - 本 Skill 不自动开通云资源、配置真实密钥、修改生产系统或替代正式渗透测试与合规审查。

## 2. 弹性参考工作流（按项目规模裁剪）

以下步骤为参考方法，简单项目或局部问题直接裁剪执行，不必机械逐项填表：

1. **理解需求与现状**：先识别可组合的 **AI 应用类型**（参考 `references/application-types.md`），梳理业务目标、核心用例、现有技术栈、非功能约束及明示假设（写清“若假设不成立影响哪一部分”）。
2. **判断技术可行性与成本风险**：按需参考 `references/feasibility-and-cost.md`，核查团队能力、可复用组件、API/数据/权限/环境就绪度、第三方限制、主要成本驱动项及需先做 PoC 验证的关键假设。
3. **架构模式与技术选型**：
   - 先决定应用类型特征，再选择任务执行方式（直接调用 / 确定性 Workflow / 单 Agent / 多 Agent / 混合，参考 `references/architecture-patterns.md`），优先选择满足需求的最简方案。
   - 按需参考 `references/technology-selection.md`，给出开发方式（低代码/平台/框架/自研）、前后端与数据库、模型接入/网关、存储与检索、异步任务及部署形态的推荐、备选及选型理由，不绑定单一厂商或固定技术栈。
4. **系统组件、数据流与接口契约**：
   - 使用灵活的参考检查框架（参考 `references/system-components-and-boundaries.md`）按需合并、增删或省略模块（交互与业务、AI 任务执行与模型接入、数据与知识记忆、工具与副作用、基础设施与部署，外加横切能力）。
   - 存量系统改造按 `references/existing-system-integration.md` 明确兼容策略、接口集成与灰度回滚。
   - 关键链路与接口契约参考 `references/data-flows-and-contracts.md`，同步、流式与异步边界清楚，根据关键任务数量与风险等级决定推演几条链路（包含必要的异常/异步路径）。
5. **专项设计（按场景与风险启用）**：
   - **AI 质量与效果评估**（`references/ai-quality-and-evaluation.md`）：区分系统运行、模型输出、任务完成、用户体验与成本效率 5 个评估层面，设计结构化校验、RAG/工具正确性检查、回归测试、用户反馈闭环、低质降级与版本回滚。
   - **安全与信任边界**（`references/security-and-trust-boundaries.md`）：由可信认证体系确立身份，在实际资源访问与执行层强制校验权限；按敏感度与风险等级设计隔离、密钥管理、提示注入防护与工具控制。
   - **可靠性与故障处理**（`references/reliability-and-failure-modes.md`）：按风险相称原则设计超时预算、限流、重试、幂等、熔断降级、人工介入（HITL）、断点恢复与全链路追踪。
6. **部署、实施路线与演进条件**：按 `references/deployment-and-evolution.md` 匹配部署环境与阶段拆分（P1 最小闭环 -> P2 稳健运行 -> P3 规模演进），明确开发依赖、各阶段验收出口与基于实际表现的演进触发条件。
7. **架构复核与按需交付**：检查是否回应原始需求、决策是否有依据、图文是否一致；按项目复杂度裁剪交付物。

## 3. 按需读取参考库（避免一次全量加载）

仅在当前任务相关时读取对应文件：
- `references/application-types.md`：识别 10 类可组合 AI 应用场景及架构重点
- `references/architecture-patterns.md`：评估直接调用/Workflow/Agent/多Agent/混合模式
- `references/technology-selection.md`：开发方式、技术栈、数据存储、异步与部署选型
- `references/system-components-and-boundaries.md`：灵活参考框架、模块边界与信任边界
- `references/data-flows-and-contracts.md`：数据流、关键时序、接口契约与数据生命周期
- `references/ai-quality-and-evaluation.md`：5 层 AI 质量评估、回归、反馈与版本回滚
- `references/security-and-trust-boundaries.md`：身份权限、多租户、提示注入与工具安全
- `references/reliability-and-failure-modes.md`：故障推演、超时重试降级与可观测性
- `references/feasibility-and-cost.md`：可行性核查、主要成本来源与 PoC 验证清单
- `references/existing-system-integration.md`：存量系统保留/改造/新增/弃用与灰度回滚
- `references/deployment-and-evolution.md`：云/本地/私有化部署、环境隔离与演进触发条件

## 4. 交付物与确定性校验工具

- **轻量任务 / 局部设计 / 多轮调整**：直接在对话中交付清晰结论、核心取舍与必要的 Mermaid 图（或精简 Markdown），不强行套用完整模板或生成多份文件。
- **标准 / 复杂工程 / 架构评审**：按需选用 `templates/` 下的 Markdown 模板（`architecture-design.md`、`architecture-review.md`、`architecture-decision-record.md`、`implementation-roadmap.md`）与包含 Mermaid 代码块的 Markdown 模板（`system-context.md`、`component-diagram.md`、`sequence-diagram.md`）。
- **确定性辅助校验（可选，复杂项目推荐）**：
  - 整理符合 `schemas/architecture-spec.schema.json` 的 JSON 后，可运行：
    - `python3 scripts/validate_architecture.py validate --input arch-spec.json`（检查组件/区域/契约/时序引用闭合、重复 ID、存量改造字段覆盖与跨信任边界静态提示）
    - `python3 scripts/validate_architecture.py export-mermaid --input arch-spec.json --out-dir ./diagrams`（导出语法安全、引号转义的 `.mmd` 源文件）
    - `python3 scripts/validate_architecture.py export-md --input arch-spec.json --output ./architecture-design.md`（导出基础结构化设计文档草稿）
  - **重要边界**：脚本校验通过只能说明结构引用与部分静态规则无冲突，**不代表整体架构正确、安全或已可落地**，最终质量仍须由架构师/Agent 复核。

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。
