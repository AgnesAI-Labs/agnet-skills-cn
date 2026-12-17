# 资料包 A：通用 AGH 插件制作经验（补充篇）

> 承接《AGH插件制作复盘-木塔千年.md》（已总结的内容不再重复，仅在必要时引用其 §编号）。
> 标注：✅ 本会话实测验证｜⚠ 经验推导建议｜❓ 待验证。本篇为文档，配套资源见 `packA-resources.zip`。

## A1. 通用制作流程与能力边界

### A1.1 五类插件的前置决策表（✅ 为本次实测、其余为规范推导 ⚠）

| 类型 | 触发特征 | 后端 | 需要考虑 | 本次实证 |
|---|---|---|---|---|
| 纯展示型（页面即全部） | HTML 原型、无后端需求 | 不需要（`apply(){}` 空） | clientDescriptors + homeEntries；大依赖内置资产；页面生命周期清理 | ✅ 木塔千年即此类 |
| 工具型 | 需要模型可调用的工具 | `defineTool`（isReadOnly/replay/approves 合规） | 元数据安全声明（写入类 replay:'never'）；工具 schema | ⚠ 由作者规范推导 |
| 面板 + 服务型 | 页面需要读写数据 | `ctx.services.register`（scope:'profile'）+ OwnedStore（capabilities.store） | 服务名小写点分段；effect 需 operationId 幂等链 | ⚠ 模板代码自带，未实测 |
| 工作台型 | 业务标签/操作 | `agnes.application.workbench` 声明 | 标签/操作/场景声明约束 | ❓ 未验证 |
| 数据持久化型 | 需跨会话保留数据 | OwnedStore（绑定 owner/profile，非任意路径） | 工具与页面共享同一 store；事务同步 | ⚠ 模板自带，未实测 |

**通用规则（适用于所有类型）**：package.json `files` 必须覆盖全部声明文件；`peerDependencies.react`；metadata 含中英文 displayName/summary/description；描述符里的 entry/styles/assets 必须真实存在（inspectStaged 会拒）。

### A1.2 平台通用 vs 案例特有（防止把 3D 特例误写进通用规范）

**平台通用（已验证）**：候选区/安装包两套尺寸限制；CSP 无内联脚本；同源 `/plugins/<pkg>/<hash>/` 资产路由；npm pack + esbuild bundle 的 pack 流程；宿主 UI「从来源安装/更新」流程；双 daemon 归属坑；三重证据验收。
**仅属 3D 展品类**：动态 import 资产、rAF 生命周期守卫、canvas 尺寸验收、帧差验证、降级渲染器。→ 通用 Skill 中归入「重型交互原型」分支，不作为所有插件的必检项。

### A1.3 阶段门（每一阶段通过才进入下一阶段，防止循环）

① 规范载入 → ② 原型体检（结构变体/依赖盘点）→ ③ 拆分+适配 → ④ 四项一致性断言 → ⑤ pack → ⑥ 安装 → ⑦ 实机验收 → ⑧ 用户目视。失败则回退到最近一个阶段门重试（最多一次），再失败上报而非继续尝试（与复盘 §3 停止条件一致）。

## A2. HTML 原型生成与迁移规范（面向 GPT 侧原型生成的倒推约束）

### A2.1 原型阶段必须满足（迁移前就应做到，✅ 实测这些点直接决定迁移难度）

1. **单一段落结构**：唯一 `<style>`、唯一 `<script type="module">`、body 内零内联脚本（宿主 CSP 禁内联，提取器也会拒绝多 style 段）。
2. **大型 JS 依赖用 importmap data-URI 内嵌**（如 three.js）：可被脚本无损提取为独立 ESM 资产；用外部 CDN 会造成运行时外联依赖与 CSP 风险。
3. **页面容器自主铺满**：根容器 `height:100%`（非 100dvh/100vh），子层用 grid/flex 撑满；不依赖 `body`/`html` 全局样式作为布局前提（迁移后 body 是宿主页面）。
4. **DOM id 用项目前缀**（如 `mt-view`），CSS 用 `#mt-view` 同名选择器——从源头消除事故一。若无法改，迁移脚本必须三处同步+断言（A3）。
5. **样式不泄漏**：不写裸 `body{}`/`html{}`/全局 `button{}`；变量定义在展品根容器上而非 `:root`；作用域化后 `:root` 规则会失效（本次实测两处裸 `:root` 需特判修复）。
6. **动画可停**：rAF/定时器/全局监听集中在可导出的单入口内，预留「存活守卫」插入点。
7. **不牺牲质量**：以上是结构约束，不是视觉约束——原型仍是完整视觉基准（1MB 级、包含全部细节），迁移阶段逐字保留。

### A2.2 推荐做法（⚠ 降低迁移成本但非强制）

- 交互逻辑全部包在 module 脚本内、不依赖 window 全局变量名；`matchMedia` 等浏览器 API 集中一处；
- 降级渲染（Canvas 2D）在原型期就写好；
- 资源（字体除外）不外链；
- 留一个「版本号」DOM 文本，便于版本核对。

