---
name: investment-report-html
name_zh: 可视化 HTML 报告
description: >-
  Turn a finished trading analysis into one self-contained HTML report: decision summary
  card, composite score radar, price chart with moving averages and support or resistance
  zones, bull-versus-bear argument comparison, and a risk triangle. All CSS, JavaScript and
  data are inlined; no external requests. Use when the user asks for a visual or shareable
  version of a trading analysis report.
description_zh: >-
  把已完成的交易分析整理为一份自包含 HTML 报告：决策摘要卡片、综合评分雷达图、含均线与
  支撑阻力位的价格走势图、多空论点对比图、风险评估三角图。CSS、JavaScript 与数据全部内联，
  不发起任何外部请求。适用于用户需要可视化或便于分享的交易分析报告时。
category: research
category_name: Investment Research
category_name_zh: 投资研究
examples:
  - Generate a visual HTML report for this trading analysis.
  - Make a shareable one-page report with a radar chart and price chart.
  - Export the decision summary, bull/bear arguments and risk view as an HTML file.
examples_zh:
  - 把这份交易分析生成一份可视化的 HTML 报告。
  - 做一页可以分享的报告，带雷达图和价格走势图。
  - 把决策摘要、多空论点和风险意见导出成 HTML 文件。
author: agnes
version: 1.0.0
tags:
  - report
  - html
  - visualization
  - self-contained
license: MIT
---

# 可视化 HTML 报告（Investment Report HTML）

目标：把已经完成的交易分析报告渲染成**一个可以直接在浏览器打开、不依赖网络**的 HTML 文件。

## 一、何时启用

- 用户明确要求可视化报告、图表报告、可分享的页面或 HTML 文件。
- 在 Markdown 报告之外，用户还要一份适合截图或转发的版本。

本 Skill 只做呈现，不产生新的结论。报告里的方向、价位、仓位与评分必须与最终文字报告一致；没有数字依据的维度标为“数据不足”，不画虚假的高分。

## 二、文件与内容约定

- 文件名：`<代码>-analysis-report-<YYYYMMDD>.html`，例如 `600519-analysis-report-20270101.html`；未指定代码时用 `<标的名称拼音>-analysis-report-<YYYYMMDD>.html`，若无法生成合法文件名，则回退为 `trading-analysis-report-<YYYYMMDD>.html`。
- 保存位置：用户指定位置；未指定时保存到工作空间的 `deliverables/trading-analysis-report/`，并在回复中给出实际路径。
- 必须是单个文件：CSS、JavaScript 与数据全部内联，**不引用任何 CDN、外部图片或字体**。
- 报告语言跟随用户语言，默认简体中文。
- 暗色主题与亮色主题都在同一份文件中可用（优先 `prefers-color-scheme`），配色简洁，不使用夸张的渐变与动画。

## 三、固定区块（按顺序）

1. **决策摘要卡片**：标的、分析日期、方向（BUY / SELL / HOLD，用不同颜色）、信心水平、入场价、目标价、止损价、仓位比例、持有期、盈亏比。数字与文字报告完全一致。
2. **综合评分雷达图**：五个维度——技术面、基本面、新闻面、情绪面、风险控制，各 0–10 分。每个维度旁边写出评分依据的一句话；依据不足的维度标“数据不足”。
3. **价格走势图**：最近 60–120 根 K 线的收盘价折线 + SMA20 / SMA60，标注支撑位、阻力位、入场价、止损价、目标价（用水平虚线与文字标签）。
4. **多空论点对比图**：左侧多头、右侧空头各列 3–5 条论点，每条带权重条（1–5 格）与证据来源。
5. **风险评估三角图**：激进、保守、中性三位风险分析师各列核心观点 1–2 条，底部给出风险主管裁决（方向、仓位、止损、与提案的差异）。
6. **关键假设与数据缺口**：列出 `[MISSING]`、`[STALE]` 项与需要用户确认的事项。
7. **免责声明**：本报告仅供研究参考，不构成个人投资建议。

## 四、实现方式

- 图表用原生 Canvas 2D 或内联 SVG 绘制，**不要引入第三方图表库**。
- 所有数据写成页面顶部的 `const REPORT_DATA = {...}` 常量，渲染代码只读这个对象，便于替换数据重新生成；`REPORT_DATA` 只放纯数据，不得存放 HTML 字符串。
- 坐标轴要标注单位与日期刻度；雷达图与三角图标注各端点的名称。
- 每个 `<canvas>` 外层容器给固定高度，宽度自适应；`devicePixelRatio` 处理保证高分屏不模糊。
- `references/report-template.html` 提供了包含上述 7 个区块与 `REPORT_DATA` 结构的离线骨架，可直接复制后替换 `REPORT_DATA` 与文字内容。
- **输出安全（硬性）**：所有来自报告、公告、新闻、网页或用户的外部文本必须经 `textContent` 或 `escapeHtml()` 写入页面；禁止 `innerHTML`、`insertAdjacentHTML`、`outerHTML`、`eval`、`new Function`、外链 `<script>`、`<iframe>` 与内联事件属性。模板内只允许内联静态脚本与内联样式。

## 五、数据要求

- 评分必须来自文字报告中已有的证据，不允许为了图形好看而调整分数。
- 价格走势图所用数据必须来自本次分析实际使用的行情，写明数据区间与复权方式；无数据时隐藏该图并说明原因。
- 多空论点的权重与文字报告的排序一致。

## 六、质量检查

- [ ] 单个 HTML 文件，断网可以完整打开，无外部请求（无 CDN、外链图片/字体/脚本、iframe）。
- [ ] 外部文本全部经 `textContent` 或 `escapeHtml()` 输出；无 `innerHTML`、`insertAdjacentHTML`、`outerHTML`、`eval`、`new Function`、内联事件属性。
- [ ] 七个区块齐全且顺序正确。
- [ ] 决策摘要中的方向、价位、仓位、持有期与文字报告一致。
- [ ] 雷达图五个维度都有评分依据或“数据不足”标注。
- [ ] 价格图、论点对比图、风险三角图的数据与文字报告一致。
- [ ] 包含关键假设与数据缺口、免责声明。
- [ ] 文件名与保存路径已在回复中说明。
