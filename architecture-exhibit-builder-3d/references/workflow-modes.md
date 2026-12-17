# 交付模式与阶段闸门

本文件是交付模式的唯一判定依据。`SKILL.md` 负责主流程，本文件负责判断何时暂停、何时继续。不要让用户每次都回答“要 HTML 还是插件”。

## 一、五种模式

| 模式 | 触发条件 | 产物 | 是否生成 AGH |
|---|---|---|---|
| `integrated` | 新建建筑展品，且没有明确的 HTML 预览、HTML-only 或 Prompt-only 限定 | HTML 原型 + AGH 插件 + 验收记录 | 是，默认 |
| `preview_then_plugin` | 用户明确说先看 HTML / 先预览 / HTML 确认后再做插件 | 先交付 HTML；用户确认后再交付 AGH | 确认后 |
| `html_only` | 用户明确说只要 HTML、不做插件、不用转 AGH | HTML 原型 + 运行说明 | 否 |
| `prompt_only` | 用户明确说只要 Prompt、只整理提示词 | 可复制 Prompt | 否 |
| `direct_migration` | 用户提供已有 HTML，并明确要求直接转成 AGH 插件 | AGH 插件；如有修复则附修订 HTML | 是 |

## 二、模式优先级

按以下顺序判断，只选择一个模式：

1. **Prompt-only**：明确“只给 Prompt / 只整理提示词 / 不要生成代码”。
2. **HTML-only**：明确“只生成 HTML / 只要 HTML / 不做插件 / 不用转 AGH”。
3. **Preview-then-plugin**：明确“先看 HTML 效果 / 先给我 HTML 预览 / 我确认 HTML 后再做插件 / 先做原型给我验收”。
4. **Direct migration**：已有 HTML 文件，明确要求“直接迁移 / 转成 AGH 插件 / 按这个 HTML 做插件”，且没有更高优先级的限制。
5. **Integrated**：以上都不满足时，默认一体化生成。

### 关键区别

- “先生成 HTML”不自动触发预览确认；如果没有“先看、预览、我确认后再继续”等审核意图，仍走 `integrated`。
- “先生成 HTML 给我看看”触发 `preview_then_plugin`。
- “先生成 HTML，确认后再做插件”触发 `preview_then_plugin`。
- “只生成 HTML 给我看看，不用做插件”触发 `html_only`，因为用户明确排除了插件。
- “做一个大报恩寺 3D 展品 / 做一个建筑展示插件”默认 `integrated`，即使用户没有再次写出“AGH”也不应只交 HTML。
- 用户给了现成 HTML 并要求迁移时，不要重新生成一份相似 HTML；把已有文件作为唯一视觉和功能真值。

## 三、预览确认模式的执行协议

### 阶段 A：只生成 HTML

1. 正常完成短提示词扩写、必要资料研究和建筑设计方案。
2. 生成完整 HTML 和运行所需资源。
3. 运行 HTML 静态审计；有浏览器能力时实际打开并检查首屏、画布、模型、章节和核心交互。
4. 有截图和视觉模型/人工审阅能力时，完成关键视角检查并生成 `visual-review.json`；没有时明确标记视觉验收未验证。
5. 修复影响主体、重点细节、材质光影、展陈、导览和运行的问题；不能仅凭静态审计通过宣称展示级。
6. 交付 HTML 文件、必要资源、简明功能清单、检查状态和已知限制。
7. 更新工作流状态：`mode=preview_then_plugin`、`phase=awaiting_html_review`、`plugin_authorized=false`、`agh.status=not_started`，并记录 `html.visual_review`。
8. **停止本轮执行。** 不得创建 AGH 工程、复制插件骨架、提取迁移文件、改写 CSS/DOM、打包、安装或预先执行 AGH 迁移脚本。

如果当前环境不能真实预览，明确说明“已完成静态检查，浏览器视觉预览未验证”，交付 HTML 让用户打开；不能谎称已目视验收。仍然要停在确认关卡。

