# AI 应用成本测算（ai-application-cost-calculator）

面向 AI 产品、Agent、RAG 知识库与多模态应用的可复算成本建模 Skill（编号 S014，分类：数据分析 / Data Analysis）。

## 核心特性

- **四桶分账**：一次性建设、固定月度、按量变动、可选人工运营，避免漏算与重复计费。
- **防假总额机制**：缺失关键单价或用量时显式标记 `incomplete_items`，绝不静默按 `0` 计算出虚假完整总额。
- **AI 特有计费全覆盖**：输入/输出 Token、缓存读/写差价、批处理折扣、失败重试放大、多模态异构单位（张/分钟/秒）、免费额度扣减、多币种汇率换算、API vs 本地 GPU 盈亏平衡。
- **双轨确定性工具**：
  - `scripts/cost_calculator.py`：纯标准库确定性计算引擎。
  - `scripts/export_cost_workbook.py`：导出公式可自动重算的 5-Sheet Excel 预算工作簿（依赖 `openpyxl`）。
  - `scripts/verify_cost_workbook.py`：在隔离临时副本中修改参数，调用已安装的 LibreOffice/Excel 兼容引擎重算，并与独立计算结果逐项比对。

## 工作簿验收边界

导出成功和公式文本检查不等同于 Excel 数值重算。修改参数后的自动重算，必须在已授权的 Excel 或 LibreOffice 环境中实际打开并复核；没有该环境时只报告公式结构和脚本独立计算结果，明确标记电子表格引擎重算未验证。Skill 不会自动联网、安装 Python 包或修改系统环境来补齐引擎。

## 许可

采用 MIT License，详见本包 `LICENSE`。
