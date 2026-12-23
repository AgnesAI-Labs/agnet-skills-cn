---
name: attack-tree-construction
name_ar: "بناء شجرة الهجوم"
description: >-
  Build comprehensive attack trees to visualize threat paths. Use when mapping
  attack scenarios, identifying defense gaps, or communicating security risks to
  stakeholders.
author: wshobson
version: 1.0.0
license: MIT
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - attack
  - tree
  - construction
examples:
  - Use attack tree construction for this task
  - Help me apply attack tree construction to my current project
name_zh: "攻击树构建"
description_ar: "يبني أشجار هجوم شاملة لتصوّر مسارات التهديد. يُستخدم عند رسم سيناريوهات الهجوم أو تحديد فجوات الدفاع أو إيصال مخاطر الأمان لأصحاب المصلحة."
description_zh: >-
  构建完整的攻击树来可视化威胁路径，分析攻击场景、识别防御缺口，并用于渗透测试规划和向利益相关方沟通安全风险。
examples_zh:
  - "为我们的 Web 登录系统画一棵攻击树，列出主要攻击路径"
  - "根据这棵攻击树找出防御薄弱环节并排出加固优先级"
examples_ar:
  - "استخدم بناء شجرة الهجوم لهذه المهمة"
  - "ساعدني في تطبيق بناء شجرة الهجوم على مشروعي الحالي"
---

# Attack Tree Construction

Systematic attack path visualization and analysis.

## When to Use This Skill

- Visualizing complex attack scenarios
- Identifying defense gaps and priorities
- Communicating risks to stakeholders
- Planning defensive investments
- Penetration test planning
- Security architecture review

## Core Concepts

### 1. Attack Tree Structure

```
                    [Root Goal]
                         |
            ┌────────────┴────────────┐
            │                         │
       [Sub-goal 1]              [Sub-goal 2]
       (OR node)                 (AND node)
            │                         │
      ┌─────┴─────┐             ┌─────┴─────┐
      │           │             │           │
   [Attack]   [Attack]      [Attack]   [Attack]
    (leaf)     (leaf)        (leaf)     (leaf)
```

### 2. Node Types

| Type     | Symbol    | Description             |
| -------- | --------- | ----------------------- |
| **OR**   | Oval      | Any child achieves goal |
| **AND**  | Rectangle | All children required   |
| **Leaf** | Box       | Atomic attack step      |

### 3. Attack Attributes

| Attribute     | Description             | Values             |
| ------------- | ----------------------- | ------------------ |
| **Cost**      | Resources needed        | $, $$, $$$         |
| **Time**      | Duration to execute     | Hours, Days, Weeks |
| **Skill**     | Expertise required      | Low, Medium, High  |
| **Detection** | Likelihood of detection | Low, Medium, High  |

## Templates and detailed worked examples

Full template library lives in `references/details.md`. Read that file when you need concrete templates for this skill.

## Best Practices

### Do's

- **Start with clear goals** - Define what attacker wants
- **Be exhaustive** - Consider all attack vectors
- **Attribute attacks** - Cost, skill, and detection
- **Update regularly** - New threats emerge
- **Validate with experts** - Red team review

### Don'ts

- **Don't oversimplify** - Real attacks are complex
- **Don't ignore dependencies** - AND nodes matter
- **Don't forget insider threats** - Not all attackers are external
- **Don't skip mitigations** - Trees are for defense planning
- **Don't make it static** - Threat landscape evolves
