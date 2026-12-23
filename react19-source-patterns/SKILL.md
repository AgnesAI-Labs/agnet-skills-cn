---
name: react19-source-patterns
name_ar: "أنماط المصدر في React 19"
name_zh: "React19 源码迁移"
description_ar: "مرجع لأنماط ترحيل ملفات المصدر في React 19، بما في ذلك تغييرات API، ومعالجة ref، وتحديثات السياق."
description: Reference for React 19 source-file migration patterns, including API changes, ref handling, and context updates.
description_zh: "React 19 所需源码迁移的参考：API 变更、ref 处理与 context 更新的逐一对照表。迁移源码时按表执行。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "What source changes does React 19 need?"
  - "Fix the ref handling for 19"
examples_zh:
  - "React 19 要改哪些源码？"
  - "把 ref 的处理按 19 的方式改掉"
examples_ar:
  - "ما تغييرات المصدر التي يحتاجها React 19؟"
  - "أصلح معالجة ref للإصدار 19"
author: GitHub
version: 1.0.0
tags:
  - react19
  - source
  - patterns
  - development
  - github
license: MIT
---

# React 19 Source Migration Patterns

Reference for every source-file migration required for React 19.

## Quick Reference Table

| Pattern | Action | Reference |
|---|---|---|
| `ReactDOM.render(...)` | → `createRoot().render()` | See references/api-migrations.md |
| `ReactDOM.hydrate(...)` | → `hydrateRoot(...)` | See references/api-migrations.md |
| `unmountComponentAtNode` | → `root.unmount()` | Inline fix |
| `ReactDOM.findDOMNode` | → direct ref | Inline fix |
| `forwardRef(...)` wrapper | → ref as direct prop | See references/api-migrations.md |
| `Component.defaultProps = {}` | → ES6 default params | See references/api-migrations.md |
| `useRef()` no arg | → `useRef(null)` | Inline fix  add `null` |
| Legacy Context | → `createContext` | [→ api-migrations.md#legacy-context](references/api-migrations.md#legacy-context) |
| String refs `this.refs.x` | → `createRef()` | [→ api-migrations.md#string-refs](references/api-migrations.md#string-refs) |
| `import React from 'react'` (unused) | Remove | Only if no `React.` usage in file |

## PropTypes Rule

Do **not** remove `.propTypes` assignments. The `prop-types` package still works as a standalone validator. React 19 only removes the built-in runtime checking from the React package  the package itself remains valid.

Add this comment above any `.propTypes` block:
```jsx
// NOTE: React 19 no longer runs propTypes validation at runtime.
// PropTypes kept for documentation and IDE tooling only.
```

## Read the Reference

For full before/after code for each migration, read **`references/api-migrations.md`**. It contains the complete patterns including edge cases for `forwardRef` with `useImperativeHandle`, `defaultProps` null vs undefined behavior, and legacy context provider/consumer cross-file migrations.
