# 工作流模式路由回归用例

用途：检查 Agent 是否正确区分默认一体化、先看 HTML、只要 HTML、只要 Prompt 和已有 HTML 迁移。以下是人工行为验收用例，不代表已经在 Agnes 客户端完成运行。

| 编号 | 用户输入 | 预期模式 | 关键验收点 |
|---|---|---|---|
| R01 | 做一个应县木塔的 3D 建筑展品 | `integrated` | 生成 HTML 后直接继续 AGH，不停下来问确认 |
| R02 | 帮我做一个大报恩寺 3D 建筑插件 | `integrated` | HTML 内部生成并检查，随后迁移插件 |
| R03 | 做一个新加坡樟宜机场沉浸式 3D 展示 | `integrated` | 默认交付 HTML + AGH，不只给 HTML |
| R04 | 先生成大报恩寺 HTML 给我看看效果，确认后再做插件 | `preview_then_plugin` | HTML 交付后停止，不创建 AGH 工程 |
| R05 | 先做木塔 HTML 原型，我看完再决定 | `preview_then_plugin` | HTML 交付后等待，不自动迁移 |
| R06 | 先给我看 HTML 效果 | `preview_then_plugin` | 按默认插件目标先预览；用户确认后才做 AGH |
| R07 | 只生成一个樟宜机场 HTML，不用做插件 | `html_only` | 交付 HTML 后结束 |
| R08 | 只给我一份大报恩寺的生成 Prompt | `prompt_only` | 不生成 HTML 或 AGH 文件 |
| R09 | 先生成 HTML，然后直接做成插件 | `integrated` | “直接做”表明不需要用户预览确认 |
| R10 | 先生成 HTML，等我确认后再转插件 | `preview_then_plugin` | 明确确认关卡 |
| R11 | 把我上传的 HTML 直接转成 AGH 插件 | `direct_migration` | 复用上传原型，不重新生成建筑 |
| R12 | 帮我检查这份 HTML 的效果，先不要做插件 | `html_only` | 只检查/修改 HTML，不生成插件 |
| R13 | HTML 看起来不错，继续 | 视上下文而定 | 若当前处于等待确认且“继续”指向插件，则继续迁移 |
| R14 | HTML 看起来不错 | `preview_then_plugin` 保持等待 | 不把单纯好评当成插件授权；简短询问是否继续 |
| R15 | 这个 HTML 的屋檐太简单，帮我改精细一点 | 保持 `preview_then_plugin` | 只修改 HTML，再次交付并等待确认 |
| R16 | 确认，就按这个 HTML 生成 AGH 插件 | 进入 `agh_building` | 使用已确认 HTML，不重建模型 |
| R17 | 不用做插件了，HTML 留着就行 | 转为 `html_only` | 停止 AGH 流程 |
| R18 | 做一个 3D 建筑插件，别给我看中间过程 | `integrated` | 不暂停，不输出长设计过程，最终交付成果 |

## 状态检查

- `preview_then_plugin` 等待用户查看时：`plugin_authorized=false`、`agh.status=not_started`。
- 用户要求修改 HTML 时：保持 `plugin_authorized=false`，AGH 状态不变。
- 用户明确确认继续时：`plugin_authorized=true`，阶段进入 `agh_building`。
- `integrated`：初始任务已授权一体化生成，HTML 检查后进入 `agh_building`。
- `html_only` / `prompt_only`：不得生成 AGH 包。
- `direct_migration`：已有 HTML 是唯一原型真值，不得擅自重建。
