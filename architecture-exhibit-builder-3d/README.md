# 3D Architecture Exhibit Builder

**版本：v0.2.2**  
**用途：** 从一句话或短提示词生成高质量 3D 建筑数字展品，并默认一体化完成 HTML 原型与 AGH 插件。重点保证建筑主体和重点构件精细度、真实材质与光影、建筑专属展陈设计、连续自动导览和真实视觉验收。

## 适用任务（不限定建筑名称或类型）

- 历史木构、砖石、陶瓷、古典石构和穹顶建筑；
- 现代建筑、机场、博物馆、体育馆、玻璃穹顶；
- 建筑群、公共空间和大型综合体；
- 桥梁及具有明确空间结构的工程建筑；
- 任意未列出的建筑、自由曲面、复合体系、特殊形态或地形建筑；先独立研究，自定义类型和技术路线。
- 已有建筑 HTML 原型迁移为 AGH 插件。

## 使用方式

将 ZIP 导入支持的 Skill 管理界面，或解压后使用 `SKILL.md` 作为入口。新建建筑默认一体化生成 HTML 和 AGH 插件；明确要求先看 HTML 时，交付 HTML 后暂停等待确认。

### 一体化生成（默认）

- `做一个罗马万神庙的 3D 建筑数字展品。`
- `做一个新加坡樟宜机场的沉浸式 3D 展示，重点表现玻璃穹顶和雨漩涡。`
- `帮我做一个大报恩寺琉璃塔的 3D 建筑插件。`

### 先看 HTML，确认后再生成插件

- `先生成大报恩寺的 HTML 给我看看效果，确认后再做 AGH 插件。`
- `先做应县木塔的 HTML 原型，我看完再决定是否转插件。`

### 只生成 HTML

- `只生成一个樟宜机场 3D 展示 HTML，不用做 AGH 插件。`

### 已有 HTML 直接迁移

- `把这个建筑 HTML 完整迁移成 AGH 插件，模型和动画不要简化。`

## v0.2.2 主要变化

1. 开放建筑类型：按形态、结构、构件、材料、空间、环境独立分析，不按名称命中案例，也不要求属于现有类型。
2. 通用模板不再预填木构或默认引擎/建模策略；设计方案记录辨识特征到建模、展陈或交互的实际决策。
3. 案例资料按需查阅，生成流程不默认读取历史建筑 HTML、Prompt 或案例答案。
4. 恢复完整 HTML 工程组织和 AGH 迁移准备规则；模型与页面质量不能因迁移被简化。
5. 增加复杂资产资源清单与校验：源/目标路径、安全边界、原样复制 SHA-256、适配原因；明确不能替代完整依赖排查和实机验证。
6. AGH 打包、安装与真实宿主独立验收；保留原 AGH 工程骨架、迁移脚本、九节迁移规范及成本控制。
7. 增加本地自动回归（未知类型、缺失资源、内容变化、预览确认和视觉结论冲突）。实际陌生建筑生成及 AGH 宿主测试仍待完成。

## v0.2.1 主要变化（继承）

1. 建模前先判断现成模型、程序化建模或混合建模，不再默认用基础几何体拼建筑。
2. 精度集中在主体和 2–4 个重点构件，近景必须经得起观察。
3. 材质、光照和展陈页面增加明确质量标准。
4. 自动导览改为按镜头和讲解目标设计，不使用固定等时长机械轮播。
5. 增加真实浏览器截图和视觉审阅记录；未完成视觉检查不得标记展示级。
6. 增加视觉验收记录校验脚本，但明确脚本不负责判断画面是否精美。
7. 保留原有交付模式、AGH 迁移、成本控制和已有静态检查机制。

## 包内内容

- `SKILL.md`：触发、模式判定、主流程、质量关卡、AGH 交付。
- `references/production-quality.md`：建模路线、几何精度、材质、光影、HTML 资源、性能和质量分级。
- `references/exhibition-design.md`：展览叙事、页面差异化、章节、自动导览和专属交互。
- `references/architecture-types.md`：开放的建筑分析方法、可组合技术路线与非穷举技术索引。
- `references/html-generation.md`：完整 HTML 工程组织、依赖、迁移前置检查及多资源清单。
- `references/source-and-truth.md`：资料来源和真实性边界。
- `references/workflow-modes.md`：一体化、预览确认、HTML-only、Prompt-only 和直接迁移模式。
- `references/cost-control.md`：积分、重试和无效步骤控制。
- `references/agh-migration.md`：HTML 到 AGH 的迁移要求；通用插件工程优先调用 `agh-plugin-builder`。
- `assets/templates/`：设计方案、工作流状态、视觉验收与资源清单模板。
- `assets/agh/`：AGH 面板工程骨架参考。
- `assets/reference/`：木塔插件源码、大报恩寺和樟宜机场 HTML/Prompt 样例及相关 Skill 参考。
- `scripts/`：方案校验、HTML 静态审计、视觉验收记录校验、工作流状态校验和 AGH 迁移辅助脚本。
- `tests/`：交付模式、设计差异化、质量门槛、陌生建筑泛化与迁移测试用例；包含本地自动回归。
- `TEST-REPORT.md`：本版本实际执行过的检查和未验证范围。

## 运行脚本

需要 Node.js；脚本不依赖第三方 npm 包。

```bash
node scripts/audit-exhibit-html.mjs --html ./building.html
node scripts/validate-exhibit-plan.mjs --plan ./design-brief.json
node scripts/validate-visual-review.mjs --report ./visual-review.json --root .
node scripts/validate-workflow-state.mjs --state ./workflow-state.json
# 复杂资产项目按需使用；迁移后加 --plugin-root ./plugin
node scripts/validate-resource-manifest.mjs --manifest ./resource-manifest.json --source-root .
node --test tests/regression.test.mjs
```

`validate-visual-review.mjs` 只检查截图文件和审阅记录是否齐全，不会自动判断 3D 模型是否精美。视觉判断必须由具备图片理解能力的模型或人工完成。

## 重要说明

1. 应县木塔、大报恩寺和樟宜机场是正向设计/实现参考；不能直接复制其建筑几何、页面布局或主题。
2. 悉尼歌剧院和埃菲尔铁塔用于回归检查页面趋同、曲面/钢构细节和导览问题。
3. 罗马万神庙当前版本作为质量反面案例：基础几何拼接、材质层次不足和视觉验收缺失，不得当作展示级模板。
4. 静态检查通过不等于浏览器运行、视觉验收或 AGH 实机验收通过。v0.2.2 已执行本地回归，不代表已在 Agnes 生成陌生建筑或安装新插件。
5. 不包含单独的 `VERSION` 文件；版本号记录在 README、CHANGELOG 和测试报告中，避免引入未经验证的版本文件格式。
6. AGH 宿主事实、CSP、资源限制和 CLI 参数可能随版本变化，以当前作者规范和 CLI help 为准。
