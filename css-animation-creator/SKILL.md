---
name: css-animation-creator
name_ar: "منشئ حركات CSS"
description: >-
  Create professional CSS animations, transitions, micro-interactions, and
  complex motion design. Use when adding animations, hover effects, loading
  states, page transitions, scroll animations, or any motion design work.
author: OneWave-AI
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - css
  - animation
  - creator
examples:
  - Use css animation creator for this task
  - Help me apply css animation creator to my current project
name_zh: "CSS 动效设计"
description_ar: "أنشئ حركات وانتقالات CSS احترافية وتفاعلات دقيقة وتصميم حركة معقداً. استخدمه عند إضافة حركات، أو تأثيرات تمرير، أو حالات تحميل، أو انتقالات صفحات، أو حركات تمرير، أو أي عمل تصميم حركة."
description_zh: >-
  用 CSS、Tailwind 和 Framer Motion 制作生产级的网页动效，包括过渡、微交互、加载状态、页面转场和滚动动画，兼顾可访问性与 GPU 性能。
examples_zh:
  - "给这个按钮加一个自然的悬停微交互和点击反馈，用 CSS transition 实现"
  - "帮我设计一个卡片列表滚动进入时的渐显动画，并确保只动画 transform 和 opacity"
examples_ar:
  - "استخدم منشئ حركات CSS لهذه المهمة"
  - "ساعدني في تطبيق منشئ حركات CSS على مشروعي الحالي"
---

# CSS Animation Creator

Build production-grade, accessible, GPU-efficient motion for web UIs using CSS, Tailwind, and Framer Motion.

## Workflow

1. Identify the purpose of the motion: feedback, delight, guidance, or storytelling.
2. Choose the technique: CSS transitions for state changes, keyframes for looping or multi-step motion, Framer Motion or JS for orchestration and scroll-linked effects.
3. Set timing and easing to match the interaction. Apply the timing and easing tables in `references/principles-and-timing.md`.
4. Author the animation. Pull ready-made keyframes and patterns from the reference files below rather than writing from scratch.
5. Constrain animated properties to `transform` and `opacity` for GPU acceleration. Apply `references/performance.md`.
6. Honor reduced-motion preferences for every animation. Apply `references/accessibility.md`.
7. Verify on low-end devices and confirm no layout thrash before shipping.

## Contents

- `references/principles-and-timing.md` — Disney 12 principles mapped to UI, duration and easing tables.
- `references/transitions.md` — Transition syntax, easing functions, cubic-bezier presets, Tailwind transitions.
- `references/keyframe-library.md` — Keyframe syntax plus fade, scale, bounce, rotate, slide, and attention-seeker keyframes.
- `references/loading-animations.md` — Spinners, dots, skeleton loaders, shimmer, progress bars.
- `references/micro-interactions.md` — Button, hover, icon, form, and success/error interactions.
- `references/page-transitions.md` — View Transitions API, Framer Motion page and shared-layout transitions, staggered lists.
- `references/scroll-animations.md` — Intersection Observer, Framer Motion scroll hooks, native CSS scroll-driven animations.
- `references/accessibility.md` — `prefers-reduced-motion` CSS, Tailwind motion-safe/reduce, React hook.
- `references/tailwind-config.md` — Drop-in `tailwind.config.js` animation and keyframe definitions.
- `references/performance.md` — GPU-accelerated properties, `will-change`, `contain`, performance checklist.