### A2.3 明确留给迁移阶段的适配（原型不必处理）

CSS 作用域化（.muta-root 前缀）、DOM 查询限定根容器、React 挂载/卸载包装、动态资产 import 改造、`dvh→%` 改写、卸载清理。这些是宿主适配六件套（复盘 §1.3），原型阶段做了反而不利于独立预览。

### A2.4 迁移保真规则（✅）

逐字迁移为默认；仅六件套适配 + 版本号属允许改动。任何「顺手重构/简化」都违反验收基线；修改前后用提取器比对函数体集合是否一致。

## A3. 通用模板与自动化脚本

### A3.1 工程模板（`packA-resources/templates/plugin-skeleton/`，✅ 由木塔工程抽象，已保留原样）

```
plugin-skeleton/
├─ package.json           # agnes.plugins/ui 能力 + clientDescriptors + 中英文 metadata
├─ src/index.ts           # defineAgnesPlugin 入口（按插件类型补 tools/services）
├─ client/agnes.client.json # entry/styles/assets/homeEntries 模板
├─ client/index.js        # React 挂载：innerHTML 注入 + init/dispose + 失败提示
├─ client/app.css         # 已预作用域化（.sr-root）
├─ client/app-body.js     # DOM 模板串
├─ client/app-runtime.js  # 展品运行时（initApp/disposeApp 包装）
└─ test/page.test.mjs     # 静态结构断言测试
```
骨架内 `index.js/app-runtime.js` 直接可复用（与木塔同构，换名 `muta→app`）；`app-body/app.css` 是占位，替换为新主题产物。**不把木塔内容固化进骨架**——canvas 铺满等已放入 app.css，是通用展品需求而非木塔专属。

### A3.2 四个脚本（状态如实标注）

