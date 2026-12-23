---
name: react18-string-refs
name_ar: "مراجع النصوص في React 18"
name_zh: "字符串 ref 迁移"
description_ar: "يوفر أنماط الترحيل الدقيقة لمراجع النصوص في React (ref=\"name\" + this.refs.name) إلى React.createRef() في المكونات الصنفية. استخدم هذه المهارة كلما رحّلت استخدام مراجع النصوص - بما في ذلك مراجع العنصر المفرد، والمراجع المتعددة في المكون، والمراجع في القوائم، ومراجع الاستدعاء، والمراجع الممررة إلى المكونات الفرعية. استخدم هذه المهارة دائمًا قبل كتابة أي شيفرة ترحيل للمراجع - نمط المراجع المتعددة في القائمة معقد بشكل خاص، وهذه المهارة تمنع أشهر الأخطاء. استخدمها لترحيل React 18.3.1 (تحذير مراجع النصوص) وترحيل React 19 (إزالة مراجع النصوص)."
description: "Provides exact migration patterns for React string refs (ref=\"name\" + this.refs.name) to React.createRef() in class components. Use this skill whenever migrating string ref usage - including single element refs, multiple refs in a component, refs in lists, callback refs, and refs passed to child components. Always use this skill before writing any ref migration code - the multiple-refs-in-list pattern is particularly tricky and this skill prevents the most common mistakes. Use it for React 18.3.1 migration (string refs warn) and React 19 migration (string refs removed)."
description_zh: "把 React 字符串 ref（ref=name + this.refs.name）迁到 React.createRef()：覆盖单元素、多 ref、列表内 ref、回调 ref 与传给子组件的模式；React 18.3.1 警告、React 19 移除。迁 ref 前先看模式对照。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Replace the string refs with createRef"
  - "Migrate the refs inside this list"
examples_zh:
  - "把字符串 ref 换成 createRef"
  - "迁一下列表里的这些 ref"
examples_ar:
  - "استبدل مراجع النصوص بـ createRef"
  - "رحّل المراجع داخل هذه القائمة"
author: GitHub
version: 1.0.0
tags:
  - react18
  - string
  - refs
  - content
  - github
license: MIT
---

# React 18 String Refs Migration

String refs (`ref="myInput"` + `this.refs.myInput`) were deprecated in React 16.3, warn in React 18.3.1, and are **removed in React 19**.

## Quick Pattern Map

| Pattern | Reference |
|---|---|
| Single ref on a DOM element | [→ patterns.md#single-ref](references/patterns.md#single-ref) |
| Multiple refs in one component | [→ patterns.md#multiple-refs](references/patterns.md#multiple-refs) |
| Refs in a list / dynamic refs | [→ patterns.md#list-refs](references/patterns.md#list-refs) |
| Callback refs (alternative approach) | [→ patterns.md#callback-refs](references/patterns.md#callback-refs) |
| Ref passed to a child component | [→ patterns.md#forwarded-refs](references/patterns.md#forwarded-refs) |

## Scan Command

```bash
# Find all string ref assignments in JSX
grep -rn 'ref="' src/ --include="*.js" --include="*.jsx" | grep -v "\.test\."

# Find all this.refs accessors
grep -rn "this\.refs\." src/ --include="*.js" --include="*.jsx" | grep -v "\.test\."
```

Both should be migrated together - find the `ref="name"` and the `this.refs.name` accesses for each component as a pair.

## The Migration Rule

Every string ref migrates to `React.createRef()`:

1. Add `refName = React.createRef();` as a class field (or in constructor)
2. Replace `ref="refName"` → `ref={this.refName}` in JSX
3. Replace `this.refs.refName` → `this.refName.current` everywhere

Read `references/patterns.md` for the full before/after for each case.
