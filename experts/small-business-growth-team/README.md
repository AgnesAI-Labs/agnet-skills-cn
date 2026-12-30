# 小微企业增长团队

面向小微企业、个体商户和创业者，提供市场研究、营销获客、销售转化和经营分析支持，帮助用户寻找市场机会、拓展客户、提升销量和利润。按 MIT 许可发布。

## 使用方式

采用 `multi-perspective` 多视角模式：同一 Agent 在单个会话内按需读取 `agents/` 下的角色文件，依次完成工作并由团长汇总，不创建子 Agent、不并行。团队成员、工作流和设置随会话起始快照保存。

## 团队成员

| 专家 | 角色 | 角色文件 | 头像（内置图标 / 原图源） |
|---|---|---|---|
| 经营增长主管（团长） | growth-team-lead | agents/growth-team-lead.md | sparkles / `avatars/growth-team-lead.png` |
| 市场研究分析师 | market-research-analyst | agents/market-research-analyst.md | search / `avatars/market-research-analyst.png` |
| 营销获客专家 | acquisition-strategist | agents/acquisition-strategist.md | globe / `avatars/acquisition-strategist.png` |
| 客户开发与销售转化专家 | sales-conversion-expert | agents/sales-conversion-expert.md | message-square / `avatars/sales-conversion-expert.png` |
| 数据分析师 | data-analysis-specialist | agents/data-analysis-specialist.md | activity / `avatars/data-analysis-specialist.png` |

## 包内 Skill（26 个）

全部 Skill 位于 `skills/<调用名>/SKILL.md`，安装时按团队前缀装入用户技能库；各角色可用集见 `workflow.md` 与各人格正文。

| 分类 | Skill 调用名 |
|---|---|
| 团队新增（6） | business-diagnosis、business-profit-calculator、marketing-acquisition-planner、marketing-roi-calculator、customer-retention-planner、spreadsheet-data-cleaning |
| 复用已有（20） | market-research、goal-plan-review、customer-research、competitor-profiling、competitor-report-assembly、competitor-set-selection、user-feedback-analysis、referral-program-design、co-marketing、event-marketing、marketing-image-production、sales-enablement、product-selling-points、sms-marketing、convert-excel-to-md、marketing-attribution-analysis、data-analysis、deep-research、competitive-analysis、data-report |

复用 Skill 保留各自目录的 LICENSE 与参考资料、脚本和模板。

## 文件说明

- `plugin.json`：团队清单，含 `expertType: "team"`、`agentName`、`agents`、`teamInfo`、`members`、本地化展示字段、`quickPrompts`、`defaultInitPrompt` 与 `license`；26 个 Skill 随包内嵌，由打包器自动收集。
- `agents/`：5 位专家的角色设定，frontmatter 仅含装饰字段 `name` / `description`；正文为注入内容。
- `workflow.md`：任务登记、角色入口、Skill 使用、A–F 场景路线、最终输出格式（固定多视角分节标题）与验收要求。
- `settings.json`：多视角执行规格；必填 `mode` / `allowSubagents` / `allowParallel` / `maxConcurrency` / `maxSubagents`，可选 `allowNestedSubagents: false` 与保留字段 `maxRounds`、`timeoutMs`、`maxRetries`、`budget`（本期仅校验与展示，暂不参与执行）。
- `.mcp.json`：可选 MCP 声明，目前无专用服务。
- `avatars/`：团队与成员头像原图（512×512），仅保留在仓库作为新 COS 桶上传源、不打进 ZIP；`plugin.json` 保持内置图标名，线上清单由文档站自动写入新 COS 桶 URL。
- `skills/`：26 个 Skill 的完整文件（`AGH-SKILL.json` 安装时自动生成，不要随包分发）。

## 约束

- 每份人格正文与 `workflow.md` 上限 8192 字符，合计不超过 64 KiB UTF-8。
- `agents/` 只能包含 `plugin.json.agents` 声明的 5 份文件，文件名必须等于成员 ID（团长为 `agentName`）。
- 人格 frontmatter 禁止执行字段 `tools`、`allowed-tools`、`allowedTools`、`model`、`permission`、`permissions`、`hooks`、`mcpServers`；团队额外禁止 `skills`、`mcp`、`mcp-servers`。
- 本地化字段使用 `{ "en": "...", "zh-CN": "..." }`，`en` 必填；`defaultInitPrompt.en` 必须等于 `quickPrompts[0].en`；`quickPrompts` 1–3 条、`tags` 1–6 条。

## 打包

ZIP 根目录直接放上述文件与目录（不套外层文件夹），但排除 `avatars/`（原图仅用于文档站发布到新 COS 桶，由线上清单写入新 COS 桶 URL）。