| 脚本 | 职责/输入/输出 | 状态 |
|---|---|---|
| `extract-prototype.mjs` | 单文件 HTML → style.css + body.html + app.js + assets/*.js（importmap data-URI 解码）+ extract-report.json。输入：--html --out | ✅ 本会话逻辑落地为脚本，已在木塔 v0.5 上验证：产物与原会话提取物一致 |
| `scope-css.mjs` | 选择器全量加 `.sr-root` 作用域；特判 `:root`→`.sr-root`、`html`→根、body 尾随规则、@media 递归。输入：--css --scope | ✅ 同上，逐字节对齐本次修复后 muta.css |
| `rename-ids.mjs` | DOM/JS/CSS 三处同步 id 加前缀（事故一的机器化预防）。输入：--prefix --body --js --css | ✅ 在木塔四文件上验证：#mt-view 等 6 处替换与本次人工修复一致 |
| `check-references.mjs` | 四项一致性断言：旧 id 残留、CSS id↔DOM id、JS `$('x')`⊂DOM id、动态 import↔assets 声明↔文件存在、版本号存在。exit 1 即拒绝打包 | ✅ 在修复后木塔工程验证通过（0 违规），在旧版工程正确报出 6 处违规 |

**调用顺序**：extract → rename-ids → scope-css → check-references → pack。前两步幂等可重跑；check 不过禁止进入打包。
**仍需模型判断**：原型结构变体（多 style/内联脚本）的预处理、依赖是否内置、六件套中动态 import 改造、文案与元数据填写、异常渲染方案的取舍。
**适用条件**：脚本均假定单 style + 单 module 脚本 + data-URI 依赖结构；变体时脚本拒绝并提示，交模型处理后再重跑。

## A4. 积分节省与异常处理

### A4.1 禁止再做的重复消耗（复盘 §4 已列根因，这里收敛为可执行规则）

1. **不重复读取大文件**：宿主规范一次性写进本资料包 references，后续直接读文档不 grep 宿主 bundle（本次最大头）；原型文件只解析一次，产物落盘后续读产物。
2. **不重复生成代码**：工程骨架/包装器/测试从模板复制，只替换主题产物；同一脚本失败重跑不超过 1 次，且仅在与错误原因对上时。
3. **不误判安装状态**：安装/更新验收固定三重证据（目标端源树内容特征串、名册 integrity、资产 URL HTTP 200），任一不符不算成功；禁止把「已安装计数变化」「CLI 侧状态」当作桌面侧安装成功。
4. **阶段门制**：每阶段最多一次回退重试，二次失败即停并上报当前证据，避免无限排查循环。

### A4.2 常见问题排查顺序（可直接执行的决策流，✅ = 本次实战验证）

| 症状 | 优先检查 | 修复顺序 | 停止条件 |
|---|---|---|---|
| 白屏/页面空 | ① JS 控制台错误 ② entry JS import 链（`/plugins/` 200?） ③ 描述符 entry 路径 | 修断链/修声明→重 pack→重装 | 资产全 200 且 DOM 根节点存在 |
| 画布尺寸异常/模型缩在角落（本次事故一） | ① canvas 实际宽高 vs 容器宽高 ② CSS 中 canvas 选择器是否命中 | `check-references` 断言 id→修复选择器→重 pack→宿主 UI 更新→实机复测画布像素 | 画布宽高≈容器宽高（自动化优先级最高项） |
| 模型细节丢失 | 先区分「画布小」vs「几何被简化」——比对提取器产物函数体集合与原型一致 | 若几何在包内一致则属尺寸问题，回到上一行 | 函数体集合一致且画布尺寸正常 |
| 动画失效 | ① rAF 是否存活（卸载守卫是否误杀） ② state 机是否被多次 init ③ dirty 标记 | 仅修守卫/初始化调用点 | 两帧差异≠0 且控制交互正常（帧差仅辅助证据） |
| 资产 404 | ① URL 是否目标 daemon 的 integrity ② 是否双 daemon 归属误判 ③ assetPreparations 未刷新（重开页面/重装触发） | 核对 hash→以源树内容为准重走安装 | 三重证据全绿 |
| 安装失败 | inspectStaged blockers 提示的缺失文件/超限 | 按 blockers 补齐后重 pack | UI 安装对话框出现且完成 |
| 更新后仍旧版 | ① 源树特征串（如 `#mt-view`） ② 名册 integrity ③ 「检查来源→更新并启用」是否走完 | 以源树为唯一事实，重走 UI 更新 | 源树含新特征且资产 200 |

### A4.3 验收分层（严禁用前一层替代后一层）

静态检查（脚本断言，免积分）→ 构建检查（pack 过 + inspect 无 blockers）→ 安装检查（三重证据）→ 实机功能验证（DOM/交互/画布尺寸/无失败提示）→ **用户目视验收**（视觉质量只能由用户确认；帧差仅证明画面在变，不能证明动画正确或视觉达标——事故一即发生在实机验收通过之后）。

## A5. 通用兼容性与验收规范

### A5.1 已验证的平台事实 vs 需按环境重确认（避免硬编码）

**本环境已验证（可作为默认假设，但 Skill 运行时应轻量复查）**：Node ≥24 运行 `node --check`；macOS + AgnesCode 桌面 App；CLI `agh` 位于 App 资源目录；宿主 Web 同源资产路由与 CSP（`script-src 'self' 'wasm-unsafe-eval'`）；npm pack 打包链路。
**必须按环境重确认**（Skill 里写成启动检查，不写死）：`agh` CLI 的实际位置与版本；目标 daemon 归属（先 `agh api clientModules.list` 探测再安装）；候选区/安装包限制数值（随版本演进可能变化）；plugin_test 依赖可用性（本次离线 npm 环境不可用，故该路径未走通——不要默认它可用）。

**Skill 内置环境检查（轻量，⚠）**：① `which agh || ls <候选路径>` ② 探测 web-port/名册 ③ 检查 Node 版本。失败时不硬编码绕过，报告缺口。

### A5.2 权限与安全环节

- 安装包来自本地 tgz 时，宿主 UI「安装/更新并启用」需用户确认（本会话实际经过「安装「木塔千年」/更新并启用」确认弹窗）；CLI `plugins add --yes` 适合开发自装，官方分发场景应引导用户走 UI 确认。
- tgz 里不得含本地绝对路径、密钥、缓存；npm `files` 白名单控制包内容（本次 packlist + SECRET_FILE 检查已验证有效）。
- Skill 不应替用户执行信任决策：安装、信任、启用环节如需确认，停下来让用户操作。

### A5.3 通用验收清单（Skill 用，按插件类型裁剪）

必检（全类型）：check-references 断言 0 违规；pack 成功无 blockers；宿主安装三重证据；页面关键 DOM 存在；无初始化失败提示；版本号可见；卸载后无残留（全局监听/定时器清理）。
重型交互类加检（⚠）：画布实际像素尺寸≈容器；两帧差异；章节/交互抽检；降级路径可用。
用户终验：目视确认视觉质量——此环节不可自动化替代。

---

## 附：资料包 A 资源清单（见 packA-resources.zip）

| 文件 | 用途 |
|---|---|
| `templates/plugin-skeleton/**` | 通用工程骨架（由木塔工程抽象去专题化） |
| `scripts/extract-prototype.mjs` | 原型四段提取器（✅ 已验证） |
| `scripts/scope-css.mjs` | CSS 作用域化器（✅ 已验证） |
| `scripts/rename-ids.mjs` | id 三处同步改名器（✅ 已验证） |
| `scripts/check-references.mjs` | 四项一致性断言（✅ 已验证） |
| `references/host-facts.md` | 宿主环境事实卡（本次源码考古结论，免重复探索） |
| `references/migration-checklist.md` | 六件套适配 + 阶段门 + 停止条件清单 |
| `AGH插件制作复盘-木塔千年.md` | 第一阶段复盘全文 |
| `资料包A-通用AGH插件制作经验.md` | 本篇 |
| `docs/FILE-MANIFEST.md` | 全部文件用途清单 |

