# 经营诊断（business-diagnosis）

- 中文名称：经营诊断
- 英文名称：Business Diagnosis
- 版本：0.1.4
- 分类：商业运营 / Business Operations
- 适用对象：企业经营者、创业者、业务/运营/增长负责人、商业分析师和独立顾问
- 定位：跨业务模式的经营表现诊断、瓶颈定位、增长机会识别和行动建议

## 目录

- `SKILL.md`：主指令、触发条件、诊断流程、工具协作、能力边界和质量检查。
- `references/business-model-metric-map.md`：不同商业模式的指标选择。
- `references/metric-dictionary.md`：指标定义、公式、分母和统计口径。
- `references/diagnostic-methods.md`：数据检查、趋势、结构、漏斗、留存和诊断推理。
- `references/action-prioritization.md`：问题排序、行动设计和验证闭环。
- `templates/diagnosis-report.md`：可按任务复杂度删减的诊断报告模板。
- `agents/openai.yaml`：展示名称、短描述和默认调用提示。

## 安装

将 `business-diagnosis` 整个目录作为 Skill 导入支持目录型 Skill 的宿主。若目标宿主只接受单文件 Skill，需要先确认其导入规范，再按规范转换；不要仅复制 README。

## 依赖

无强制 MCP、外部 API 或付费服务。分析文件和大规模数据时，使用当前宿主实际可用的文件读取、表格分析和计算能力。不得声称访问未授权业务系统。

## 已有 Skill 协作

可选复用 `data-analysis`、`market-research`、`customer-research`、`user-feedback-analysis` 和 `goal-plan-review`。这些不是运行前置依赖；本 Skill 必须独立完成经营模式判断、指标选择、证据分析和诊断结论。

## 许可与作者

由 kiki 77（debraday885-lab）原创开发，采用 MIT License，详见 LICENSE。暂无提供 GitHub 仓库链接。

## 调用与输入输出

调用示例：`$business-diagnosis 根据以下月份收入、订单和客流数据，诊断经营变化并给出下一步核查建议。`

输入包括业务模式、经营目标、统计周期、指标口径及经营数据。输出包括可复核的指标、证据支持的诊断、待验证因素和行动建议。缺少成本、客户或渠道明细时，不推断利润、复购或具体成因。
