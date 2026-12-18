# 资料包 B：木塔千年插件生成经验（补充篇）

> 承接《AGH插件制作复盘-木塔千年.md》§2（专项方案）与资料包 A（通用规范）。
> 本篇聚焦：完整实现说明、案例资源复用、最短复现路径、专项质量标准、分发安全检查。
> 标注：✅ 实测验证｜⚠ 推导建议｜❓ 待验证。配套资源见 `packB-resources.zip`。

## B1. 最终插件完整实现说明（以修复验收版为准，✅）

### 工程结构与模块依赖

```
muta-millennium@1.0.0
├─ package.json            # agnes 元数据：provides["ui"]、clientDescriptors、中英文 displayName/summary
├─ src/index.ts             # defineAgnesPlugin 空注册（纯展示型）
└─ client/
   ├─ agnes.client.json    # entry=index.js；styles=[muta.css]；assets=[body.js,exhibit.js,assets/three.js]；homeEntries（secondary）
   ├─ index.js   (1.9KB)   # React 入口：innerHTML(body.js) → initMuta(root) → 失败提示；卸载 disposeMuta+remove
   ├─ body.js    (4.8KB)   # DOM 模板串（mt- 前缀 id，v1.0.0 顶栏）
   ├─ muta.css   (29KB)    # 作用域化样式（.muta-root；#mt-view 铺满；dvh→%；含两处段中特判修复）
   ├─ exhibit.js (51.9KB)  # 运行时：initMuta/disposeMuta + 木塔全部逻辑
   └─ assets/three.js      # r170 ESM（691,648B，MIT）
```
依赖链：index.js → exhibit.js → (动态) assets/three.js；index.js → body.js；样式由 agnes.client.json styles 挂载。

### exhibit.js 内部机制（迁移时逐字保留的分层）

1. **渲染层**：WebGLRenderer（dpr≤1.5、SRGB、ACES 書曝光 1.18）+ canvasRenderer 降级（软件光栅、深度边缘增强、动态降采样 ~820k 像素、质量自适应）；正交相机。
2. **建模层**：程序化几何，按 层 l/扇区 s/构件 k/材质 c 分桶（bucket）；基础件 box/cyl/oct/beam/patch/roofFace；塔体 makeTower（八面台基、5明4暗、首层重檐、平坐栏杆、门窗基、双槽柱网、斗拱、塔刹）+ 特写 makeDetails（铺作/顶层屋架/榫卯，含真实凹口卯）。
3. **状态层**：state（章节/模式/楼层/构件/视角/缩放/拆解间距）+ chapters 七章表（含 facts/parts/note/detail）。
4. **动画层**：flow 状态机（focus→locate→extract→focus→return→assembled）+ 位姿系统（fullPose/locatePose/componentPose/originPose，poseCache 缓存）+ applyPose 插值（位置/透明度/高亮/相机中心/尺寸/俯仰）。
5. **交互层**：指针拖旋/Shift平移/滚轮缩放/拾取选件；章节/模式/楼层按钮；键盘 1-7/Esc；自动导览（holdUntil 交互暂停 + rebase 无突变续接）；热点 positionHotspots（包围盒投影 + 防重叠）。
6. **宿主适配层**（本灰新增）：__mutaDoc 作用域查询、mt- id、rAF 存活守卫、keydown 命名移除、playTimer 清理、动态 import three。

### 关键数值（复现质量基准）

tgz 229,572B；index bundle 82,486B；CSS 390 条规则；34 个 id；JS 50 处 id 引用；6 处 CSS id 选择器（含 #mt-view 铺满 = 事故一修复点）。

## B2. 可直接复用的案例资源（内置资产 vs 触发生成）

### 作为木塔 Skill 内置资产（直接随包分发，触发时零生成成本）

| 资源 | 内容 | 不变理由 |
|---|---|---|
| `plugin-source/**`（完整工程） | 修复验收版 12 文件 | 视觉/模型/动画/交互真值；默认复现直接用它 |
| `muta-v0.5.html` | 原始 HTML 原型（含 base64 three.js） | 提取流水输入 + 设计基准；个人化修改时才重走 |
| `extract/` 四段产物 | style/body/app/three 提取物 | 流水输出真值参照（回归样本） |
| `muta-millennium-1.0.0.tar.gz` | 安装包样例 | tgz 路径回归基准；sha256 b7034fa9…
| 验收截图 7 张 | 修复前后帧、实机运行、对话框 | 教学样例 + 视觉对照参考 |
| 第一阶段复盘 + 资料包 A/B 文档 | 经验文档 | Skill 主体参考 |

### 触发后动态生成/修改（不进内置包）

- 新的版本号/包名（若用户要求个人化命名/独立插件身份）；
- 用户个性化修改：文案、配色、章节内容、几何 → 在 body.js/exhibit.js/muta.css 上做局部修改（修改后必须重跑 check-references + 重打包）；
- 用户环境的动态路径：tgz 输出位置、宿主 UI 安装步骤里的本地路径。

### 必须保持不变（质量红线）

几何函数集与批桶键（l/s/k/c）、位姿/状态机、材质 palette、动画时序、六件套适配、check 断言 0 违规。
### 允许调整（需用户明确要求）

顶栏版本号文本、displayName/描述、章节文案/事实卡、热点映射 labelKeys、配色变量、构建产物的包名 hash（因内容而异）。

## B3. 最短生成与复现路径

### B3.1 默认复现（用户：「帮我制作一个木塔千年插件」且无个性化要求）——⚠ 推导，待一次真实复现验证

