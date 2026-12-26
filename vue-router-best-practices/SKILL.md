---
name: "vue-router-best-practices"
name_zh: "《Vue》Router 路由实践"
description: "Vue Router 4 patterns, navigation guards, route params, and route-component lifecycle interactions."
description_zh: "Vue Router 4 的模式、导航守卫、路由参数，以及路由组件生命周期交互。"
author: "github.com/vuejs-ai"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "vue"
  - "router"
  - "best"
  - "practices"
  - "development"
examples:
  - "Use vue router best practices for this task"
  - "Help me apply vue router best practices to my current project"
examples_zh:
  - "使用《Vue》Router 路由实践处理此任务"
  - "帮助我将《Vue》Router 路由实践应用到当前项目中"
---

Vue Router best practices, common gotchas, and navigation patterns.

### Navigation Guards
- Navigating between same route with different params → See [router-beforeenter-no-param-trigger](reference/router-beforeenter-no-param-trigger.md)
- Accessing component instance in beforeRouteEnter guard → See [router-beforerouteenter-no-this](reference/router-beforerouteenter-no-this.md)
- Navigation guard making API calls without awaiting → See [router-guard-async-await-pattern](reference/router-guard-async-await-pattern.md)
- Users trapped in infinite redirect loops → See [router-navigation-guard-infinite-loop](reference/router-navigation-guard-infinite-loop.md)
- Navigation guard using deprecated next() function → See [router-navigation-guard-next-deprecated](reference/router-navigation-guard-next-deprecated.md)

### Route Lifecycle
- Stale data when navigating between same route → See [router-param-change-no-lifecycle](reference/router-param-change-no-lifecycle.md)
- Event listeners persisting after component unmounts → See [router-simple-routing-cleanup](reference/router-simple-routing-cleanup.md)

### Setup
- Building production single-page application → See [router-use-vue-router-for-production](reference/router-use-vue-router-for-production.md)
