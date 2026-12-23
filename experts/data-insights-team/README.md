# 数据洞察专家团（data-insights-team）

面向数据分析的多视角专家团：从数据探查、统计分析、可视化设计到业务洞察串行分析，输出可信、可执行的数据结论。

## 设计参考

- 提供数据读取、清洗、透视、图表与校验的通用分析规则。
- 覆盖数据探查、数据校验、统计分析与可视化呈现的方法与检查清单。
- 遵循报告结构、图表规范与“数据不编造”等分析约束。

团队内容为原创中文人格与工作流，适配 agh-code 单会话串行多视角模式（不创建子代理、不并行），按 MIT 许可发布。

## 成员

| id | 角色 | 名称 | 职责 |
| --- | --- | --- | --- |
| `data-lead` | lead | 数据团长 | 明确分析目标与口径，串联视角并综合结论 |
| `data-profiler` | member | 数据探查专家 | 数据画像、质量检查、清洗与口径核对 |
| `statistician` | member | 统计分析专家 | 描述统计、趋势结构异常分析与推断边界 |
| `visualization-designer` | member | 可视化设计专家 | 图表选型、表格、仪表盘与无障碍呈现 |
| `business-interpreter` | member | 业务洞察专家 | 业务解读、优先级判断、行动建议与验证 |

## 文件

- `plugin.json`、`settings.json`、`workflow.md`、`agents/<成员id>.md`、`skills/data-profile-checklist/SKILL.md`、`README.md`。

## 约束

- 每份人格正文与 `workflow.md` 上限 8192 字符，合计不超过 64 KiB UTF-8。
- `agents/` 只能包含 `plugin.json.agents` 声明的五份文件。
- 人格 frontmatter 禁止出现执行类字段与团队类字段（`tools`、`model`、`skills`、`mcp` 等）。
