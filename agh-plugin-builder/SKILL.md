---
name: agh-plugin-builder
name_ar: "باني إضافات AGH"
name_zh: AGH 插件制作
description_ar: "باني إضافات عام الغرض لـ Agnes Harness (AGH / Agnes Code)، يغطي إنشاء الإضافات، وترحيل نماذج HTML الأولية، والتخصيص، واستكشاف الأخطاء. يُستخدم عند بناء إضافات AGH، أو مناضد العمل، أو أدوات سطح المكتب، أو لوحات المعلومات، أو تحويل HTML إلى إضافات، أو إصلاح الإضافات القائمة."
description: General-purpose plugin builder for Agnes Harness (AGH / Agnes Code), covering plugin creation, HTML prototype migration, customization, and troubleshooting. Use when building AGH plugins, workbenches, desktop tools, dashboards, converting HTML into plugins, or fixing existing plugins.
description_zh: 面向 Agnes Harness（AGH / AgnesCode）的通用插件制作、HTML 原型迁移、定制与故障修复。用户要求创建 AGH 插件、工作台、桌面工具、数据看板、将 HTML 转成插件或优化现有插件时使用。仅要求普通网页或独立 HTML 时不自动安装插件；木塔千年固定案例优先使用对应专属 Skill（若已安装）。
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
author: agnes
version: "0.3.2"
tags:
  - agh
  - plugin
  - agnes-code
  - html
  - migration
examples:
  - "Build an AGH workbench plugin for inspecting local logs"
  - "Migrate this standalone HTML page into an AGH plugin"
  - "Fix layout and asset loading issues in an existing AGH plugin"
examples_zh:
  - "创建一个用来查看本地日志的 AGH 工作台插件"
  - "把这个独立 HTML 页面迁移成 AGH 插件"
  - "排查并修复现有 AGH 插件的布局和资源加载问题"
examples_ar:
  - "ابنِ إضافة منضدة عمل AGH لفحص السجلات المحلية"
  - "رحّل صفحة HTML المستقلة هذه إلى إضافة AGH"
  - "أصلح مشكلات التخطيط وتحميل الأصول في إضافة AGH قائمة"
---

# AGH 插件制作（v0.3.2）

目标：交付能实际使用、符合用户要求、可安装且稳定的插件；不是普通网页、静态演示或伪功能。优先保证功能与设计质量，其次用成熟资产降低重复消耗。所有相对路径均相对于本 Skill 根目录；工作输出放在用户工作区，不改 Skill 原件。

## 执行顺序

