# 3D Architecture Interactive Showcase Builder

**版本：v0.4.2**

## 定位

生成真正值得观察和探索的 3D 建筑作品：建筑外观细节、按资料复原的内部、自动展示、手动多角度探索和准确介绍必须互相对应。

## 本次调整

1. 从“有限资料研究”调整为多方向发散搜索，覆盖外观、细节、图纸、内部、结构、材料、历史和可用模型。
2. 内部不再默认不做，而是根据资料完整程度决定精细复原、局部复原或示意。
3. 外观细节不再限制为 2–4 个重点构件；整栋建筑重要可见细节都要做好。
4. 默认自动展示：先整体，再根据建筑特点进入局部、近景或空间展示。
5. 手动探索始终可用；自动展示只提供复位控制，用户操作后自动流程结束，复位回到整体初始视角，不自动重播。
6. 不强制显示“自动导览”大按钮，不强制所有建筑使用章节、拆解或剖切。
7. 建筑介绍必须对应实际模型对象，不能模型和文字各说各的。
8. 加入《木塔千年》可复用的连续空间展示机制，但不照搬其七章内容、页面或视觉样式。

## 使用示例

- `做一个吉隆坡双子塔的 3D 建筑互动展示，尽可能搜索外观、结构、立面和天桥资料。`
- `做一个应县木塔的 3D 建筑互动展示，外观细节要完整，自动展示各层结构，支持手动近看。`
- `做一个牛首山佛顶宫的 3D 建筑互动展示，先搜索外观和内部资料，再按资料完整程度复原。`
- `把这个建筑 HTML 完整迁移成 AGH 插件，保留模型、镜头和所有交互。`

## 文件结构

- `SKILL.md`：入口、执行流程和质量门槛。
- `references/building-research.md`：多方向资料搜索和研究记录。
- `references/visual-evidence.md`：图片、图纸和视觉证据。
- `references/modeling-guide.md`：外观细节、内部和不同建筑的建模方式。
- `references/accuracy-and-scope.md`：外观、内部、真实性和数字孪生边界。
- `references/exhibit-and-interaction.md`：自动展示、手动探索、镜头和讲解。
- `references/muta-reference-pattern.md`：《木塔千年》可复用机制。
- `references/acceptance-tests.md`：生成验收和回归测试。
- `templates/building-brief.template.md`：建模与展示方案模板。
- `tests/golden-cases.md`：不同建筑类型测试用例。

## 使用方式

将 ZIP 解压后，把整个 `architecture-exhibit-builder-3d` 文件夹导入支持 Skill 的管理界面，或使用 `SKILL.md` 作为入口。按需读取 references，不需要把所有文档一次性塞入上下文。
