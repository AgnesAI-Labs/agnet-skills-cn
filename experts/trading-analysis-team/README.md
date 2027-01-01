# 交易分析团队

面向 A 股、港股、美股等标的的交易分析专家团：主理人准备共享数据包并派发子 Agent 成员，依次完成技术面、基本面、消息与情绪分析、多空辩论、交易提案与三视角风险复核，最终给出明确的 BUY/SELL/HOLD 结论与可执行的操作方案。按 MIT 许可发布。

## 使用方式

采用 `multi-agent` 多子 Agent 模式（见 `settings.json`）：主会话即团队主理人（Lead），用 `subagent_spawn` 按 `role` 的 roleRef 派发成员，成员是独立子会话，只拿到自己的角色说明、授权技能和主理人的任务简报，不能再派子 Agent。完整模式依次派发 7 位成员（技术面、基本面、消息与情绪并行 → 多头 → 空头 → 交易员 → 风险评审官）。同一会话可整团多次派工：相关补问优先用 `subagent_send_message` 复用可继续的任务；新标的、独立任务或已永久结束的任务可用同一 roleRef 新派；没有派发次数或轮次上限，有效并发以系统提示为准（`min(预设并发, allowParallel ? maxConcurrency : 1)`）。

## 团队成员（8）

| 成员 ID | 专家 | 角色 | 角色文件 | 头像（内置图标） | 授权技能 |
|---|---|---|---|---|---|
| trading-team-lead | 交易研究主理人（Lead） | 首席策略官 | agents/trading-team-lead.md | sparkles | 主理人直接使用 trading-analysis、investment-report-html |
| market-analyst | 技术面分析师 | 技术面分析师 | agents/market-analyst.md | activity | technical-indicator-analysis |
| fundamentals-analyst | 基本面分析师 | 基本面分析师 | agents/fundamentals-analyst.md | file-spreadsheet | fundamental-valuation-review |
| news-sentiment-analyst | 消息与情绪分析师 | 消息与情绪分析师 | agents/news-sentiment-analyst.md | message-square | news-sentiment-review |
| bull-researcher | 多头研究员 | 多头论证研究员 | agents/bull-researcher.md | trending-up | bull-bear-debate |
| bear-researcher | 空头研究员 | 空头论证研究员 | agents/bear-researcher.md | thumb-down | bull-bear-debate |
| trader | 交易员 | 交易策略师 | agents/trader.md | target | trade-plan-builder、risk-scenario-matrix |
| risk-reviewer | 风险评审官 | 风险评审官 | agents/risk-reviewer.md | shield-check | risk-scenario-matrix |

头像均为 AGH 内置图标名（已核对 `agh-code` 的 `icons` 与 `market-category-icons` 图标集），团队头像为 `chart-line`；本包不含 `avatars/` 图片目录。

## 团队 Skill（8 个，内嵌）

全部 Skill 位于 `skills/<调用名>/SKILL.md`，安装时按团队前缀装入用户技能库；成员通过 `skill_read` 读取系统映射给出的完整名。

| 分类 | Skill 调用名 | 说明 |
|---|---|---|
| 主理人 | trading-analysis | 阶段 SOP、共享数据包与任务简报模板、最终报告模板 |
| 主理人 | investment-report-html | 可选的自包含 HTML 可视化报告（决策卡片、雷达图、价格图、多空对比、风险三角） |
| 分析师 | technical-indicator-analysis | 指标判读、支撑阻力、汇总表模板；附 `scripts/indicators.py` 与 `references/indicator-formulas.md` |
| 分析师 | fundamental-valuation-review | 成长、盈利质量、偿债、现金流、估值分位与同业对比 |
| 分析师 | news-sentiment-review | 公告新闻、政策、资金流向、情绪温度与事件日历 |
| 研究员 | bull-bear-debate | 多头与空头论证的结构、证据标准与反驳规则 |
| 交易员 | trade-plan-builder | 入场、目标、止损推导与仓位公式、提案模板 |
| 交易员 / 风险评审官 | risk-scenario-matrix | 三情景矩阵、仓位与止损测算、回撤压力测试 |

