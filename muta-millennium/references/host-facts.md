# AGH 宿主环境事实卡
> 来源：《木塔千年》插件制作会话的宿主源码级探查结论（AgnesCode 桌面 App + agh CLI）。
> 用途：Skill references——后续制作直接引用本卡，禁止再 grep 宿主 bundle。
> ⚠ 注意：以下为 2026-12 本机实测事实；随版本演进可能变化，Skill 启动时可轻量复查关键项。

## 分发与尺寸限制（✅ 实测）
| 通道 | 限制 | 适用 |
|---|---|---|
| 候选区（plugin_helper_* 工具链） | 单文件 ≤128 KiB，整树 ≤256 KiB，64 文件 | 小插件开发与官方审计 |
| 安装包（`agh plugins pack` 产物 tgz） | client js 单文件 ≤4 MiB；assets 目录总量 ≤128 MiB | 含大依赖（three.js 等）的插件 |

pack 流程：`npm pack --dry-run` 取文件清单（受 package.json `files` 白名单约束）→ esbuild 双构建（Node 后端 + browser client，external=react/@agnes/*）→ inspectStaged 校验（manifest blockers 拒绝缺文件/超限）→ tar。打包产物 `src/.agnes-packed-entry.mjs` 为后端 bundle，`client/index.js` 为浏览器 bundle。

## 宿主 Web 运行环境（✅ 实测）
- CSP：`default-src 'self'`、`script-src 'self' 'wasm-unsafe-eval'`（index.html 文档）；**无内联脚本**；style-src 'self' + nonce（外链样式可用，元素级 style 属性可用）。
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
