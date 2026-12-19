# 最短复现与故障定位

已验收源码：`assets/plugin-source/`。入口 index.js 挂载 DOM body.js，exhibit.js 初始化并动态导入本地 three.js r170；描述符挂载 muta.css；后端入口为纯展示空注册。`assets/prototype/muta-v0.5.html` 是原型真值；`assets/regression/` 仅供回归/溯源，默认不读、不复制到工程。检查分发源码的 SHA256（`source-sha256.json`，AGH 安装时忽略隐藏文件）；源包与原 AGH 验收版一致，本 Skill 未修改其展示逻辑。

## 名称与版本
若要独立 ID，统一改 package.json name、agnes.plugins[].id、agnes.clientDescriptors[].rowId、client/agnes.client.json 的 client.id 与 homeEntries[].id、index.js 注册 ID/titleKey、相关测试与元数据。保留页面内部 mt- DOM 前缀（根容器隔离；如确需并行实例需另行测试）。版本改动时同步 package.json、body.js 顶栏、相关说明与测试；不要盲目全局替换模型或正文。与现有版本冲突先让用户确认更新或独立安装。

## 主要模块
渲染层 WebGL + Canvas fallback；建模层按 l/s/k/c 分桶，makeTower/makeDetails 构建精细构件；状态层 chapters/state；动画层 flow/poseCache/applyPose，依赖构件元数据；交互层拖旋、拾取、热点、键盘与自动导览 holdUntil/rebase；宿主层作用域查询、前缀、生命周期、动态 import。保留这些机制，不重写几何或将三维变为二维静图。

## 故障
- 塔缩角落/细节糊：首先查 #mt-view/#mt-loading/#mt-hotspots 的选择器与 DOM 是否一致、画布实际尺寸；禁止先简化/重建模型。补查 `label for="spread"` 与 `mt-spread` 的对应关系（源包已有这一静态不一致，默认保持源码基准；若用户允许修复，仅改为 `for="mt-spread"` 并复验）。
- 白屏/资源404：先核对实际目标 daemon、名册 hash、声明、入口、HTTP 状态和 CSP；不要重复扫描宿主 bundle 或误装 CLI 端。需重装时按官方 UI 流程走用户确认。
- 动画不流畅/章节跳回：检查 flow、poseCache、holdUntil/rebase、rAF 存活、重复 init；仅修改根因，不替换整套逻辑。
- 测试依赖缺失：源工程 test/page.test.mjs 需要宿主 testkit，不能假称执行通过；可做静态检查后安排目标端实测。帧差只证明变化，不证明内容正确。

## 分发许可
工程源码声明 Apache-2.0，three.js 首部声明 MIT。随工作区和实际分发包加入完整许可文本并核对版权归属/声明；历史 tar.gz 回归样本已不再随 Skill 分发，且未加入新增全文许可，不直接作为正式上架包。禁止将设备路径、凭据、缓存或用户文件打入包。官方发布前确认许可证与 Skill 平台体积限制（木塔包较大），若平台拒绝不得绕过。
