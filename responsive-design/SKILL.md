---
name: responsive-design
name_ar: "التصميم المتجاوب"
description: >-
  Implement modern responsive layouts using container queries, fluid typography,
  CSS Grid, and mobile-first breakpoint strategies. Use when building adaptive
  interfaces, implementing fluid layouts, or creating component-level responsive
  behavior.
author: wshobson
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - responsive
  - design
examples:
  - Use responsive design for this task
  - Help me apply responsive design to my current project
name_zh: "现代响应式设计"
description_ar: "تنفيذ تخطيطات متجاوبة حديثة باستخدام استعلامات الحاوية، والطباعة السائلة، وCSS Grid، واستراتيجيات نقاط التوقف التي تبدأ من الجوال. يُستخدم عند بناء واجهات متكيفة، أو تنفيذ تخطيطات سائلة، أو إنشاء سلوك متجاوب على مستوى المكوّن."
description_zh: >-
  使用容器查询、流式排版、CSS Grid 和移动优先断点策略实现现代响应式布局，覆盖自适应界面、组件级响应行为和响应式图片等实践。
examples_zh:
  - "帮我把这个卡片组件改成用容器查询实现响应式布局"
  - "给我设计一套移动优先的流式字号和断点方案"
examples_ar:
  - "استخدم التصميم المتجاوب لهذه المهمة"
  - "ساعدني في تطبيق التصميم المتجاوب على مشروعي الحالي"
---

# Responsive Design

Master modern responsive design techniques to create interfaces that adapt seamlessly across all screen sizes and device contexts.

## When to Use This Skill

- Implementing mobile-first responsive layouts
- Using container queries for component-based responsiveness
- Creating fluid typography and spacing scales
- Building complex layouts with CSS Grid and Flexbox
- Designing breakpoint strategies for design systems
- Implementing responsive images and media
- Creating adaptive navigation patterns
- Building responsive tables and data displays

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Mobile-First**: Start with mobile styles, enhance for larger screens
2. **Content Breakpoints**: Set breakpoints based on content, not devices
3. **Fluid Over Fixed**: Use fluid values for typography and spacing
4. **Container Queries**: Use for component-level responsiveness
5. **Test Real Devices**: Simulators don't catch all issues
6. **Performance**: Optimize images, lazy load off-screen content
7. **Touch Targets**: Maintain 44x44px minimum on mobile
8. **Logical Properties**: Use inline/block for internationalization

## Common Issues

- **Horizontal Overflow**: Content breaking out of viewport
- **Fixed Widths**: Using px instead of relative units
- **Viewport Height**: 100vh issues on mobile browsers
- **Font Size**: Text too small on mobile
- **Touch Targets**: Buttons too small to tap accurately
- **Aspect Ratio**: Images squishing or stretching
- **Z-Index Stacking**: Overlays breaking on different screens