### 阶段 B：用户反馈与确认

- 用户提出修改意见：只修改 HTML 原型及必要资源，重新静态检查/浏览器检查，交付新版本后继续等待确认。
- 用户明确说“确认，继续生成 AGH 插件”“可以，继续做插件”“就按这个版本转 AGH”等：将 `plugin_authorized=true`，从已确认的 HTML 进入 AGH 迁移，不重新生成整个建筑。
- 用户明确说“不用做插件 / 只保留 HTML”：改为 `html_only` 并结束。
- 用户只说“看起来不错 / 挺好看”但没有表达是否继续插件：不要擅自迁移；用一句简短问题确认是否继续。
- 用户说“继续”且上下文明确是在等待 HTML 确认：视为同意继续插件，不要重复询问。

### 绝对禁止

- 不得因为 HTML 静态检查通过就推断用户已确认。
- 不得因为用户最初提过“插件”就跳过本模式的确认关卡。
- 不得在等待确认时提前生成插件工程或后台运行迁移。
- 不得在用户提出 HTML 修改时顺手开始插件开发。
- 不得在进入 AGH 阶段后重新设计或简化已经确认的 HTML。

## 四、一体化模式执行协议

`integrated` 是新建建筑展品的默认模式：

1. 内部生成 HTML 原型。
2. 执行静态审计、可用的真实浏览器及视觉检查，并核对 HTML 前置迁移准备。
3. 修复明确的问题。
4. **直接继续 AGH 迁移，不等待用户确认 HTML。**
5. 打包、安装和实机验收按当前环境能力完成。
6. 最终同时交付 HTML 原型和 AGH 插件成果，并如实报告各项验证状态。

已知核心运行或资源迁移阻塞尚未解决时，不进入正式打包；仅因无浏览器、视觉模型或宿主而缺验收证据时，可继续可靠的工程和打包步骤，明确保留未验证状态，不得称展示级/实机通过。不得为了省时间跳过 HTML 原型；不得为了等待用户确认而人为暂停一体化流程。若遇到会导致迁移失败的实质阻塞，先修复；无法修复时报告阻塞和已完成产物。

## 五、HTML-only 与 Prompt-only

- `html_only`：完成 HTML 生成、检查和交付后结束。不得创建 AGH 工程或安装包。
- `prompt_only`：只输出可复制提示词。不得创建 HTML、JS、CSS 或 AGH 文件。

## 六、已有 HTML 直接迁移

`direct_migration` 的执行方式：

1. 盘点用户提供的 HTML、依赖和完整资源树；多资源项目创建或补全资源清单。
2. 先运行可用的静态审计并识别迁移风险。
3. 不重做建筑、不换渲染引擎、不删减章节和交互。
4. 按 `references/agh-migration.md` 迁移并验收。
5. 如果原型有阻断迁移的 bug，只做必要修复并保留修订前后记录。

## 七、工作流状态文件

如果 Agent 工作区可写，项目开始时从 `assets/templates/workflow-state.template.json` 创建 `workflow-state.json`。每次模式切换或阶段完成后更新。该文件用于避免跨回合误跳阶段，不是用户确认的替代品。

核心字段：

- `mode`：当前模式；
- `phase`：当前阶段；
- `plugin_authorized`：是否允许开始 AGH 迁移；
- `html.path`、`html.static_audit`、`html.browser_preview`、`html.visual_review`、`html.visual_review_report`：HTML 产物与静态/运行/视觉检查状态；
- `html.migration_readiness`：HTML 前置迁移准备状态，与视觉状态分开；
- `agh.status`：AGH 阶段状态；
- `next_allowed_action`：下一步允许执行的动作。

特别约束：`preview_then_plugin` 且 `phase=awaiting_html_review` 时，`plugin_authorized` 必须为 `false`，`agh.status` 必须为 `not_started`，下一步只能等待用户反馈。
