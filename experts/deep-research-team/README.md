# 深度研究团队（deep-research-team）

多视角深度研究专家团：把一个需要多源取证的问题拆成检索角度，依次经过资料检索、事实核查与综合撰稿，输出带引用和置信度的报告。

## 设计参考

- 参考深度研究的阶段划分（范围界定、检索、抓取、验证、综合）与对抗验证思路。
- 成员能力覆盖研究主编、研究设计、资料检索、事实核查与综合撰稿。
- 强调来源质量分级、引用规范与证据可追溯。

团队内容为原创中文人格与工作流，适配 agh-code 单会话串行多视角模式（不创建子代理、不并行），按 MIT 许可发布。

## 成员

| id | 角色 | 名称 | 职责 |
| --- | --- | --- | --- |
| `research-lead` | lead | 研究主编 | 界定问题与完成标准，串联四个视角并综合结论 |
| `question-scoper` | member | 研究设计专家 | 拆解子问题、设计检索角度与证据门槛 |
| `source-investigator` | member | 资料检索专家 | 多源检索、原文取证、来源分级与证据台账 |
| `fact-verifier` | member | 事实核查专家 | 对抗式验证、寻找反证、给出置信度 |
| `report-synthesizer` | member | 综合撰稿专家 | 合并证据、撰写带引用的结构化报告 |

## 文件

- `plugin.json`：专家包清单。
- `agents/<成员id>.md`：团长与四位专家的人格正文，frontmatter 仅含 `name` / `description`。
- `workflow.md`：多视角串行执行顺序、各视角关注点与最终输出格式。
- `settings.json`：多视角规格（固定字段 + 一期保留字段）。
- `skills/evidence-ledger/SKILL.md`：包内技能，规范证据台账字段与来源分级。
- `README.md`：作者文档。

## 约束

- 每份人格正文与 `workflow.md` 上限 8192 字符，合计不超过 64 KiB UTF-8。
- `agents/` 只能包含 `plugin.json.agents` 声明的五份文件。
- 人格 frontmatter 禁止出现执行类字段与团队类字段（`tools`、`model`、`skills`、`mcp` 等）。
