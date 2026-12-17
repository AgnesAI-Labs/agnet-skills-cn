# HTML 原型技术规范与迁移操作

## 原型要求（按类型裁剪）
- 优先清晰、可分离的 DOM/CSS/module JS；若希望使用本包提取器，采用唯一 `<style>`、普通 `<body>`、唯一 `<script type="module">` 且 module 位于静态 body 尾部；禁止宿主内联可执行脚本，避免事件属性。多段、多模块或已有框架代码可人工迁移，不强行改写来迎合脚本。
- 大依赖选择合法、版本锁定、可本地分发的资产。单 HTML 独立预览需要内嵌时可用 importmap data-URI（木塔验证路径），否则保持独立资源即可；不要要求所有原型用 base64，也不要重复从网络加载。目标 CSP、许可和路径需要确认。
- DOM id 使用项目级前缀且引用一致；CSS 变量定义在根容器、避免全局 body/html/button 污染。原型独立打开时保证有确切高度，嵌入时根容器按宿主可用空间自适应。工作台允许必要滚动，展品按设计铺满。
- 事件和定时器、动画、observer、WebGL 资源按生命周期管理；渲染型按需求提供降级路径。不要为方便迁移牺牲质量。

## 宿主适配（先检查样式声明，再按类型应用七件套）
- **样式先行**：CSS 独立文件，`client.styles` 声明描述符相对路径（优先 `./app.css`）。禁止运行时 style 节点兜底；用 class 表达布局状态。验收检查真实页面加载与计算样式，不只查文件存在。
- **容器几何（第七件）**：对全宽/固定栏需求，先测宿主包装层及滚动容器，再按 `workbench-layout.md` 选择专属 class、高度链路与主区滚动；不机械使用展品脚本的 min-height/overflow 规则。
原样保留经确认的内容、样式声明、功能与逻辑；仅在必要范围改变入口、样式作用域、ID 与引用、局部 DOM 查询、资源动态加载、容器单位、生命周期、版本与配置。按原型功能逐项比对。原型/代码中的不可信 HTML 不能直接注入宿主；不要自动执行来源不明的脚本或资产。

## 脚本使用（Node，先复制到工作区）
1. `node scripts/extract-prototype.mjs --html <文件> --out <临时目录>`。适配木塔式单文件结构；输出 style.css/body.html/app.js/assets/*.js/report。提取前确认标签结构、依赖名称和目标文件路径；提取后核对静态 DOM、模块边界、依赖清单，避免静默丢内容。无匹配结构时人工拆分。
2. 将 body 转成 `export default` 模块，安全转义模板字面量或用 JSON 字符串；将 app 包装成 init/dispose。原型使用的 imports 需改为合法模块或内置动态资源。必要时 `node scripts/rename-ids.mjs --prefix <前缀> --body <body.js> --js <runtime.js> --css <style.css>`，此脚本原地修改，仅识别双引号 id、特定 `$('x')` 与 #id 形态。另检查 getElementById、querySelector、href、label for、ARIA、动态 id、CSS 中同名颜色等；无 ID 时跳过。保留原始副本。
3. 仅对相符 CSS 运行 `node scripts/scope-css.mjs --css <未作用域文件> --scope .sr-root > <新文件>`。不要原地重定向覆盖原文件；不要对已作用域化 CSS 再执行。该脚本包含木塔式 :root/.chapter、dvh、min-height:430px 与 overflow:hidden 假设；不同布局、复杂 CSS（@keyframes、@font-face、伪类选择器含逗号等）应人工或采用可靠解析器处理。核对布局与滚动，不机械套用尺寸修正。
4. 在工程 `client/` 中落地模块、样式与资源；填充所有配置/入口，确认权限与包名一致。`check-references.mjs` 适配 body.js + app-runtime.js/exhibit.js + app.css/muta.css 的静态形态，不适用无 DOM 的工具、React JSX 等。其动态 import 原始正则不能充分覆盖 `.href` 形态；补用 `check-panel-assets.mjs`（有 CSS 的面板加 `--require-styles`），它还扫描可达本地 JS/JSX/TS/TSX 模块中的常见 style 节点注入与路径问题；仍须人工核对动态表达式、全部 import、CSP 和计算样式。禁止将脚本通过当成无遗漏证明。

四个原始脚本保留 AGH 已验证实现，未经泛化重写。新增面板模板与资产检查器为本地静态修正；v0.2.0 检查器的模式匹配可能误报字符串、漏报别名/动态表达式，且跳过 assets/ 下的第三方或自写 JS，须人工检查；当前宿主未复验。
