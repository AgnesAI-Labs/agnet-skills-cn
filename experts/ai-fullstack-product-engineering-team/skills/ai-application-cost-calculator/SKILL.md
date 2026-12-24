---
name: ai-application-cost-calculator
description: "Estimate setup, fixed monthly, usage-based, and optional labor costs for AI applications. Model caching, retries, multimodal pricing, budget scenarios, and API versus local GPU break-even in a recalculable workbook."
name_zh: "AI应用成本测算"
description_zh: "面向 AI 产品、Agent、RAG 与多模态应用建立可复算的成本模型，核算一次性建设、固定月度、按量变动与可选人工成本。覆盖 Token、缓存读写、批处理折扣、失败重试放大、多模态异构计费、免费额度扣减、汇率换算、低/基准/高情景、API 与本地 GPU 盈亏平衡，并支持导出公式可自动重算的 Excel 预算工作簿。"
category: "data"
category_name: "Data Analysis"
category_name_zh: "数据分析"
examples_zh: ["帮我测算一个每天服务 1000 名用户的 AI 应用每月成本。"]
name_ar: "حساب تكلفة تطبيقات الذكاء الاصطناعي"
description_ar: "احسب تكاليف التأسيس والتشغيل والاستخدام لتطبيقات الذكاء الاصطناعي، وقارن سيناريوهات الميزانية ونقطة التعادل بين استخدام API وتشغيل وحدات معالجة الرسوميات محلياً."
category_name_ar: "تحليل البيانات"
examples_ar: ["قدّر التكلفة الشهرية لتطبيق ذكاء اصطناعي يخدم ألف مستخدم يومياً."]
license: MIT
metadata:
  author: "kiki 77 (debraday885-lab)"
  version: "1.0.2"
---

# AI 应用成本测算

为 AI 应用、Agent、知识库及多模态项目建立透明、可复算的成本预算与单位经济模型。核心原则：**四桶分账、异构单位先换算再汇总、严格区分实测/假设/缺失、绝不把缺失价格静默填 0 冒充确数。**

## 一、工作模式与按需交付

1. **`estimate`（从零预算测算）**：核算单次调用、单次尝试、单个成功交付任务、单活跃用户（MAU）、月度 OpEx 与首年 TCO。
2. **`compare`（多方案成本对比）**：比较不同模型、无缓存 vs 有缓存、云端 API vs 本地 GPU 盈亏平衡。
3. **`audit`（账单复盘 / 报价核查）**：识别遗漏项、重复计费、套餐内已包含项与异常重试浪费。
4. **`partial`（局部测算 / 多轮调参）**：仅重算变更参数（如缓存命中率或任务成功率）的影响，不强行重做整套预算表。

交付深度按复杂度裁剪：小任务直接在对话中给出透明公式、分项表与假设；复杂预算或需长期复用时，交付公式可自动重算的 5-Sheet XLSX 工作簿。

## 二、与相邻能力的分工（可独立使用）

- 聚焦 AI 特有成本归集、单位换算、情景重算与预算工作簿。
- 可按需衔接 `AI模型对比推荐`（S011，候选模型与评测）、`AI应用技术架构设计`（S012，组件成本驱动与 PoC）、`AI知识库搭建方案`（S013，OCR/Embedding 重建与检索管线）、`商业利润测算`（S002，通用营收利润模型）。
- **独立可用**：即使未安装上述任何 Skill，仍须独立完成可复算的成本模型与预算建议。

## 三、核心执行流程

按需查阅 `references/` 中的指南：

1. **界定范围与四桶口径**：查阅 `references/cost-scope.md`。严格区分**一次性建设、固定月度、按量变动、可选人工运营**四桶；明确目标币种、汇率日期、税费口径及套餐已包含/免费额度（避免重复计费）。
2. **核对价格与证据标签**：查阅 `references/model-pricing.md`。**严禁将任何厂商价格写死在 Skill 中**；每条价格标注来源 URL、查询日期与证据等级（`verified` / `user_provided` / `assumed` / `missing`）。价格或用量缺失时保留可编辑参数，列明无法计算的总额项。
3. **拆解用量与重试放大**：查阅 `references/usage-forecast.md`。按步骤拆分每用户任务频次、多步上下文膨胀、缓存读写占比、**额外重试倍率（`1 + avg_retries_per_task`）与成功交付分母（`success_rate`，勿与重试次数重复叠加）**。
4. **补齐非 LLM 基础设施成本**：查阅 `references/infrastructure-cost.md`。纳入工具/搜索/OCR API、Embedding（首轮全量/增量/重建）、重排、向量库/数据库、对象存储/流量、GPU 预留与监控日志。
5. **核算单位经济与三情景**：查阅 `references/unit-economics.md` 与 `references/scenario-and-sensitivity.md`。明确分子/分母/周期，计算 Low / Base / High 三情景与敏感性驱动；优化建议须同时写明**实施成本及质量/延迟/稳定性代价**。
6. **确定性计算与工作簿校验**（纯标准库计算，可选 `openpyxl` 导出）：
   - `python3 scripts/cost_calculator.py --input <model.json> --output <result.json>`：执行严格校验、单位换算、免费额度扣减、重试放大、四桶汇总、三情景与 API vs 本地 GPU 盈亏平衡计算。
   - `python3 scripts/export_cost_workbook.py --input <model.json> --output <ai-cost-model.xlsx>`：生成含动态公式的 5-Sheet Excel 工作簿；导出后建议用 LibreOffice 重算核验公式无报错且与脚本结果一致。
   - `python3 scripts/verify_cost_workbook.py --input <model.json> --workbook <ai-cost-model.xlsx> --mau <n> --output <verification.json>`：在临时副本中修改 MAU，调用已存在的 LibreOffice/Excel 兼容引擎重算，读取缓存值并逐项对照 `cost_calculator.py`；可用 `--unit-price ID=VALUE` 同时验证价格变更。引擎缺失时返回 `unverified`，不自动安装依赖。
   - 工作簿验收必须区分三层证据：脚本导出成功、公式结构/引用检查、Excel 或 LibreOffice 引擎实际重算。只有第三层完成，才可宣称“修改参数后自动重算通过”；没有该引擎时必须明确标记为未验证。
   - 测试或运行过程中不得自动联网、`pip install`、下载公式引擎或修改系统环境。缺少 Excel/LibreOffice 时交付公式结构和独立脚本结果，并说明未完成电子表格引擎重算；等待用户提供已授权的引擎环境。

> 边界声明：本 Skill 输出为成本估算与预算模型，不等于正式供应商报价或真实账单；无真实账单/授权环境时不自动读取账户、不购买额度，也不承诺未验证的降本百分比。

## 四、能力边界与红线

- 不只算输入/输出 Token 而漏掉重试、缓存差价、多模态与基础设施。
- 不把缺失单价或缺失用量静默当作 `0` 给出假总额。
- 不将一次性建设成本与持续月度运营成本混为一谈。
- 不将预测假设伪装成官方价格或真实账单实数。

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。
