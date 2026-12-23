---
name: data-profile-checklist
name_zh: 数据画像与校验清单
description: 'Checklist for profiling a dataset and checking its quality before analysis, covering data structure, field profiles, missing/duplicate/anomalous values, calculation checks, plausibility, and pre-delivery checks.'
description_zh: '分析数据集前的画像与质量检查清单，覆盖数据结构、字段画像、缺失重复异常、计算核对、合理性与交付前检查。'
category: data
category_name: Data Analysis
category_name_zh: 数据分析
name_ar: "قائمة فحص تعريف البيانات"
description_ar: "قائمة تحقق لتعريف مجموعة البيانات وفحص جودتها قبل التحليل، تشمل بنية البيانات وملف الحقول والقيم المفقودة والمكررة والشاذة والتحقق من الحسابات والمعقولية وفحوص ما قبل التسليم."
category_name_ar: "تحليل البيانات"
examples:
  - Profile this dataset before analysis
  - Check data quality, duplicates, and anomalies
  - Review data definitions and calculation consistency
examples_zh:
  - 分析前先给这份数据做画像
  - 检查数据质量、重复值与异常值
  - 核对指标口径与计算是否一致
examples_ar:
  - "أنشئ ملف تعريف لهذه البيانات قبل تحليلها"
  - "افحص جودة البيانات والقيم المكررة والشاذة"
  - "راجع تعريفات البيانات واتساق الحسابات"
author: agnes
version: '1.0'
tags:
  - data
  - analysis
  - quality
---
# 数据画像与校验清单

在数据洞察专家团进入「数据探查专家」视角、检查数据是否可用于分析时使用本技能。

## 一、结构与字段

- 行数、列数、一行代表什么（粒度）、主键是否唯一、时间范围与数据截至日期。
- 字段分类：标识、维度、指标、时间、文本、布尔、结构化字段。
- 指标字段的最小值、最大值、均值、中位数、分位数、零值与负值数量。
- 维度字段的唯一值数量、常见值、格式与大小写是否一致、是否有首尾空格。

## 二、质量检查

- 缺失值：各字段空值与 Null 数量及比例，说明处理方式（排除 / 填补 / 单独标记）与影响。
- 重复记录：是否有重复行、重复主键、关联后行数膨胀。
- 异常值：区分数据错误与真实业务事件，记录处理依据。
- 时间断档：是否有缺失日期或部分周期，对比时是否剔除或注明。
- 口径一致：指标定义、币种、单位、统计周期在各来源中是否一致。

## 三、计算核对

- 汇总前确认筛选条件与分母；比率分母不为零。
- 分组汇总时正确包含所有维度列；列联表连接类型（内连接/左连接）无误。
- 部分加总是否等于整体；不一致时说明重叠或缺失原因。
- 同比环比对比周期长度一致。

## 四、合理性与交付前检查

- 数值在合理区间（比例 0–100%，收入不为负）；趋势无未解释跳变。
- 关键数字与已知来源交叉核对；单位与小数位一致。
- 图表标题写结论、坐标轴与数据范围清楚、注明样本量与时间范围。
- 交付时写明数据来源、截至时间、已知局限与不可外推的范围；没有数据不编造。
