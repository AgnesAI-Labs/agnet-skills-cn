# 小微企业增长团队（small-business-growth-team）

面向预算、人力和数据都有限的小微企业的多视角专家团：从市场研究、营销获客到数据分析串行分析，输出可执行的增长建议。团队内容为原创，按 MIT 许可发布。

## 成员

| id | 角色 | 名称 | 职责 |
| --- | --- | --- | --- |
| `growth-lead` | lead | 增长团长 | 明确问题与约束，串联各视角并汇总行动建议 |
| `market-researcher` | member | 市场研究分析师 | 客户细分、痛点、竞争与低成本验证 |
| `marketing-acquisition` | member | 营销获客专家 | 渠道组合、预算分配与 30 天获客试验 |
| `data-analyst` | member | 数据分析师 | 指标体系、数据口径、估算与监测复盘 |

## 文件

- `plugin.json`：专家包清单（`name`、`version`、`expertType`、`agentName`、`agents`、`teamInfo`、`members`、本地化展示字段、`quickPrompts`、`defaultInitPrompt`）。
- `agents/<成员id>.md`：团长与三位专家的人格正文，frontmatter 仅含装饰字段 `name` / `description`。
- `workflow.md`：多视角串行执行顺序、各视角关注点与最终输出格式。
- `settings.json`：多视角规格。必填字段固定；`allowNestedSubagents` 为可选 `false`；`maxRounds`、`timeoutMs`、`maxRetries`、`budget` 是一期保留字段，仅校验、审核与固定，暂不参与执行。
- `skills/growth-experiment-brief/SKILL.md`：包内技能，安装时名称会加团队前缀 `small-business-growth-team:` 并装入用户技能库。
- `README.md`：作者文档，随包分发。

## 打包

ZIP 根目录直接放上述文件与目录（不套外层文件夹）：

```text
plugin.json
agents/growth-lead.md
agents/market-researcher.md
agents/marketing-acquisition.md
agents/data-analyst.md
workflow.md
settings.json
skills/growth-experiment-brief/SKILL.md
README.md
```

`leadAgent`、`scenarios`、`executionMode`、`featured`、`order`、`categoryLabel`、`package` 等展示字段属于发布清单 `experts-manifest.json`，不写进包内 `plugin.json`。

## 约束

- 每份人格正文与 `workflow.md` 上限 8192 字符，合计不超过 64 KiB UTF-8。
- `agents/` 只能包含 `plugin.json.agents` 声明的四份文件。
- 人格 frontmatter 禁止出现 `tools`、`allowed-tools`、`allowedTools`、`model`、`permission`、`permissions`、`hooks`、`mcpServers`，团队额外禁止 `skills`、`mcp`、`mcp-servers`。