1. **判断任务与能力**。已有 HTML 则直接进入原型体检；已有插件则先定位问题、局部修改；新需求先确定用途、用户工作流、真实数据来源、交互及是否需持久化、服务、工具调用。只在核心需求或权限边界不明确时询问。用户仅要求诊断时只读取证，不写入、打包、安装或发布。功能型工作台按需读 `references/task-patterns.md`，确定数据口径、保存、会话联动和反目标；不把案例中的业务偏好强加给其他用户。阅读 `references/prototype-design.md` 与 `references/plugin-types.md`。工具、服务、工作台分支先读当前宿主作者规范，不套用纯展示模板。明确真实能力和待接接口，不编造成功状态。涉及服务/工具/MCP/外部网络/持久化或跨会话数据时，先读 `references/service-data-boundaries.md`，在写业务前核实执行位置、能力、权限、数据归属及读写闭环；不假设页面能发 POST、调用模型/MCP 或自动发会话消息。仅做必要且获准的最小验证。已有插件修改先读 `references/revision-safety.md`，取得完整可编辑源码、保护上一版及必要数据；无可靠源码则停止，不能 scaffold 后猜测重写。
2. **原型阶段**。界面型新插件先生成可独立打开的完整 HTML，含主要交互、合理的真实或明确标记的示例数据。确认后迁移；用户明确要求直接交付插件且需求充分时可自主完成原型检查，无需机械重复确认。无界面工具不必生成 HTML。按 `references/prototype-design.md` 与 `references/html-migration.md` 执行。原型已经确认时禁止重新设计、减少模块或简化交互。已有确认原型的迁移或已有插件修改必须建立功能清单（页面、入口、交互、数据/服务及验证结果，按实际需求裁剪），使用 `assets/checklists/feature-inventory.md`；未获授权不得删减已确认功能。
3. **轻量环境检查**。读取 `references/host-facts.md`；用当前可用 CLI/作者规范确认版本、目标宿主/daemon、安装途径与限制。历史实测值不当作永恒规则。在任何大文件写入前读 `references/execution-budget.md`，程序统计 UTF-8 文件大小与总量，选择合规候选区或工作区 pack/tgz 路径；单文件 >30 KiB 或预计总量 >100 KiB、存在大依赖或需要反复转录大段代码时，优先经当前官方允许的 pack 路径。这是成本预警而非硬限；审核必需或策略拒绝时不得绕过。候选区同一写入失败两次即停，核对是否应改走合规 pack；不得为绕限制反复切片/base64。无宿主则交付源码/可构建产物并说明无法安装验证。
4. **工程化**。纯前端面板优先复制 `assets/panel-skeleton/`（参考骨架，必须填充）；同类原型可复用 `scripts/` 中脚本，按 `references/html-migration.md` 判断适用范围。先正确声明样式资源（styles，描述符相对路径，优先 ./app.css）；不得自行运行时注入 style 兜底。只修改必要的宿主适配：作用域、资源声明、容器几何、生命周期、配置与版本。工作台/看板需要全宽或固定侧栏时先读 `references/workbench-layout.md`，检查实际宿主包装层与滚动祖先，再选择专属 class 和高度链路，不全局修改宿主。只修宽度时不锁高；若固定栏问题同构，不单独修 overflow 或高度而遗漏整条链路。其他类型使用当前官方规范及真实接口。既有插件修改按 revision-safety 的基准校验、允许变更范围及完整候选读回执行；baseHash 不代表新 scaffold 继承源文件，不允许模板覆盖业务实现。删除等操作按当前审批契约执行，只有规则明确允许时才将用户页面确认作为唯一确认，不绕过宿主审批。读 `references/migration-checklist.md`；该历史清单须按类型裁剪。
5. **静态检查**。核对入口、配置 ID、声明资源、路径、权限、版本、真实功能、引用一致性与发布文件白名单。对匹配木塔式 DOM 模板运行 `node scripts/check-references.mjs --dir <工程目录> --prefix <前缀> --version <版本>`；对匹配面板描述符运行 `node scripts/check-panel-assets.mjs --dir <工程目录>`；对有界面样式的面板加 `--require-styles`；检查器同时扫描可达本地运行时模块中常见内联样式节点注入及长 cssText 风险，不执行代码。需要容器相对高度的工作台加 `--container-layout` 检查 100vh/100dvh 残留；普通面板不强制此项，合法局部例外需逐项解释。补充动态 ID、ARIA、label/for、CSS、异步卸载、服务/工具的实际检查。脚本不是完整解析器或功能验收。对骨架填充后运行 `node --test test/page.test.mjs`（在工程目录）。既有插件可用 `scripts/check-revision-baseline.mjs` 核对显式源码清单的缺失和未授权修改（用法见 revision-safety）；核对功能清单、原有测试与新增回归，不以静态按钮存在代替业务可用。核心功能或源码校验失败不得发布。
6. **打包与安装**。通过当前官方流程执行 `agh plugins pack`（具体参数从当前 CLI help 获得），检查 blockers、产物清单与许可证；确认目标端，安装/更新由用户授权，尊重信任对话框。对无需安装的请求只交付用户所需产物。
7. **验收与交付**。按 `references/acceptance-and-debug.md` 检查。分别记录静态、构建、安装、实机功能、视觉验收状态；缺失环境时标注未验证。提供插件位置/文件、版本、操作方式和真实限制。有界面须验证真实加载的 CSS、computed style、关键布局及交互，工作台按 `references/workbench-layout.md` 的 8 项专项验收测量实际宽度、滚动归属、固定栏、浮层、窄/矮窗口及卸载隔离；缺真实宿主则标记未验证。有服务/存储的插件额外验证真实写入→读回→页面更新→按需求重开/新会话恢复；区分安装版本、会话 pin、客户端实际版本与数据归属。版本不符先查加载链；版本正确但旧/空数据先查实际读写链；避免反复发版。发布后保存当前完整源码快照，按功能清单确认回归。静态 preview 不能替代真实宿主；不可将页面打开或构建成功等同于成功交付。

## 资源与成本控制

- 只读当前分支所需参考文档，原始复盘 `references/original-*.md` 仅供追溯；不默认全文载入大文件。
- 先诊断再修改；复用源码、模板、脚本；工作区复制，局部差异更新。每轮围绕一个明确根因做最小修改，修改后立即验证；不要把多个未经验证的假设打包一起改。一个阶段遇到同类错误只在明确根因后重试一次；仍失败报告证据和阻塞，不循环尝试。
- 按 `references/execution-budget.md` 建轻量检查点；TIMEOUT 后先核对最后成功步骤与不确定副作用，只续接未完成工作；QUOTA/权限拒绝立即停止并报告保存进度，禁止继续烧积分。候选已发布或遇 E_PACKAGE_PREVIEW_STALE 时，先只读确认候选状态与 hash，不再向失效/已发布候选写入。确需新候选时，先保存完整真实源码快照；scaffold 产物按模板处理，不视为继承源代码，必须从快照恢复真实文件、读回核对完整文件树及模板残留，再测试和安装同一有效 hash。
- 页面显示版本号；存在导航卡片与独立页面等多个入口时，按需在两处显示，便于区分客户端模块版本与页面版本。版本更新后按当前宿主加载机制验收；若模块仅在应用启动时加载或会话保留旧 pin，才执行完全重启/新会话等必要动作，不将其当作所有版本的固定步骤。只在必要时重打包。用户未要求变更的已验收能力不得丢失。
- 不把本地路径、设备身份、凭据或私有配置写入分发包。不绕过权限、信任、审批或发布流程。

## 验证范围

木塔纯展示型 HTML 迁移、HR 工作台全宽/滚动修复有历史实证；运营工作台的 CSP 拦截、个人工作台 QUOTA 有日志证据。样式路径为优先规范而非已证实唯一根因；分流阈值为经验推导。四个原始脚本保持不变；增强检查器和可选布局骨架仅在本地做静态/脚本回归；8 项实机协议来自 HR 历史验证经验，不能当作新版 Skill 已实机通过。新增金融投研历史服务网络限制、会话 pin 与旧数据故障证据，以及项目工作台模板树/功能遗漏/审批体验案例；金融投研最终跨会话数据闭环、项目工作台最终用户实机确认尚未验证。新增源码基准检查器仅本地回归。其他插件类型、跨版本、端到端触发与成功率提升幅度尚待实测。证据索引见 `references/diagnostic-evidence.md`（仅追溯时阅读）。
