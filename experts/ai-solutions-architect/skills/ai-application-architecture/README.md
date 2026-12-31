# AI Application Architecture Design (`ai-application-architecture`)

面向开发者、技术负责人、产品经理与 AI 解决方案架构师的通用 AI 应用技术架构设计 Skill。

## 核心能力

- **多种工作模式**：支持从零新建（greenfield）、存量系统 AI 改造（brownfield）、现有架构评审优化（review），以及局部模块设计与多轮增量调整。
- **10 类可组合 AI 应用场景识别**：AI 对话、内容创作、知识库/RAG、工作流、Agent、多 Agent 协作、多模态、实时语音/流式、企业集成、本地桌面/离线应用。
- **实用技术选型与可行性判断**：结合团队能力、现有技术栈、复用组件、第三方限制与主要成本来源，给出推荐方案、备选方案与 PoC 验证项。
- **AI 质量评估与安全可靠性**：覆盖系统运行、模型输出、任务完成、用户体验与成本效率 5 层评估；在可信认证与资源访问层强制鉴权，按风险分级设计超时、重试、降级、幂等、人工确认与可观测性。
- **按需交付**：轻量任务直接给精简结论与 Mermaid 图；复杂项目按需产出完整架构设计书、评审报告、ADR、实施路线图及结构化一致性校验。

## 典型调用示例

- “帮我设计一个 AI 会议纪要工具的技术架构。”
- “帮我设计一个支持部门权限隔离的企业 AI 知识库。”
- “我想在现有 CRM 系统中加入 AI 销售分析功能，帮我设计技术方案。”
- “帮我检查这份 AI 应用架构方案是否合理，有哪些地方需要优化。”
- “帮我设计 AI 应用中耗时较长的任务执行和进度反馈机制。”
- “将原有云端模型方案调整为本地模型部署，其他功能保持不变。”

## 辅助脚本用法（可选）

```bash
# 校验结构化架构规范的引用一致性、存量改造字段与跨信任边界静态提示
python3 scripts/validate_architecture.py validate --input arch-spec.json

# 导出语法安全的 Mermaid 源文件（system-context / component-diagram / sequence-*）
python3 scripts/validate_architecture.py export-mermaid --input arch-spec.json --out-dir ./diagrams

# 导出基础 Markdown 架构文档草稿
python3 scripts/validate_architecture.py export-md --input arch-spec.json --output ./architecture-design.md
```

## 许可

采用 MIT License，详见本目录 `LICENSE`。
