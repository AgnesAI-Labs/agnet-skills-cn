# AGH 宿主环境事实卡
> 来源：木塔千年、产品运营工作台、HR 工作台、个人日常工作台诊断记录；历史环境为 2026-12（诊断导出组件 2.0.1，HR 诊断报告涉及 2.0.0）。
> 用途：Skill references——后续先引用本卡；仅在当前版本事实冲突且获准时做最小核验，禁止反复扫描宿主 bundle。
> ⚠ 注意：以下为 2026-12 本机实测事实；随版本演进可能变化，Skill 启动时可轻量复查关键项。

## 分发与尺寸限制（✅ 实测）
| 通道 | 限制 | 适用 |
|---|---|---|
| 候选区（plugin_helper_* 工具链） | 单文件 ≤128 KiB，整树 ≤256 KiB，64 文件 | 小插件开发与官方审计 |
| 安装包（`agh plugins pack` 产物 tgz） | client js 单文件 ≤4 MiB；assets 目录总量 ≤128 MiB | 含大依赖（three.js 等）的插件 |

pack 流程：`npm pack --dry-run` 取文件清单（受 package.json `files` 白名单约束）→ esbuild 双构建（Node 后端 + browser client，external=react/@agnes/*）→ inspectStaged 校验（manifest blockers 拒绝缺文件/超限）→ tar。打包产物 `src/.agnes-packed-entry.mjs` 为后端 bundle，`client/index.js` 为浏览器 bundle。

## 宿主 Web 运行环境（✅ 实测）
- CSP：`default-src 'self'`、`script-src 'self' 'wasm-unsafe-eval'`（index.html 文档）；**无内联脚本**；style-src 'self' + nonce（声明外部样式可用）。运营台日志证实无 nonce 的内联 style 被拦截；HR 报告亦指出某些页面内联 style 属性受限。不同页面/设置方式可能不同，不假定元素级 style 普遍可用，优先 class + 声明 CSS，不自行注入 nonce 或修改 CSP。
- 插件资产路由：同源 `/plugins/<packageId>/<sha256-rev>/<相对路径>`，MIME 齐全（.js→text/javascript 等）。浏览器直接 `import(entryUrl)`；页面 import map 仅提供 react/@agnes/* 系列，**不含第三方库（如 three）→ 必须内置资产**。
- 快照服务：安装时 collectSnapshotFiles 按声明收集（entry/styles/assets + 静态 import 递归 + `new URL(...,import.meta.url)` 识别）；readClientModuleAsset 要求 manifest 声明与字节一致。
- 每插件文件上限（resolveClientAssets）：entry/assets 列出的 js/css/map 单文件 4 MiB，其他资源 32 MiB；无 assets 声明时 client 总量 16 MiB，含资源声明 128 MiB。

## 安装与归属（✅ 实测）
- 双数据根：CLI（`~/.agh`）与桌面 App（`~/Library/Application Support/AgnesCode/agh`）**互不相通**；`agh plugins add` 只装 CLI 侧。桌面侧安装走宿主 Web UI「插件 → 添加插件 → 从来源安装 → 本地文件 → 检查来源 → 安装/更新并启用」（需用户确认）。
- 更新后名册 entryUrl 切新 hash，但 web 端资产需页面重开/重装触发 assetPreparations 刷新；验收以「源树特征串 + 名册 integrity + 资产 HTTP 200」三重证据为准。
- `agh api clientModules.list --params '{"profile":"local-dev"}'` 可查名册（CLI 侧）；`plugin_test` 依赖离线 npm 不可用（本机实测），不要默认其可用。

## 页面生命周期（✅ 实测）
- profile 页面组件挂载于宿主内容区，卸载时宿主清理 React fiber；**全局监听/定时器/rAF 不会自动清理**——插件必须自行 dispose（木塔以 `__mutaAlive` 守卫 + removeEventListener + clearInterval 实现）。
- 容器：宿主提供可滚动内容区；插件根应 `width:100%;height:100%;min-height` 自行铺满，避免整页滚动。

## 样式声明与实际加载（运营工作台诊断补充）
- `agnes.client.json` 中 `client.styles` 是以描述符所在目录为基准的资源路径。优先 `"styles":["./app.css"]`；如 `./styles/app.css` 则文件实际位于描述符目录的 styles 子目录。不要写工作区绝对路径，不要多加 client/。
- 样式由宿主按声明加载；不要用 `document.createElement('style')`/head 注入、React `<style>`、自行 nonce 或 adoptedStyleSheets 兜底。样式文件存在不等于已加载，HTTP 200 也不等于已应用。
- 运营台 v1.0.1 曾出现真实面板裸文本，CSP 拦截已证实；`styles/ops.css` 与 `./assistant.css` 格式差异是当时待验证假设，不能据此断言无 `./` 必定失败。先确认当前版本/名册、声明、加载 URL、computed style 与选择器，再做一次最小修改。

## 宿主容器几何（HR 工作台 0.3.1/0.3.2 修复）
- 历史 `placement:secondary` 页面被 `.home-page.home-page-plugin` 包裹；`width:min(100%, var(--chat-content-width))`（57.5rem，默认 16px 根字号时约 920px）、居中、左右 padding 32px。宽度是历史页面事实而非所有宿主固定值。
- `.home-page-host` 为实际滚动祖先；根 `overflow:hidden` 可能捕获 sticky 而自身不滚动，导致固定栏失效。必须结合真实高度链路与 overflow 检查。
- 对同构且允许适配的页面，只通过插件专属 class + 已声明样式消除包装限宽、建立容器相对高度；卸载移除 class，不改宿主文件/全局默认规则。详见 `workbench-layout.md`；普通面板及展品按设计决定，不默认启用。

## 详细诊断补充（2026-12，按需核验）
- 历史 wrapper 还有 `min-width:min(100%,28rem)`；实际生效的宽度是 `width:min(100%,var(--chat-content-width))`，不是被覆盖的普通 `.home-page` max-width。根 sticky 捕获与长文档高度同时存在时，d4 A/B 记录显示只改 overflow 或只改高度均不足。
- 对固定壳，沿 wrapper→mount→root→App→内容区→main 建立可解析高度链路；历史已验证方案见 workbench-layout.md。规则必须使用本插件专属 class，卸载移除；不修改宿主文件，不依赖 :has() 或 100vh 兜底。实际 cascade 与宿主允许的适配方式须复核。
- 动态 `style.cssText` 批量赋值、内联 style 属性可能受 CSP 限制；优先声明 CSS + class。不能由无 nonce 的 style 标签被拦推导出所有 `element.style` 属性设置均被禁止（逐属性动态定位/渲染须按宿主实测）；检查器对长 cssText 发风险警告。
- 发生 E_PACKAGE_PREVIEW_STALE 时先按当前候选状态和作者规范核验；历史修复方案是对失效/已发布候选重新 scaffold 并重新测试，不覆盖发布快照。


## 服务型插件及已有插件迭代（2026-12 历史事实）
- 金融投研诊断 seq 2819 中服务 net.fetch 实现显式仅 GET/HEAD、无 body、插件与 profile 白名单双重约束；历史工具侧能力不同，需当前授权核验，详见 service-data-boundaries.md。CAPABILITY_DENIED、E_SERVICE_DEF、PLUGIN_LOCAL_OWNER_REQUIRED、[object Object] 有事件记录；权限类错误不得通过替代通道绕过。
- 发布回执明确 existing sessions keep their pins（seq 2327 等）；客户端模块历史上存在应用启动时加载、切会话不重载的情况。安装版本、会话组合、页面运行模块与数据读写状态分开核对；必要时完全重启宿主并检查页面版本及数据条数，旧会话可能需新建会话，不当作当前所有版本必需。
- 项目工作台 seq 1106 的新候选含模板树；baseHash 不等于继承真实源码。按 revision-safety.md 保护源码、核对候选实际源树。
- 宿主按钮/下拉等默认样式可覆盖插件声明（项目工作台 seq 3185/3277 报告 computed style 对照结果）；只局部恢复原型关键样式，不全局 reset。