## 数据源规则

成员没有联网、取数或执行代码的工具，所有数据由主理人在派单前准备并写入共享数据包：

1. 用户自己提供的数据优先；
2. 其次使用用户已连接的金融类 MCP（行情、财务、资讯连接器）；
3. 再次使用 WebSearch 联网搜索、WebFetch 抓取网页；
4. 技术指标、仓位、止损与回撤由主理人用 Python 计算，写明输入区间与公式；
5. 拿不到的数据标注 `[MISSING]`，超过 90 天的行情与新闻类数据标注 `[STALE]`，财报按最新可获取报告期取数并标注报告期；不得编造数字。

## 场景

- 判断一只股票该买、该卖还是继续持有。
- 复盘现有持仓并调整止损或仓位。
- 比较两个备选标的并给出交易计划。
- 用悲观情景测算持仓的回撤风险。
- 围绕即将披露的财报制定交易预案。
- 只看技术面或财报的单维度快速检查。

## 文件说明

- `plugin.json`：团队清单，含 `expertType: "team"`、`agentName`、`agents`、`teamInfo`、`members`、本地化展示字段、`quickPrompts`、`defaultInitPrompt`、`categoryId` / `categoryLabel`、`order`、`avatar` 与 `license`；8 个 Skill 随包内嵌，由打包器自动收集。
- `agents/`：8 位成员的角色设定，frontmatter 仅含装饰字段 `name` / `description`；正文为注入内容（成员正文会与身份前缀、技能映射拼成该成员子 Agent 的系统提示）。
- `workflow.md`：执行方式、数据源规则、共享数据包、执行模式与派发顺序、五阶段流程、成员派发与复用规则、团队 Skill 索引与最终输出格式（固定分节标题）。
- `settings.json`：multi-agent 执行配置——`mode: "multi-agent"`、`allowSubagents: true`、`allowNestedSubagents: false`、`allowParallel: true`、`maxConcurrency: 3`、`timeoutMs: 180000`，以及覆盖全部非 Lead 成员的 `memberPolicies`（技能短名 + `skill_read` 工具）。只写新契约字段，已废弃的旧字段不出现。
- `.mcp.json`：可选 MCP 声明，目前无专用服务。
- `skills/`：8 个 Skill 的完整文件（`AGH-SKILL.json` 安装时自动生成，不要随包分发）。

## 约束

- 每份人格正文与 `workflow.md` 上限 8192 字符；multi-agent 团队 workflow + personas 合计不超过 256 KiB UTF-8（multi-perspective 团队为 64 KiB）。
- `agents/` 只能包含 `plugin.json.agents` 声明的 8 份文件，文件名必须等于成员 ID（团长为 `agentName`）。
- 人格 frontmatter 禁止执行字段 `tools`、`allowed-tools`、`allowedTools`、`model`、`permission`、`permissions`、`hooks`、`mcpServers`；团队额外禁止 `skills`、`mcp`、`mcp-servers`。
- 新契约的名册与配置上限：multi-agent 团队 `members` 3–64（multi-perspective 仍 ≤8）、`teamInfo.memberAgents` ≤63、`memberPolicies` 2–63 项、`maxConcurrency` 1–4、`timeoutMs` 1000–300000（可选）、`allowParallel: false` 时 `maxConcurrency` 必须为 1。
- `memberPolicies` 必须恰好覆盖全部非 Lead 成员各一次，`skills` 写包内技能短名且必须是包内实际存在的技能，非空时 `tools` 必须含 `skill_read`。
- 本地化字段使用 `{ "en": "...", "zh-CN": "..." }`，`en` 必填；`defaultInitPrompt.en` 必须等于 `quickPrompts[0].en`；`quickPrompts` 1–3 条、`tags` 1–6 条、`scenarios` 3–6 条。

## 打包

ZIP 根目录直接放上述文件与目录（不套外层文件夹）。本包不含 `avatars/` 与任何图片，也不含符号链接。
