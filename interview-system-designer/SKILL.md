---
name: interview-system-designer
name_ar: "تصميم نظام المقابلات"
description: >-
  Use when designing a hiring loop, competency matrix, scoring rubric or
  question bank, or checking interviewer calibration. Plans the loop per role
  with interview_planner.py.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - interview
  - system
  - designer
examples:
  - Use interview system designer for this task
  - Help me apply interview system designer to my current project
name_zh: "面试体系设计"
description_ar: "استخدم عند تصميم دورة توظيف أو مصفوفة كفاءات أو معيار تنقيط أو بنك أسئلة، أو عند التحقق من معايرة المحاورين. يخطط الدورة لكل دور باستخدام interview_planner.py."
description_zh: >-
  按岗位和职级设计结构化面试流程、胜任力矩阵、评分标准和题库，并检查面试官的评分校准与流程一致性。
examples_zh:
  - "帮我为高级后端工程师设计一套完整的面试轮次和评分表"
  - "检查我们现有面试题库和评分标准是否一致"
examples_ar:
  - "استخدم تصميم نظام المقابلات لهذه المهمة"
  - "ساعدني في تطبيق تصميم نظام المقابلات على مشروعي الحالي"
---

# Interview System Designer

Comprehensive interview loop planning and calibration support for role-based hiring systems.

## Overview

Use this skill to create structured interview loops, standardize question quality, and keep hiring signal consistent across interviewers.

## Core Capabilities

- Interview loop planning by role and level
- Round-by-round focus and timing recommendations
- Suggested question sets by round type
- Framework support for scoring and calibration
- Bias-reduction and process consistency guidance

## Quick Start

```bash
# Generate a loop plan for a role and level
python3 scripts/interview_planner.py --role "Senior Software Engineer" --level senior

# JSON output for integration with internal tooling
python3 scripts/interview_planner.py --role "Product Manager" --level mid --json
```

## Recommended Workflow

1. Run `scripts/interview_planner.py` to generate a baseline loop.
2. Align rounds to role-specific competencies.
3. Validate scoring rubric consistency with interview panel leads.
4. Review for bias controls before rollout.
5. Recalibrate quarterly using hiring outcome data.

## References

- `references/interview-frameworks.md`
- `references/bias_mitigation_checklist.md`
- `references/competency_matrix_templates.md`
- `references/debrief_facilitation_guide.md`

## Common Pitfalls

- Overweighting one round while ignoring other competency signals
- Using unstructured interviews without standardized scoring
- Skipping calibration sessions for interviewers
- Changing hiring bar without documenting rationale

## Best Practices

1. Keep round objectives explicit and non-overlapping.
2. Require evidence for each score recommendation.
3. Use the same baseline rubric across comparable roles.
4. Revisit loop design based on quality-of-hire outcomes.
