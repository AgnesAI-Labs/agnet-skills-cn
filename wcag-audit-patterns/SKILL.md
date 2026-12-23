---
name: wcag-audit-patterns
name_ar: "أنماط تدقيق WCAG"
description: >-
  Conduct WCAG 2.2 accessibility audits with automated testing, manual
  verification, and remediation guidance. Use when auditing websites for
  accessibility, fixing WCAG violations, or implementing accessible design
  patterns.
author: wshobson
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - wcag
  - audit
  - patterns
examples:
  - Use wcag audit patterns for this task
  - Help me apply wcag audit patterns to my current project
name_zh: "WCAG 无障碍审计"
description_ar: "أجرِ عمليات تدقيق لإمكانية الوصول وفق WCAG 2.2 باستخدام الاختبار الآلي والتحقق اليدوي وإرشادات المعالجة. يُستخدم عند تدقيق مواقع الويب من حيث إمكانية الوصول، أو إصلاح انتهاكات WCAG، أو تنفيذ أنماط تصميم ميسّرة."
description_zh: >-
  依据 WCAG 2.2 标准开展网站无障碍审计，结合自动化检测、人工验证和整改建议，覆盖合规等级、POUR 原则和常见违规修复模式。
examples_zh:
  - "按 WCAG 2.2 AA 标准审计这个网站，列出所有高影响的无障碍违规项"
  - "帮我修复表单页面的对比度和键盘焦点问题，让它通过无障碍检查"
examples_ar:
  - "استخدم أنماط تدقيق WCAG لهذه المهمة"
  - "ساعدني في تطبيق أنماط تدقيق WCAG على مشروعي الحالي"
---

# WCAG Audit Patterns

Comprehensive guide to auditing web content against WCAG 2.2 guidelines with actionable remediation strategies.

## When to Use This Skill

- Conducting accessibility audits
- Fixing WCAG violations
- Implementing accessible components
- Preparing for accessibility lawsuits
- Meeting ADA/Section 508 requirements
- Achieving VPAT compliance

## Core Concepts

### 1. WCAG Conformance Levels

| Level   | Description            | Required For      |
| ------- | ---------------------- | ----------------- |
| **A**   | Minimum accessibility  | Legal baseline    |
| **AA**  | Standard conformance   | Most regulations  |
| **AAA** | Enhanced accessibility | Specialized needs |

### 2. POUR Principles

```
Perceivable:  Can users perceive the content?
Operable:     Can users operate the interface?
Understandable: Can users understand the content?
Robust:       Does it work with assistive tech?
```

### 3. Common Violations by Impact

```
Critical (Blockers):
├── Missing alt text for functional images
├── No keyboard access to interactive elements
├── Missing form labels
└── Auto-playing media without controls

Serious:
├── Insufficient color contrast
├── Missing skip links
├── Inaccessible custom widgets
└── Missing page titles

Moderate:
├── Missing language attribute
├── Unclear link text
├── Missing landmarks
└── Improper heading hierarchy
```

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

### Do's

- **Start early** - Accessibility from design phase
- **Test with real users** - Disabled users provide best feedback
- **Automate what you can** - 30-50% issues detectable
- **Use semantic HTML** - Reduces ARIA needs
- **Document patterns** - Build accessible component library

### Don'ts

- **Don't rely only on automated testing** - Manual testing required
- **Don't use ARIA as first solution** - Native HTML first
- **Don't hide focus outlines** - Keyboard users need them
- **Don't disable zoom** - Users need to resize
- **Don't use color alone** - Multiple indicators needed
