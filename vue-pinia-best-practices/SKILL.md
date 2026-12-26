---
name: "vue-pinia-best-practices"
name_zh: "《Vue》Pinia 状态管理"
description: "Pinia stores, state management patterns, store setup, and reactivity with stores."
description_zh: "Pinia store、状态管理模式、store 初始化以及 store 的响应式用法。"
author: "github.com/vuejs-ai"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "vue"
  - "pinia"
  - "best"
  - "practices"
  - "development"
examples:
  - "Use vue pinia best practices for this task"
  - "Help me apply vue pinia best practices to my current project"
examples_zh:
  - "使用《Vue》Pinia 状态管理处理此任务"
  - "帮助我将《Vue》Pinia 状态管理应用到当前项目中"
---

Pinia best practices, common gotchas, and state management patterns.

### Store Setup
- Getting "getActivePinia was called" error at startup → See [pinia-no-active-pinia-error](reference/pinia-no-active-pinia-error.md)
- Setup stores missing state in DevTools or SSR → See [pinia-setup-store-return-all-state](reference/pinia-setup-store-return-all-state.md)

### Reactivity
- Store destructuring stops updating UI reactively → See [pinia-store-destructuring-breaks-reactivity](reference/pinia-store-destructuring-breaks-reactivity.md)
- Store methods lose context in template calls → See [store-method-binding-parentheses](reference/store-method-binding-parentheses.md)

### State Patterns
- Filters reset on refresh or can't be shared → See [state-url-for-ephemeral-filters](reference/state-url-for-ephemeral-filters.md)
- Building production app without DevTools or conventions → See [state-use-pinia-for-large-apps](reference/state-use-pinia-for-large-apps.md)
