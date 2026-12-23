---
name: accessibility-compliance
name_ar: "الامتثال لإمكانية الوصول"
description: >-
  Implement WCAG 2.2 compliant interfaces with mobile accessibility, inclusive
  design patterns, and assistive technology support. Use when auditing
  accessibility, implementing ARIA patterns, building for screen readers, or
  ensuring inclusive user experiences.
author: wshobson
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - accessibility
  - compliance
examples:
  - Use accessibility compliance for this task
  - Help me apply accessibility compliance to my current project
name_zh: "WCAG 2.2 无障碍实现"
description_ar: "ينفّذ واجهات متوافقة مع WCAG 2.2 مع إمكانية الوصول على الجوال وأنماط التصميم الشاملة ودعم التقنيات المساعدة. يُستخدم عند تدقيق إمكانية الوصول، أو تنفيذ أنماط ARIA، أو البناء لقارئات الشاشة، أو ضمان تجارب مستخدم شاملة."
description_zh: >-
  按 WCAG 2.2 规范实现包容性界面，包括语义化 HTML、ARIA 模式、键盘导航与焦点管理、屏幕阅读器支持、表单标注、减弱动效与高对比度，以及 iOS VoiceOver 和 Android TalkBack 移动端无障碍。
examples_zh:
  - "给这个下拉菜单组件加上符合 WCAG 2.2 的键盘导航和 ARIA 属性"
  - "帮我实现一个对屏幕阅读器友好的表单，并支持系统的减弱动效设置"
examples_ar:
  - "استخدم الامتثال لإمكانية الوصول لهذه المهمة"
  - "ساعدني في تطبيق الامتثال لإمكانية الوصول على مشروعي الحالي"
---

# Accessibility Compliance

Master accessibility implementation to create inclusive experiences that work for everyone, including users with disabilities.

## When to Use This Skill

- Implementing WCAG 2.2 Level AA or AAA compliance
- Building screen reader accessible interfaces
- Adding keyboard navigation to interactive components
- Implementing focus management and focus trapping
- Creating accessible forms with proper labeling
- Supporting reduced motion and high contrast preferences
- Building mobile accessibility features (iOS VoiceOver, Android TalkBack)
- Conducting accessibility audits and fixing violations

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Use Semantic HTML**: Prefer native elements over ARIA when possible
2. **Test with Real Users**: Include people with disabilities in user testing
3. **Keyboard First**: Design interactions to work without a mouse
4. **Don't Disable Focus Styles**: Style them, don't remove them
5. **Provide Text Alternatives**: All non-text content needs descriptions
6. **Support Zoom**: Content should work at 200% zoom
7. **Announce Changes**: Use live regions for dynamic content
8. **Respect Preferences**: Honor prefers-reduced-motion and prefers-contrast

## Common Issues

- **Missing alt text**: Images without descriptions
- **Poor color contrast**: Text hard to read against background
- **Keyboard traps**: Focus stuck in component
- **Missing labels**: Form inputs without associated labels
- **Auto-playing media**: Content that plays without user initiation
- **Inaccessible custom controls**: Recreating native functionality poorly
- **Missing skip links**: No way to bypass repetitive content
- **Focus order issues**: Tab order doesn't match visual order

## Testing Tools

- **Automated**: axe DevTools, WAVE, Lighthouse
- **Manual**: VoiceOver (macOS/iOS), NVDA/JAWS (Windows), TalkBack (Android)
- **Simulators**: NoCoffee (vision), Silktide (various disabilities)
