---
name: evidence-ledger
name_zh: 证据台账
description: 'Organizes the sources found during research into a traceable evidence ledger with numbering, source, date, key points from the original text, source-quality grading, and verification conclusions.'
description_zh: '把研究过程中找到的来源整理成可追溯的证据台账，包含编号、来源、日期、原文要点、来源质量分级与核查结论。'
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
name_ar: "سجل الأدلة"
description_ar: "ينظّم المصادر التي يُعثر عليها أثناء البحث في سجل أدلة قابل للتتبع يشمل الترقيم والمصدر والتاريخ وأهم ما ورد في النص الأصلي وتصنيف جودة المصدر ونتائج التحقق."
category_name_ar: "المجالات المهنية"
examples:
  - Build an evidence ledger from these sources
  - Record the source, date, and key points for each citation
  - Grade source quality and verification status
examples_zh:
  - 把找到的来源整理成证据台账
  - 记录每条来源的日期、链接与原文要点
  - 给来源分级并标注核查状态
examples_ar:
  - "أنشئ سجل أدلة من هذه المصادر"
  - "سجّل لكل مصدر تاريخه ورابطه وأهم ما ورد فيه"
  - "صنّف جودة المصادر وحدّد حالة التحقق"
author: agnes
version: '1.0'
tags:
  - research
  - evidence
  - citations
---
# 证据台账

在深度研究团队进入「资料检索专家」视角、需要系统记录来源与证据时使用本技能。

## 字段

每条证据一行，字段固定如下：

| 字段 | 要求 |
| --- | --- |
| 编号 | `S01` 起顺序编号，全报告统一引用 |
| 对应子问题 | 研究设计专家给出的子问题编号 |
| 来源标题与机构/作者 | 原文标题，不自行改写标题 |
| 发布日期与更新日期 | 能查到就写具体日期；查不到写“未知” |
| 链接 | 完整 URL；无链接写“无链接/内部材料” |
| 原文要点 | 摘录或准确转述，保留限定词与数字口径 |
| 来源质量 | 一手 / 二手 / 博客论坛 / 不可靠或无法验证 |
| 证据方向 | 支持 / 反驳 / 中立补充，并写明支持哪条候选结论 |
| 核查状态 | 待核查 / 成立 / 存疑 / 被反驳 |

## 规则

1. 只有标题没有内容的来源标注为“待核实”，不用于支撑结论。
2. 同一通稿、同一数据的多次转载合并为一条，记原始出处为来源，转载方作为备注。
3. 来源冲突时保留双方各占一行，在「核查状态」中写明冲突点，交给事实核查视角裁决。
4. 未联网或未取得原文时，在来源质量中标注“仅凭已知信息”，不得伪造链接、日期或引用。
