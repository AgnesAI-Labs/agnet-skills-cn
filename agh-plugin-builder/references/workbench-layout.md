# 工作台/看板：宿主容器几何适配
适用于用户要求占满主内容区、固定侧栏/顶栏或主区独立滚动的界面。HR 工作台 v0.3.1/0.3.2 有历史修复证据；品牌台为迁移建议，通用骨架未在 AGH 实机复验。

## 先定位，而非先改 CSS
1. 检查真实目标页的插件根、宿主 wrapper、可用内容区及 computed width/max-width/padding/height/overflow；测量实际宽度与滚动祖先。确认是否是历史 `.home-page.home-page-plugin` 包装约 920px 的限宽，还是插件自身布局。
2. 如仅需要宽度，不锁定高度；如需要固定栏，确认 `.home-page-host` 滚动、sticky 的最近 overflow 祖先及百分比高度是否可解析。根 `overflow:hidden` 可能令 sticky 无效。不能仅根据选择器存在认定生效。
3. 确认当前宿主允许局部 class 适配；不修改宿主文件、默认全局规则、其他插件，不绕过安全策略。无匹配 wrapper 时保留正常布局并报告，不猜选择器。

## 实现方式（可选模板）
挂载时在最近 wrapper 添加插件唯一 class，例如 `my-plugin-full-bleed`；卸载移除。模板 `assets/panel-skeleton/client/index.js` 内有注释示例，须根据实际页面/项目名启用并保证生命周期内清理（多个实例共享 wrapper 时用引用计数）。样式放已声明 CSS 文件：
```css
.home-page.home-page-plugin.my-plugin-full-bleed {
  width:100%; max-width:none; margin-inline:0; padding-inline:0;
}
```
该规则是唯一有意跨根的 scoped-by-class 例外；不允许作用域脚本给它加插件根后代前缀。保留内部正常 padding 与栅格。历史层叠机制支持该方式，当前计算样式为准。避免内联 style、`:has()` 或全局 !important 兜底。

固定栏时另建立相对高度链路：wrapper → React mount 容器 → 插件根 → App 壳 → 内容区 → main；`height:100%`、`min-height:0`、`min-width:0` 依实际结构设置。App 壳和内容区采用合适 flex/grid；main `flex:1;min-height:0;overflow-y:auto`，固定栏置于滚动区之外，不靠 sticky 跟随宿主滚动。根可 overflow:hidden，但浮层须在插件边界内可用。若百分比高度不成立，先查宿主高度链路；不得猜固定高度/100vh；必要回退须实测可用高度并明确记录。小窗按需求保留退化行为。

## 验收（实际宿主为准）
- 宽窗口、窄窗口、矮窗口：对照原型，宽度接近期望可用内容区，无非预期左右空白或横向溢出；保留内部留白。
- 固定栏：长内容滚动时 main.scrollTop 改变，外层不发生非预期滚动，侧栏/顶栏 rect 保持稳定，侧栏底部卡片可见或其导航区按设计独立滚动。
- 抽屉/弹窗/遮罩在正确区域内，键盘/焦点与操作正常；切换其他插件后专属 class 已清除。
- 可使用真实宿主 CSS/tokens + 实际插件模块构建复现页辅助定位，但它不是实际安装页。无法访问实机时说明未验证，不因复现页成功宣称交付成功。

## 已有实测补充与适用分支（2026-12）
HR 诊断中的旧宿主宽度行为在新版变化；历史 `--chat-content-width:57.5rem`，还存在 `min-width:min(100%,28rem)`、`margin-inline:auto` 和 `padding-inline:var(--s32)`。普通 `.home-page` 的 max-width 规则并非最终生效限宽；以 computed CSS 为准。A/B 复现记录表明只修 overflow 或只修高度都不够，固定栏工作台必须验证整条高度链路。侧栏 `height:100%` 若相对于整个长文档，底部卡片会被推远。 

- 仅全宽：使用上面的 width 专属 class 规则，不强制高度锁定。
- 全宽且固定栏：同时启用与实测 DOM 匹配的 wrapper 高度、mount/root/App/内容区高度或 flex 链路。内容区需要 `min-height:0`、`min-width:0`，主区是唯一业务纵向 scrollport（设计需要独立侧栏导航时允许其内滚动）。
- 展品/沉浸页：按画布实际尺寸决定是否 full-bleed；简单卡片允许宿主居中。禁止把宿主私有 DOM 当成永久 API。
- 选择器由 `host.closest('.home-page.home-page-plugin')` 定位；非匹配或无权限时不要修改宿主。专属 class 应在挂载时添加、卸载时清理；多实例同 wrapper 须引用计数，不覆盖已存在的同名 class。样式必须放入描述符声明的 CSS，不运行时创建 style 节点；避免把历史 `@layer app` 层叠行为当作版本保证。

## 8 项实机验收协议（HR 机制同构且固定壳时启用）
1. 包装层无非预期纵向滚动：记录 clientHeight/scrollHeight，尝试 scrollTop 并确认实际滚动归属（允许舍入误差；非固定壳不用此断言）。
2. 主区滚动前后侧栏/顶栏 rect 稳定；若可截图，静态区域像素对比为辅，忽略动态内容或光标差异，不能机械要求全区域 0%。
3. 侧栏底部卡片按设计在初始视口可见；矮窗允许明确设计的内部导航滚动，不能丢失操作入口。
4. 长内容 main.scrollHeight > clientHeight，实际滚动后 scrollTop 改变；短内容不要求滚动。测试页面不得假造业务数据。
5. 抽屉、弹窗、遮罩在插件预期区域内，关闭、键盘及焦点正常。
6. html/body/包装层/mount/root/App/main 无非预期横向溢出（测 scrollWidth/clientWidth，允许正常像素取整；明确设计的表格内横滚除外）。
7. 矮窗口（可用主区约 600px 高）及窄窗口验证可用性；无法达到该尺寸时记录实测值与限制。不能用固定像素高度掩盖问题。
8. 切到其他插件页再切回：专属 class 与监听/observer 正确清理并重新挂载，其他插件无样式污染。

证据记录：当前版本、真实目标页、命中 DOM、宽高/滚动数值、前后截图或用户目视、通过/不通过/不适用/未验证。真实宿主不可访问时可做真实 style.css/tokens.css + 实际模块的复现页（经允许），但只记录为复现证据。诊断-only 请求不创建候选或修改代码。
