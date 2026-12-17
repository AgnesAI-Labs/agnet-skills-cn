# 脚本使用说明

## 本 Skill 新增脚本

### HTML 静态审计

```bash
node scripts/audit-exhibit-html.mjs --html ./building.html
```

可选参数：

- `--json`：输出 JSON 格式报告；
- `--strict`：将缺少章节标记或基础控制器等警告提升为失败。

脚本检查重复 ID、Canvas、按钮名称、占位文本、外部依赖、内联脚本语法和若干生命周期风险信号。它不执行 HTML，不证明模型质量或按钮真实可用。

### 结构化方案检查

```bash
node scripts/validate-exhibit-plan.mjs --plan ./design-brief.json
```

检查方案是否包含建筑对象、类型、模型、章节、资料边界和渲染决策。它只校验字段，不校验建筑事实是否真实。

## 工作流状态检查

```bash
node scripts/validate-workflow-state.mjs --state ./workflow-state.json
```

检查当前模式、插件授权和阶段状态是否冲突。特别用于防止 `preview_then_plugin` 在等待用户查看 HTML 时误启动 AGH 迁移。它只检查状态文件，不会判断用户是否真的在对话中授权；授权仍以用户明确回复为准。

## 从通用 AGH Skill 复用的脚本

位于 `scripts/agh/`：

| 脚本 | 用途 | 适用限制 |
|---|---|---|
| `extract-prototype.mjs` | 提取 style、body、module 脚本和 importmap data URI 依赖 | 只支持脚本注释中声明的简单结构；多段脚本或其他布局需人工处理 |
| `rename-ids.mjs` | 批量修改 HTML/JS/CSS 中部分 ID 引用 | 只识别有限的字符串形式；需人工检查 querySelector、label/for、ARIA、动态 ID |
| `scope-css.mjs` | 将 CSS 选择器限定到插件根容器 | 正则/轻量解析，不适用于所有复杂 CSS；不能对已作用域 CSS 重复执行 |
| `check-references.mjs` | 检查木塔式 body/runtime/CSS/描述符引用一致性 | 仅适用于它支持的 body.js + runtime + CSS + descriptor 结构 |
| `check-panel-assets.mjs` | 检查面板描述符和资源文件 | 不能替代人工核对动态加载路径和宿主行为 |

执行规则：

1. 先复制脚本和原型到工作区，不直接修改 Skill 内置文件；
2. 先检查输入结构是否符合脚本假设；
3. 保留原始 HTML 和 CSS 备份；
4. 先输出到新文件，不原地覆盖原型；
5. 脚本失败时不要循环重试，先判断是否不适用；
6. 所有脚本通过后仍要人工检查并在真实 AGH 宿主验收。


## 视觉验收记录校验

```bash
node scripts/validate-visual-review.mjs --report ./visual-review.json --root .
```

严格检查所有视角和质量标准：

```bash
node scripts/validate-visual-review.mjs --report ./visual-review.json --root . --strict
```

该脚本只校验截图路径、视角、审阅记录和结论字段；它不会读取图像内容，也不会判断模型精细度、材质或审美。实际视觉判断必须由视觉模型或人工完成。

## 多资源清单检查（v0.2.2）

有独立模型、纹理、加载器/解码器、复杂动态模块等且计划生成插件时，使用同一份 resource-manifest.json（参考模板）。不强制简单单文件项目创建额外文件。

每项包含 id、kind（自由填写，如 model/texture/module/wasm）、source_kind（local、embedded、remote）、source（相对 HTML 目录的文件；embedded 填原始容器文件并在 notes 写位置；remote 填 URL）、origin、license、critical（布尔）、disposition（pending、copy、adapt、embedded、remote、omit）、target（AGH 工程内相对路径；远程则 URL；预检阶段可 null）和 notes。copy 只用于本地独立原样文件；提取内嵌库或本地化远程文件属于 adapt。适配、嵌入、远程、非核心省略必须说明位置/理由及验证事项；关键资源不可省略。许可未确认不得分发。

```bash
node scripts/validate-resource-manifest.mjs --manifest ./resource-manifest.json --source-root ./html
node scripts/validate-resource-manifest.mjs --manifest ./resource-manifest.json --source-root ./html --plugin-root ./plugin
```

第二条核对迁移后的已列资源路径和复制文件 SHA-256，不能发现未登记动态依赖或证明网络、许可、实际宿主兼容。按当前宿主规范补查描述符和完整资源请求。旧 AGH 脚本保留原能力与使用限制；多模块、不符合模板的工程用实际模块路径检查，不通过改写原型去迎合旧脚本。
