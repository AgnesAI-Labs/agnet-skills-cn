# 《木塔千年》AGH 插件制作复盘与可复用经验沉淀

> 依据：本会话完整执行记录（约 40 轮工具调用）、v0.5 原型（1,002,167 B）、最终插件源码与安装包（tgz 229,572 B）、两轮用户反馈（验收通过 / 塔细节丢失）、宿主实机验证截图（修复前后各两帧）。
> 标注约定：✅ 已实际验证的事实｜⚠️ 由本次经验推导的建议（未在本会话验证）｜❓ 尚未验证的方案。

## 1. HTML 转 AGH 插件的标准流程

### 1.1 本次实际走过的完整链路（✅ 全程验证）

```
原型 HTML（1MB，内嵌 three.js base64 + 应用脚本）
  ↓ 解析结构（CSS / body / importmap / 应用 JS 四段提取）
提取 three.js → 独立 ESM 资产（691,648 B，node --check 验证）
  ↓ 拆分四文件
client/index.js（React 入口）/ exhibit.js（原型脚本+适配）/ body.js（DOM 模板）/ muta.css（作用域样式）/ assets/three.js
  ↓ 宿主适配（id 前缀、CSS 作用域、动态 import、生命周期守卫）
  ↓ agh plugins pack（esbuild browser bundle + npm pack 清单，inspect 无 blockers）
  ↓ agh plugins add / 宿主 UI「从来源安装」（安装+信任+启用）
  ↓ 宿主实机验收（浏览器打开插件页：DOM、动画帧差、章节切换、无错误提示）
  ↓ 用户反馈一轮缺陷（canvas 失配）→ 定位 → 修复 → 重打包 → 宿主 UI 更新 → 复验
```

### 1.2 开发前必查清单（✅ 1/2/3 已验证，4/5 为推导）

1. **读官方规范**：`plugin_helper_guide(kind: "tool-with-panel")` + 作者参考。面板类插件只需 `provides: ["ui"]` + clientDescriptors，无需注册工具/服务。
2. **探明候选区 vs 安装包两套限制**（本次最大坑之一）：
   - 候选区（plugin_helper_* 工具链）：单文件 ≤128 KiB、**整树 ≤256 KiB** → 装不下 three.js；
   - 安装包（`agh plugins pack` 产物）：client js 单文件 ≤4 MiB、含资源目录总量 ≤128 MiB → three.js 完全可行。
   - 结论：**大型资源走 tgz 安装路径，候选区仅用于小插件审计**。
3. **读宿主 Web 事实（源码级确认）**：CSP `script-src 'self' 'wasm-unsafe-eval'`（同源 `/plugins/...` 可加载、WebGL 可用、无内联脚本）；`/plugins/<pkg>/<hash>/...` 同源路由服务 client 资产，MIME 齐全；浏览器 import map 提供 react 等，**不含 three**。
4. ⚠ 先确认「宿主归属」再装：本机存在多个 daemon 数据根（CLI 的 `~/.agh` 与桌面 App Support/AgnesCode/agh），CLI 安装不会出现在桌面工作台，反之亦然。首装前先用 `agh api clientModules.list` 对目标端点确认。
5. ⚠ 判断插件类型定骨架：纯展示 → 无后端（本例）；需持久化 → OwnedStore + services；需工具 → defineTool + 元数据合规（replay/approval 规则）。

### 1.3 迁移纪律：保留什么、改什么（✅）

**必须原样保留（逐字迁移）**：
- 应用逻辑全部函数体（建模、批渲染、位姿、动画状态机、交互绑定、降级渲染器）；
- CSS 声明本体、字体、配色、布局比例；
- DOM 结构与文案。

**必须为宿主适配（本次全部做过）**：
- 大依赖从 importmap data-URI → 插件内置资产 + **运行时动态 import**（`import(new URL('./assets/three.js', import.meta.url).href)`，保持打包产物单份库、避免 bundle 内联 692KB）；
- 元素 id 加包名前缀（`view`→`mt-view`），**且 CSS 内所有 `#id` 选择器必须同步改**（本次事故源，见 §3）；
- DOM 查询限定在插件根容器（`__mutaDoc.q/qa` 包装），防污染宿主；
- 全局监听/定时器/rAF 加存活守卫，组件卸载时逐一清理；
- 视口单位 `100dvh` → 容器百分比；根容器 `width:100%;height:100%;min-height` + `position:relative` 铺满宿主可用区域；
- 版本号入顶栏。

