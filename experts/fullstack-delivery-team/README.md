# 全栈交付专家团（fullstack-delivery-team）

多视角软件交付专家团：覆盖从产品范围、系统架构、数据建模、后端、前端到测试验收的串行评审，输出可执行的交付方案。

## 设计参考

- 参考全栈交付团队的角色分工与专家团协作规范。
- 结合单会话串行多视角模式，将成员收敛为七位：去掉了智能体应用专属和后端运维专属角色，并合并为单一后端视角。
- 覆盖从产品范围、系统架构、数据建模、前后端实现到测试验收的交付方案。

团队内容为原创中文人格与工作流，适配 agh-code 单会话串行多视角模式（不创建子代理、不并行），按 MIT 许可发布。

## 成员

| id | 角色 | 名称 | 职责 |
| --- | --- | --- | --- |
| `delivery-lead` | lead | 交付团长 | 明确范围与约束，串联各视角并汇总交付计划 |
| `product-strategist` | member | 产品策略师 | 场景定义、用户故事、MVP 裁剪与验收标准 |
| `system-architect` | member | 系统架构师 | 总体架构、技术选型、接口契约与非功能目标 |
| `data-engineer` | member | 数据建模工程师 | 实体关系、表结构、索引、迁移与存储选型 |
| `backend-engineer` | member | 后端服务工程师 | 服务设计、鉴权、幂等、异步与集成降级 |
| `frontend-engineer` | member | 前端体验工程师 | 页面与组件、交互状态、联调与性能可访问性 |
| `qa-engineer` | member | 测试验收工程师 | 测试策略、核心用例、验收清单与上线阻断 |

## 文件

- `plugin.json`、`settings.json`、`workflow.md`、`agents/<成员id>.md`、`README.md`。

## 约束

- 每份人格正文与 `workflow.md` 上限 8192 字符，合计不超过 64 KiB UTF-8。
- `agents/` 只能包含 `plugin.json.agents` 声明的七份文件。
- 人格 frontmatter 禁止出现 `tools`、`model`、`skills`、`mcp` 等执行或团队类字段。
