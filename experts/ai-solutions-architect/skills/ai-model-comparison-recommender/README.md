# AI Model Comparison & Recommender (`ai-model-comparison-recommender`)

面向个人用户、创作者、开发者、产品团队与企业的通用 AI 模型对比与选型推荐 Skill。

## 适用场景

- **个人日常与创作者选型**：中文商业文案、办公写作、代码辅助、学术研究、图像/视频/音频生成，以及个人订阅套餐与 API 按量计费的适用性及盈亏平衡对比。
- **工程与 API 选型**：复杂 Agent 工具调用、中文长文档问答与 RAG、结构化输出、多模态理解、语音转写/合成、Embedding 与重排序。
- **本地/端侧开源部署与企业采购**：开源权重筛选、显存与硬件匹配、商用许可证（Apache 2.0 / MIT / 商用受限协议）核对、数据隐私与区域合规评估、多模型主备路由设计。

## 典型调用示例

- “我要做一个支持复杂工具调用的 Agent，帮我选模型并说明取舍。”
- “比较几款适合中文长文档问答的模型，兼顾效果和 API 成本。”
- “我们的图片理解任务要部署在本地单张 24GB 显卡上，帮我筛选可商用的开源视觉模型。”
- “为代码生成、语音转写和文本总结分别选择合适模型，设计主备组合。”
- “哪个模型更适合写中文商业文案？顺便对比个人订阅和 API 调用的费用与适用情况。”

## 目录说明

- `SKILL.md`：核心工作流、双模式适配、四级证据规范、硬约束门控与按需交付规则。
- `schemas/selection-data.json`：结构化选型数据规范。
- `scripts/model_selection_engine.py`：确定性审计（`audit`）、硬约束过滤/加权评分/成本与敏感性测算（`score`）、动态公式 Excel 导出（`export-xlsx`）与评测/决策文档导出（`export-md`）。
- `references/`：模型任务分类、评估维度、动态来源核对、任务级评测设计与成本部署口径参考库。
- `templates/`：公式版 Excel 选型矩阵、评测方案与选型决策记录（ADR）模板。
- `tests/`：多场景测试夹具与回归测试集。

## 命令行快速用法

```bash
# 1. 审计选型数据的证据分级、核对日期、硬约束与口径一致性
python3 scripts/model_selection_engine.py audit --input selection-data.json

# 2. 执行硬约束过滤、加权排序、选型级成本与敏感性翻转测算
python3 scripts/model_selection_engine.py score --input selection-data.json --output score-report.json

# 3. 导出 5 Sheet 动态公式 Excel 决策工作簿
python3 scripts/model_selection_engine.py export-xlsx --input selection-data.json --output model-selection-matrix.xlsx

# 4. 按需导出任务级评测方案与选型决策记录
python3 scripts/model_selection_engine.py export-md --input selection-data.json --eval-plan evaluation-plan.md --adr decision-record.md
```

## 许可

采用 MIT License，详见本目录 `LICENSE`。