**禁止**：重设计、简化几何、把 3D 换成图片/视频、重构已运行逻辑。

### 1.4 结构映射模板（✅）

| 原型组成 | 插件落位 | 说明 |
|---|---|---|
| `<style>` | `client/muta.css` | 全选择器加 `.muta-root` 作用域 |
| `<body>` 静态结构 | `client/body.js`（export default 模板串） | React `dangerouslySetInnerHTML`/innerHTML 一次性注入，脚本零内联 |
| `<script type=module>` | `client/exhibit.js` | 包成 `initMuta(root)/disposeMuta()` 导出 |
| importmap 大依赖 | `client/assets/*.js` + agnes.client.json `assets` 声明 | 运行时动态 import |
| — | `client/index.js` | React 组件挂载/卸载/失败提示 |
| — | `client/agnes.client.json` | entry/styles/assets/homeEntries |
| — | `package.json` + `src/index.ts` | agnes 元数据（中英文 displayName/summary/description）+ 空 apply |


## 2. 木塔千年专项制作经验

### 2.1 技术方案与选型理由（✅）

- **纯展示型 tool-with-panel 插件**：后端 `defineAgnesPlugin({apply(){}})` 零注册，全部逻辑在 client；免去 tools/services/store 能力评审面。选它因为展品无持久化、无后端工具需求。
- **单 React 入口 + 原型脚本外置**（index.js 1,947 B / exhibit.js 51,894 B）：React 只做挂载容器与卸载清理；原型逻辑不动，包在 `initMuta(root)` 内，root 未挂载即不执行。
- **three.js 运行时动态加载**：esbuild bundle 后入口仅 82,486 B；库单份 691,648 B 走 `/plugins/.../assets/three.js` 同源路由；CSP 允许。若静态 import，browser bundle 会把库内联进 index.js（曾实测确认 bundle 未内联才算通过）。
- **DOM 注入而非 React 重建**：原型 173 行长 body 逐字进模板串，避免 JSX 改写引入差异；React 仅包一层 div。
- **降级渲染保留**：原型 catch 分支的 canvasRenderer（软件光栅化）逐字保留，宿主 WebGL 受限时仍可展示。

### 2.2 3D/动画/交互的迁移要点（✅）

- 程序化建模 + 批量合并（`bucket(l,s,k,c)` 按 层/扇区/构件/材质分桶）是原型可维护的模块化来源：拆解、开剖、骨架模式都只是可见性/位移过滤，不需重建几何。**迁移时保护 bucket 键与 userData（model/l/s/k/c）不动**，全部位姿动画（fullPose/locatePose/componentPose/originPose + poseCache）依赖这些元数据。
- 连续展示状态机（focus→locate→extract→focus→return→assembled，`flow` 对象）零改动迁移；自动/手动冲突靠 `interact()` holdUntil + rebase 机制，本次未改一行即工作正常。
- 自动脉冲（榫卯/斗拱章的 `pulse`）、热点标注（`positionHotspots` 用包围盒投影）、Canvas fallback 全部逐字保留。

### 2.3 性能与兼容方案（✅）

- 渲染分辨率自适应：WebGL 端 `setPixelRatio(min(dpr,1.5))` + 按需渲染（`dirty` 标记）；fallback 端动态降采样到 ~820k 像素预算 + 质量自调（renderMs 反馈）——都是原型自带，迁移不应破坏。
- 窗口适配：`draw()` 里 `canvas.clientWidth/Height` 驱动 setSize；CSS 侧靠 §3 修复后的 `#mt-view` 绝对定位铺满。两条链路都验证过（修复前 300×150、修复后 548KB 信息量帧）。
- 资源加载：库放 assets、首帧后按需拉取，首屏脚本仅 82KB，冷启动快。

### 2.4 可迁移性分层

**可直接复用到其他交互式数字展品（建筑/机械/文物/科学原理）**：
- 整体文件结构与四文件拆分模板；initMuta/disposeMuta 生命周期包装；id 前缀 + CSS 作用域改造脚本思路；动态资产 import 模式；React 挂载/失败提示样板。
- 「多章节连续导览」骨架：chapters 数据表（title/intro/facts/parts/note/mode/detail） + flow 状态机 + pose 插值系统——章节内容换、机制不变。
- 「整体→定位→抽取→拆解→归位」展示叙事范式。

