# 用户旅程图生成 / User Journey Mapper

面向数字产品、线下服务、零售电商、B2B 客户生命周期与企业内部员工流程，将访谈记录、客服反馈、行为数据或场景描述整理并渲染为**真实可打开、可阅读的离线 HTML / SVG 可视化用户旅程图**，识别关键时刻、跨渠道断点与优先体验机会。

Turn user interviews, support logs, analytics, or scenario briefs into real, openable HTML/SVG user journey maps—supporting task journeys, omnichannel service blueprints, B2B lifecycle maps, employee journeys, and As-is vs. To-be comparisons with strict evidence/assumption labeling.

## 核心功能与适用场景 / Features & Use Cases

- **真实可视化渲染（非纯文字/Mermaid 源码）**：内置零依赖 `scripts/render_journey_map.py`，将结构化 `journey-data.json` 渲染为离线可打开的现代横向泳道 HTML 旅程图与独立 SVG，支持 7+ 阶段长旅程导航与打印分页，改完阶段后一键稳定重绘。
- **四类主体与三种视图灵活组合**：支持数字产品任务、线下/跨渠道服务、B2B 客户生命周期与员工内部流程；按需自动开启「服务蓝图前后台泳道」与「As-is / To-be 对照区」。
- **严谨证据分级与零编造情绪红线**：显式标注 `[实证]`、`[推断]` 与 `[假设]`；资料稀疏时顶部显示「假设版」横幅与待验证问题清单；无情绪依据时自动隐藏情绪曲线，绝不编造情绪数据或用户原话。
- **痛点归因与机会点排序**：聚焦跨渠道断点、等待、重复操作、信息不一致与前后台衔接问题，推导排序后的改进机会与体验/业务验证指标。

## 典型调用示例 / Example Prompts

- “根据这份用户访谈，帮我整理新用户从注册到首次完成任务的旅程图。”
- “帮我梳理顾客在线下门店从进店、咨询、购买到售后的完整体验。”
- “分析企业客户从初次接触到续约的客户旅程，找出流失节点。”
- “对比当前和理想服务流程，输出 To-be 旅程及改进机会。”
- “帮我生成可打开的员工入职旅程图（HTML/SVG）。”

## 输入、输出与能力限制 / Inputs, Outputs & Limitations

- **最小输入**：旅程主体/角色、具体场景或用户目标；资料不足时输出清晰标注的假设版初稿与待验证问题。
- **推荐补充**：访谈/问卷/客服记录、行为数据、现有流程、渠道触点、业务规则与前后台支持信息。
- **输出交付物**：可打开的离线 HTML 与独立 SVG 可视化旅程图、可编辑 `journey-data.json` 源文件、证据/假设图例、关键痛点与排序机会点（仅在用户明确要求纯文字时只输出 Markdown）。
- **能力边界**：不替代真实用户访谈/可用性测试执行、BPMN 工程流程图或最终 UI 视觉稿；不在缺乏证据时编造情绪曲线或作确定性归因。

## 仓库与许可 / Repository & License

- **GitHub Repository**：`https://github.com/debraday885-lab/user-journey-mapper`（待发布占位）
- **License**：本项目采用 [MIT License](./LICENSE)，`Copyright (c) 2026 kiki 77 (debraday885-lab)`。
