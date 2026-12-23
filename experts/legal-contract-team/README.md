# 合同法务专家团（legal-contract-team）

多视角合同法务专家团：从起草、条款审查、合规与谈判履约四个视角依次分析合同，输出分级风险与可执行的修改文本。

## 设计参考

- 覆盖合同类型判定、立场选择与交付边界。
- 审查流程参考审查顺序、审查清单、风险定级（高/中/低）与签署结论规则。
- 合规审查关注强制性规定、必备条款与常见合同风险点。
- 条款起草参考合同类型、条款骨架、可执行写法与待填项处理。

团队内容为原创中文人格与工作流，适配 agh-code 单会话串行多视角模式（不创建子代理、不并行），按 MIT 许可发布。

## 成员

| id | 角色 | 名称 | 职责 |
| --- | --- | --- | --- |
| `legal-lead` | lead | 法务团长 | 判断类型与立场，串联视角并给出签署结论 |
| `contract-drafter` | member | 合同起草专家 | 条款骨架、核心条款文本与待填项管理 |
| `clause-reviewer` | member | 条款审查专家 | 逐条风险识别、定级与修改建议 |
| `compliance-counsel` | member | 合规顾问 | 强制性规定、必备条款与法律引用核对 |
| `negotiation-advisor` | member | 谈判履约顾问 | 底线让步策略、替代措辞与履约管控 |

## 文件

- `plugin.json`、`settings.json`、`workflow.md`、`agents/<成员id>.md`、`skills/contract-review-checklist/SKILL.md`、`README.md`。

## 约束

- 每份人格正文与 `workflow.md` 上限 8192 字符，合计不超过 64 KiB UTF-8。
- `agents/` 只能包含 `plugin.json.agents` 声明的五份文件。
- 人格 frontmatter 禁止出现执行类字段与团队类字段（`tools`、`model`、`skills`、`mcp` 等）。
- 本包输出仅供业务参考，不替代执业律师的正式法律意见。