**属于本案例、换主题必须重写**：木塔几何函数（makeTower/makeDetails/roofFace/bracket 等）、章节文案、配色、热点 labelKeys 映射。

**只有主题无 HTML 时可复用的骨架（⚠ 推导）**：chapters/flow/pose 三层结构 + §1.4 文件模板可作为生成起点；几何按主题重新程序化建模（程序化建模而非贴图模型，是保「结构拆解」能力的关键）。


## 3. 问题复盘与最佳实践

### 3.1 事故一：CSS `#view` 选择器失配 → 塔细节全部丢失（用户反馈驱动，✅ 根因确认并修复）

- **表现**：用户验收“塔的细节都没了”——塔缩在左上角一小块，全尺寸展区的其余部分是空白背景；顶栏/右侧面板/底部章节栏均正常。
- **根因**：id 加 `mt-` 前缀时只改了 HTML 与 JS 引用，**CSS 里 `#view{position:absolute;inset:0;width:100%;height:100%}` 未同步**。canvas 回退浏览器默认 300×150px，整塔被塞进低分辨率小画布，细节必然全糊。失配选择器共 3 个：`#view`、`#loading`、`#hotspots`（`#fff2` 等是 hex 颜色，正则误报需过滤）。
- **修复**：三个选择器同步加前缀 → 重 pack → 宿主 UI「更新并启用」→ 实机复验（帧信息量 404KB→548KB，两帧差异确认动画运行，无失败提示）。
- **提前规避**：id 改名必须用「全量引用检查脚本」一次性产出改名映射（HTML/JS/CSS 三处同步），改名后跑一个自动断言：**对 CSS 中每个 id 选择器，在 body 模板中必须存在同名 id**（本次事后写的一行校验，应前置为必检项）。
- **沉淀为硬规则**：改 id ⇒ 同步 HTML、JS、CSS 三处；CSS 中所有 `#id` 选择器与 DOM id 一一对应校验；canvas/全屏容器的尺寸规则必须在实机验证画布实际像素尺寸，不能只看「页面能打开」。

### 3.2 事故二：错误 daemon 归属与安装确认误判（✅ 事实澄清）

- **表现**：`agh plugins add` 后 CLI 名册已切新 hash，但桌面工作台仍旧版（新 hash 资产 404）。
- **根因**：本机两套 daemon 数据根（CLI `~/.agh` vs 桌面 App Support/AgnesCode/agh）。CLI 名册变化被我误判为桌面已更新，浪费多轮 404 追查；另一次在 UI 上「检查来源」后未等确认弹窗，误把已安装计数变化当作安装成功。
- **解决**：以桌面源树文件内容（是否含 `#mt-view`）为唯一事实标准，重新走 UI「检查来源→更新并启用」全流程。
- **提前规避**：安装/更新验证以**目标端源树内容 + 目标端名册 integrity + 资产 URL 实际 HTTP 200**三重证据为准；不把 CLI 侧状态当作桌面侧状态。

### 3.3 踩过的弯路（不建议再次采用）

- ❌ 候选区装 three.js 的尝试：256KiB 树限制注定失败，且 merge 写入时若同批未写入依赖文件（exhibit.js 被 index.js import）会 E_PACKAGE_STATE 拒绝——大型资源插件直接走 tgz 路径，候选区仅适合小插件。
- ❌ 用 `vm.SourceTextModule` 做语法校验：Node 24 不可用，改用 `node --check`（mjs）+ 剥离 import/export 后 `new Function` 兜底即可。
- ❌ 在宿主源码里 grep 定位 CSP/路由/限制：一次性还行，但耗时大；应把结论沉淀成 Skill 参考文档，后续直接引用。
- ❌ `agh serve --port` 试图起 CLI 端 web 工作台：daemon runtime identity 校验拒绝，行不通。
- ❌ 依赖视觉模型读截图：本会话模型槽不支持图像，OCR 也不在；验收改用 DOM 结构 + 动画帧差 + 资产加载状态三重证据链（此法可靠，应保留）。
- ⚠ 浏览器会话偶发崩溃（CDP closed）：重要流程（如安装对话框）中断后需重走；后续可把关键 UI 流程步骤写死在 checklist 减少来回。

