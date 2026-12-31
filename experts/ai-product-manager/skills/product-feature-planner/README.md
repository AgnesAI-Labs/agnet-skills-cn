# 产品功能规划 / Product Feature Planner

面向从 0 到 1 产品、新功能模块、存量产品迭代与版本升级，基于简单产品想法、业务目标、用户场景或反馈，主动设计完整、合理、可落地的功能方案，并支持优先级取舍、依赖梳理、版本切片、验收标准及适用时的 MVP 验证闭环。

Design complete, actionable product feature plans from scratch or from existing feedback across 0-to-1 MVPs, standard feature modules, and existing-product iterations—covering user scenarios, end-to-end value paths, module/feature specs, dependencies, release slicing, acceptance criteria, and optional deterministic checks.

## 核心功能与适用场景 / Features & Use Cases

- **从零主动功能设计**：仅提供一个产品想法或待解决问题，即可主动梳理目标用户、核心场景、端到端价值路径、功能模块、业务规则、关键状态流转与版本路线图。
- **三种规划视角灵活组合**：自然融合 MVP 最小价值验证、常规模块完整规划与存量产品迭代差异（新增/调整/废弃），成熟产品不强套 MVP，MVP 也不为求少砍断价值闭环。
- **透明的依据与取舍逻辑**：清晰区分用户证据、业务判断与待验证假设；综合价值、证据、成本、风险、依赖与验证价值做取舍，不机械套用单一打分公式。
- **按需交付与确定性辅助**：轻量任务直接交付精炼可评审方案，复杂任务按需生成可编辑 Excel/CSV 矩阵；内置 `scripts/feature_planner.py` 辅助做依赖环路/倒挂、资源容量、MVP 闭环与双版本差异的确定性检查。
- **跨形态产品覆盖**：内置 AI 应用、SaaS、Web/App、企业平台与内部工具的设计模式与按风险分级的非功能上线底线。

## 典型调用示例 / Example Prompts

- “我有一个面向跨境小微卖家的 AI 选品想法，帮我从零规划第一版功能方案。”
- “给现有 SaaS 项目规划一套企业级会员与权益功能模块。”
- “根据这些用户反馈和需求列表，筛选 MVP 范围并说明哪些先不做。”
- “团队只有两名开发、一个月时间，帮我规划能验证核心价值的版本。”
- “对比这两个备选版本方案的功能范围、工作量与风险。”

## 输入、输出与能力限制 / Inputs, Outputs & Limitations

- **最小输入**：一个产品想法、已有功能/反馈或待解决的问题；资料不足时基于明示假设出初版并附少量关键追问。
- **推荐补充**：目标用户、业务目标、用户访谈/反馈、现有产品能力、团队人数与时间约束、技术依赖及合规要求。
- **输出交付物**：按复杂度按需交付功能规划方案（目标与场景、功能模块与逐项清单、核心规则与状态、优先级/依赖/版本/验收条件、纳入与暂缓理由、路线图），复杂场景可附存量差异表、MVP 验证计划与动态公式 Excel 工作簿。
- **能力边界**：聚焦产品功能规划、版本取舍与验证设计，不替代完整市场研究、详细 PRD、UI/UX 视觉稿、技术架构、代码开发或正式研发排期；不编造用户数据或研发工期。

## 仓库与许可 / Repository & License

- **GitHub Repository**：`https://github.com/debraday885-lab/product-feature-planner`（待发布占位）
- **License**：本项目采用 [MIT License](./LICENSE)，`Copyright (c) 2026 kiki 77 (debraday885-lab)`。
