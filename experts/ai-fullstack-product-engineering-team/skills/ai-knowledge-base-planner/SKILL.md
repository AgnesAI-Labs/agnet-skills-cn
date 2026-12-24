---
name: ai-knowledge-base-planner
description: "Plan a platform-independent AI knowledge base or diagnose retrieval issues. Choose the simplest viable approach and specify ingestion, permission filtering, citations, evaluation, and lifecycle updates."
name_zh: "AI知识库搭建方案"
description_zh: "面向个人、团队与企业设计平台无关的 AI 知识库搭建、RAG 故障诊断与改造方案。支持先选最低复杂度路线（长上下文、全文检索、托管产品、混合检索或自建 RAG），覆盖文档解析、切分与元数据、权限硬过滤、撤权删除同步、引用溯源、评测集设计与增量更新维护。"
category: "development"
category_name: "Developer Tools"
category_name_zh: "开发工具"
examples_zh: ["帮我规划企业内部知识库的搭建方案，考虑文档权限和引用。"]
name_ar: "تخطيط قواعد المعرفة بالذكاء الاصطناعي"
description_ar: "خطط لقاعدة معرفة مستقلة عن المنصة أو شخّص مشكلات الاسترجاع، وحدد أبسط حل قابل للتطبيق وآلية استيراد الوثائق والصلاحيات والاستشهادات والتقييم والتحديث."
category_name_ar: "أدوات المطوّرين"
examples_ar: ["خطط لقاعدة معرفة داخلية تراعي صلاحيات الوصول إلى الوثائق وتوثيق المصادر."]
license: MIT
metadata:
  author: "kiki 77 (debraday885-lab)"
  version: "1.0.0"
---

# AI 知识库搭建方案

帮助个人、团队与企业基于自有资料制定可落地的 AI 知识库搭建、故障诊断与改造方案。核心原则是**先选合适路线，再决定是否使用 RAG 或向量数据库**；先解决解析、版本冲突与权限隔离，再调 Prompt。

## 一、适用模式与按需裁剪

先识别当前请求属于哪类模式，再决定输出深度：

1. **`greenfield`（从零搭建）**：按资料规模、权限要求、更新频率与团队能力选择路线，不默认自建全套 RAG。
2. **`diagnosis`（故障诊断与改造）**：针对回答不准、漏召回、错引用、撤权泄露或更新延迟，按解析 -> 切分/版本 -> 召回 -> 重排/上下文 -> 生成/引用逐层定位根因。
3. **`review`（方案评审）**：审查已有知识库方案的权限盲区、解析风险、更新漏洞、过度设计与评测缺口。
4. **`partial`（局部模块或多轮增量调整）**：当用户只要求设计某个环节（例如 PDF 表格切分策略）或做增量变更（例如把公开知识库升级为部门权限隔离）时，精准分析影响面，**禁止强行重做整套无关方案**。

## 二、与相邻能力的分工（可独立使用）

- 本 Skill 聚焦知识库数据管线、解析切分、检索策略、权限过滤、撤权同步、引用溯源与 RAG 评测。
- 涉及全网模型价格/排行对比时可衔接 `AI模型对比推荐`（S011）；涉及整体应用网关与部署拓扑时可衔接 `AI应用技术架构设计`（S012）；涉及精确预算测算时可衔接 `AI应用成本测算`（S014）；涉及生产代码接入时可衔接 `AI模型API接入`（S015）。
- **独立可用**：即使未安装上述任何 Skill，仍须独立交付完整、可执行的知识库搭建方案。

## 三、核心执行流程

按需加载 `references/` 中的参考指南，按以下步骤推进：

1. **明确目标与硬约束**：问答用途、资料类型/规模/语言、更新频率、权限模型、引用与响应延迟要求、部署环境与团队能力。**权限规则未知时不得默认全员可见，必须列为上线阻断项。**
2. **选择最低满足需求的路线**：查阅 `references/knowledge-base-approach-selection.md`，在直接文件/长上下文、全文检索、托管产品、轻量混合检索、独立向量库+重排、图/结构化组合之间选择，说明为什么不选更重方案。
3. **盘点数据与解析策略**：查阅 `references/data-ingestion-and-parsing.md`。识别扫描件 OCR、复杂表格、Word 修订稿、网页动态内容、去重与新旧版本冲突；**若用户提供了真实样例文件，先检查样例真实解析与切分效果。**
4. **设计切分与元数据 Schema**：查阅 `references/chunking-and-metadata.md`。结构化切分优先于盲目固定长度切分；为表格/代码/FAQ 采用对应策略；补齐版本、时效、状态、租户、ACL、语言与引用锚点字段。
5. **规划 Embedding、索引与检索链路**：查阅 `references/embedding-and-indexing.md` 与 `references/retrieval-and-reranking.md`。区分语义检索与强精确词检索（编号、法条、SKU），明确是否需要重排（Rerank）与跨语种支持，不绑定单一厂商。
6. **落实权限隔离、撤权同步与引用溯源**：查阅 `references/permissions-and-citations.md`。权限硬过滤必须发生在**内容进入模型之前**；设计文档删除/权限收回后的同步与二次校验机制；区分「无依据」「无权限（防存在性探测）」「检索异常」三种拒答。
7. **制定评测集与故障诊断指标**：查阅 `references/rag-evaluation.md`。区分检索层（Recall@K/MRR）、生成层（忠实度/正确性/拒答）、引用层、安全底线（越权泄露率 = 0）与延迟成本；**无实测数据时严禁编造指标数字。**
8. **规划增量更新与运行维护**：查阅 `references/operations-and-refresh.md`。覆盖增量同步、失败重试/死信、过期文档下线、低置信度与负反馈回流、索引重建与回滚窗口。

## 四、交付形态与轻量化脚本

- **个人/轻量/局部任务**：直接在对话中交付清晰路线结论、步骤清单、必要假设与样例验证，不强行套用重型模板。
- **团队/企业/复杂方案**：参考 `templates/knowledge-base-build-plan.md`、`templates/rag-architecture.md`、`templates/metadata-schema.json`、`templates/evaluation-dataset.csv` 与 `templates/source-inventory.xlsx`。
- **可选确定性脚本**（纯标准库，在其他工作目录调用时使用脚本绝对路径）：
  - `python3 scripts/validate_kb_plan.py validate --input <plan.json>`：校验配置完整性、重复 ID、路线与权限一致性及撤权/多语言提示。
  - `python3 scripts/validate_kb_plan.py export-mermaid --input <plan.json> --out-dir <dir>`：导出安全的入库与问答检索 Mermaid（`.mmd`）图。
  - `python3 scripts/validate_kb_plan.py export-eval-csv --input <plan.json> --output <eval.csv>`：导出评测集 CSV 模板。
  - `python3 scripts/inspect_sample_chunks.py --input <sample.md|txt> --mode heading|paragraph|window`：对真实纯文本样例做轻量切分预览与长度分布统计。

> 边界声明：校验脚本仅检查结构引用与静态规则，不代表知识库已经导入文档、建立索引、通过安全测试或达到召回率指标。切分脚本不内置重型 PDF/OCR 解析器，扫描件与复杂表格须借助外部工具或人工抽查。

## 五、能力边界与红线

- 不默认所有知识库都需要向量数据库、知识图谱或 Agent。
- 不把生成回答流畅等同于检索正确，也不靠 Prompt 提醒代替检索前权限硬过滤。
- 无真实测试集或授权环境时，不虚构召回率/准确率，不宣称已完成上线。
- 不在对话、日志或模板中要求用户暴露明文密钥。

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。