### 3.4 必须沉淀为规则的实践（✅）

1. 迁移前先写「引用一致性校验」清单：id×3处、CSS 类名×DOM、JS 选择器×DOM、动态 import 路径×assets 声明×实际文件，逐项断言后再生包。
2. 宿主适配六件套（见 §1.3）作为固定 diff 模板，不做即出事故。
3. 验收证据链固定为：宿主实机页面打开 + 关键 DOM 文本存在 + 两帧截图差异（动画活着）+ 无失败提示 + 资产 HTTP 200 + 源树内容核对。


## 4. 积分与执行效率优化（定性分析，无编造数值）

### 4.1 本次高消耗点及原因

1. **宿主源码考古（最大头）**：为确认 CSP、/plugins 路由、资产限制、daemon 结构，在两个 ~10MB 单行 bundle 里反复 grep/node 切片，其中两次 node -e 全文扫描超时转后台。原因：无现成参考文档。→ **沉淀结论为 Skill references 后，此成本可归零**。
2. **候选区失败尝试**：受 256KiB 限制的写入尝试多次失败（E_PACKAGE_STATE 因依赖文件同批缺失），又走了 plugin_test 依赖缺失的失败路径。原因：开发前未先探明候选区/安装包两套限制。→ **首装前探明限制即可完全规避**。
3. **daemon 归属误判**：CLI/桌面两套数据根混淆导致 404 追查 + 重复安装流程两轮。→ **按 §3.2 三重证据验收可规避**。
4. **浏览器验证往返**：截图复制靠 lsof 找 artifact 存储路径；数次 inspect 空 query 浪费轮次；浏览器崩溃后状态丢失重走 UI 流程。→ 固化「UI 安装流程 checklist」可减半。
5. **CSS/JS 内联写入工具调用的输出成本**：exhibit.js 52KB 需整段内联进 plugin_helper_write，失败一次重写一次。若直接走 tgz 路径（工作区文件 → pack），写入完全免内联。

### 4.2 有效率的操作（保持）

- 原型一次性解析提取四文件，后链不再重读原型全文；
- 每步静态断言（node --check、选择器交叉校验、id 引用清单）在打包前拦住大部分错误；
- 实机验收以 DOM+帧差+资产状态取证，无需视觉模型也拿到了可靠结论。

### 4.3 重新做一次同类插件的最优路径（⚠ 推导）

```
① 载入 Skill（含本复盘 references：宿主事实文档 + 检查清单）—— 0 考古
② 解析原型 → 四文件 + 宿主六件套适配（固定 diff）→ 自动断言（id/选择器/import/资产四项一致性）
③ 工作区直接 agh plugins pack → tgz → 宿主 UI 安装（候选区仅在小插件时才走）
④ 三重证据验收（源树内容/资产200/实机 DOM+帧差）→ 用户目视确认
```

**必须执行**：②四文件生成与断言、③打包安装、④实机验收。
**仅特定情况**：候选区流程（仅小插件或要求官方审计时）；自动测试 testkit（依赖可用时）；浏览器逐像素视觉对比（有视觉模型时）。
**可省略**：宿主源码考古、CLI 端安装、vm 语法工具、重复 grep 同一文件。


## 5. 插件测试与验收标准

### 5.1 自动化可验证（构建/静态层）

- `node --check` ESM 语法；JSON 可解析；
- 引用一致性断言：CSS 每个未加前缀的旧 id 选择器必须不存在；每个 id 选择器在 body 模板中存在同名 id；JS `$('mt-x')` 引用⊂ body id 集；agnes.client.json 的 entry/styles/assets 与实际文件一一对应；动态 import 路径与 assets 声明一致；
- `agh plugins pack` 成功 + inspectStaged 无 blockers（已含结构校验）；
- 关键能力字面存在：降级渲染器、动画状态机、章节表完整性、版本号字符串。

### 5.2 必须在真实宿主环境验证（不可用构建成功替代）

