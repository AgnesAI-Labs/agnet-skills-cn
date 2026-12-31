# AI 知识库搭建方案（ai-knowledge-base-planner）

面向个人、团队与企业的平台无关 AI 知识库搭建、RAG 故障诊断与改造方案 Skill（编号 S013，分类：开发工具 / Developer Tools）。

## 核心特性

- **先选路线再谈 RAG**：提供从长上下文直塞、全文检索、托管知识库、轻量混合检索到专业向量库+重排及图/结构化组合的 6 档决策梯队。
- **全链路工程实操**：覆盖文档解析与版本冲突治理、结构化与父子块切分、元数据 Schema、权限硬过滤、撤权删除同步、引用溯源、评测集设计与运维更新。
- **4 种工作模式**：支持从零搭建（`greenfield`）、故障诊断（`diagnosis`）、方案评审（`review`）及局部/多轮增量调整（`partial`）。
- **轻量纯标准库脚本**：
  - `scripts/validate_kb_plan.py`：结构/权限/撤权规则校验、安全 Mermaid 导出、评测集 CSV 导出。
  - `scripts/inspect_sample_chunks.py`：对真实 `.txt`/`.md` 文本样例做切分预览与长度分布统计。

## 目录结构

- `SKILL.md`：Skill 主工作流与红线规范
- `references/`：8 份平台无关方法论参考
- `templates/`：搭建方案、精简架构、元数据 Schema、评测集 CSV、资料盘点表 XLSX
- `schemas/kb-plan.schema.json`：方案 JSON 参考结构
- `scripts/`：确定性校验与样例切分工具
- `tests/`：单元测试与示例夹具

## 许可

采用 MIT License，详见本包 `LICENSE`。