1. **直接使用内置源码，不重新生成 HTML**（原型已在包内，生成即浪费）；
2. 仅需动态调整两件事：① tgz 输出路径（用户工作区）② 若用户要求独立身份，替换包名/版本（默认建议保持 muta-millennium@1.0.0 名义重建自己的安装包，或询问）；
3. 流程：复制 plugin-source →（可选改包名/版本）→ check-references（应 0 违规）→ `agh plugins pack` → 新 tgz → 宿主 UI「从来源安装」→ 三重证据 → 用户目视。预计 5-6 步，无任何代码生成。
4. 历史安装包仅供回归参照，不直接用于正式安装。生成的应是用户自己的插件——若用户要求独立包名/更新通道，必须改 package.json 名字后重 pack（重新打包后的新 hash 名册/更新走用户自己的版本链，不依赖原制作环境）。

### B3.2 个性化修改路径（用户改文案/配色/章节）

plugin-source 局部修改（body.js 文案、muta.css 变量、exhibit.js 章节表）→ check-references → pack → 宿主 UI 更新。不重走提取流水。若用户改「结构/几何」级需求：建议回到 v0.5 原型改后重走流水（保持 HTML 单一真值源），而不是直接改插件产物。

### B3.3 何时不该直接复用

- 用户明确要求「不同主题的塔/建筑」→ 走资料包 A 的模板+流水路径，仅复用骨架/机制（chapters/flow/pose）不复用木塔内容；
- 用户要求接入后端/持久化 → 纯展示骨架不适用，按 A1.1 类型表扩展。

## B4. 木塔千年专项质量标准（验收清单）

### 视觉/模型红线（✅ 以 v0.5 为真值）

- 八角台基+首层重檐+五明四暗+平坐栏杆+门窗基+双槽柱网+瓦垄起翘屋面+塔刹——肉眼可辨层级 ≥9；
- canvas 铺满中间展区（实际尺寸≈容器尺寸，事故一专项）；两帧差异（环绕动画）；
- 材质色调：暖木色系 palette（wood/woodDark/red/plaster/tile/gold/bronze），ACES 色调映射。

### 专项验收清单（在 A5.3 通用清单之上加检）

1. 七章循环：整塔环绕→定位高亮→抽取展开→构件解读→归位，无跳变；自动导览不停顿在某一章；
2. 拆解滑块：明暗层分离、榫卯/斗拱/屋架特写逐层拆解可动；
3. 交互：拖旋/缩放/Shift 平移/点击选件高亮+右侧说明、1-7 直达、Esc 关闭弹窗；手动后顶栏变「○ 自由观察」、再点恢复「◉ 自动探索」；
4. 降级：WebGL 不可用时 Canvas 模式可渲染（「轻量三维 · Canvas」状态文本）；
5. 窗口适配：拖拽窗口尺寸时布局不裁切、底部七章节栏不溢出、右侧信息面板不遮挡塔身主体；
6. 热点标注随章节切换正确出现且不重叠。

### 禁止作为验收依据

构建成功/页面打开/帧变化**都不足以**证明高质量复现——必须逐项过专项清单 + 用户目视确认（事故一即发生在首轮验收通过后）。

## B5. 官方案例分发与安全检查

### 许可证（✅ 已核）

- three.js r170：**MIT**（内置文件首部带原始版权声明，分发需保留该声明——本包未剷除）；
- 插件自身代码：Apache-2.0（package.json license）；
- 引用链接（清华/数字科技馆/MDPI/力学所等）为外链，随展品说明弹窗展示，非分发依赖。

### 隐私与环境依赖排查（✅ 已检）

- 源码无本地绝对路径（提取/命名脚本产物均相对路径）；无密钥/凭据/个人目录；tgz 内无缓存/日志；
- 不依赖本机制造环境：唯一环境依赖是宿主自身（agh pack/安装），无路径硬编码；
- 内容声明：模型为公开资料再创作的科普示意（原型自带免责文案在弹窗内，保留）。

### 其他用户通过 Skill 生成/安装需满足（⚠）

1. 运行有 `agh` CLI 的 AgnesCode 宿主；2. pack 可执行（Node ≥24）；3. 安装走宿主 UI，**用户确认「安装并启用/更新并启用」**（Skill 不得代替用户做信任决策）；4. 若其宿主禁 WebGL：仍可装，自动降级 Canvas 模式。

### 分发清单

packB 携带：plugin-source（12 文件）、v0.5 原型、extract 四段、tgz 样例、验收截图、LICENSES.md、两份复盘文档。不含：node_modules、临时验证产物（/tmp）、本机 daemon 数据。

---

## 附：资料包 B 资源清单（见 packB-resources.zip）

| 文件/目录 | 用途 |
|---|---|
| `plugin-source/**` | 修复验收版完整工程（结构/模型/动画真值） |
| `prototype/muta-v0.5.html` | 原始 HTML 原型 |
| `prototype-extract/**` | 四段提取产物（流水输出真值参照） |
| `assets/regression/build/muta-millennium-1.0.0.tar.gz` | 安装包样例（回归基准） |
| `verification/*.png` | 修复前后验收截图（教学样例） |
| `LICENSES.md` | 许可证说明 |
| `AGH插件制作复盘-木塔千年.md` | 第一阶段复盘全文 |
| `资料包B-木塔千年插件生成经验.md` | 本篇 |
| `docs/FILE-MANIFEST.md` | 文件用途清单 |