1. 安装与信任：宿主 UI/目标 daemon 安装完成，名册 phase=ready，integrity 更新；
2. 资产可服务：entry/styles/assets URL 实际 HTTP 200，字节数与包内一致；
3. 页面实机运行：关键 DOM 存在（标题/版本号/章节栏）、初始化提示已消失、无失败提示节点；
4. 画布真实尺寸：**canvas 实际宽高≈容器宽高**（事故一的教训：此检查自动化优先级最高）；
5. 动画活跃：两帧截图字节差异≠0；
6. 交互抽检：章节切换（点击+数字键）、自动/手动切换不互相打架、复位可用；
7. 源树内容核对：目标端安装源树含修复后特征字符串。

### 5.3 交付验收基线

原型还原度（结构/样式/模型/动画逐字迁移，无简化）+ 上述 1–7 全绿 + 用户目视确认 + 版本号可见。**构建通过、tgz 打包成功都不等于验收完成**——本次事故一恰发生在“实机验收一轮通过”之后，因画布尺寸不在当时的检查项里。


## 6. Skill 沉淀与资源复用建议

### 6.1 适用场景与触发

- **触发**：「把（这份）HTML 做成 AGH 插件」「基于 HTML 原型生成插件」「制作交互式数字展品插件（建筑/机械/文物/科学原理）」。
- **前置判定**：原型是否含全局 JS 依赖（importmap/CDN 大库）、是否含 canvas/WebGL、是否含后端逻辑、体积量级；有大型 3D 依赖 → 直接 tgz 路径。

### 6.2 推荐标准执行流程（Skills 化后）

1. 读 references（宿主事实、检查清单、模板）；
2. 原型解析四文件 + 宿主六件套适配（固定 diff 脚本）；
3. 四项引用一致性自动断言；
4. pack → tgz → 宿主安装 → 三重证据验收 → 用户目视确认。

**硬规则（必须遵守）**：逐字迁移逻辑与样式；六件套适配缺一不可；id 三处同步+断言；验收以实机为准；不简化模型不重设计。
**可灵活**：章节主题内容、几何建模、文案配色；React 入口细节；是否走候选区。

### 6.3 应保留的 references / scripts / assets

- **references**：宿主环境事实卡（CSP/路由/限制/双 daemon 坑）；验收清单（§5）；本复盘文档；插件文件结构模板与 package.json/agnes.client.json 样例。
- **scripts**（建议打包进 Skill assets）：① 原型四文件提取器；② CSS 作用域化器（含 `:root`/裸选择器特例修复）；③ id 前缀改名器（HTML/JS/CSS 三处同步）；④ 一致性断言脚本（id×选择器×动态 import×assets）。
- **assets**：木塔案例完整源码（`muta/pkg/**`，786KB）+ tgz 样例，作为结构参照与回归样本；修复前后对照帧（`.dev-verification/`）作为验收教学样例。

### 6.4 主题差异化生成（而非复制木塔）

换主题时保留骨架（文件结构、生命周期包装、chapters/flow/pose 三层、验收流程），重写内容层：几何建模（程序化生成，保拆解能力）、章节表、文案、配色、热点映射、徽章图标。Skill 应把「骨架模板 + 内容层槽位」分开，槽位由新主题填充；设计质量来自骨架的交互与动画机制，差异化来自内容层，两者解耦。❓ 无 HTML 原型、纯主题生成完整展品的效果未在本会话验证，建议作为 Skill 的第二阶段目标先行试点。


## 附录：可复用资源清单（本次全部实物存在）

| 资源 | 位置 | 用途 |
|---|---|---|
| 插件源码（结构模板） | `muta/pkg/`（12 文件，786,686 B） | Skill 结构参照：package.json、agnes.client.json、index.js、exhibit.js、body.js、muta.css、src/index.ts、test/page.test.mjs |
| 安装包样例 | `muta/muta-millennium-1.0.0.tgz`（229,572 B，sha256 b7034fa9…） | tgz 路径回归样本 |
| three.js ESM 提取物 | `muta/pkg/client/assets/three.js`（691,648 B） | 动态资产加载模式样例 |
| 原型四文件提取产物 | `muta/extract/`（style.css/body.html/app.js/three.js） | 提取器输出对照 |
| 宿主验收证据 | `muta/.dev-verification/`（7 张截图，含修复前后帧） | 验收方法教学样例 |
| 复盘文档 | `AGH插件制作复盘-木塔千年.md`（本文件） | Skill 主体参考 |
| 待补脚本 | — | §6.3 ①–④ 四个自动化脚本建议作为后续 Skill 开发任务 |
