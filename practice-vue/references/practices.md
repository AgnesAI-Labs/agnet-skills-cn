# Vue component and composable practices

Grounded on 2026-12-12.

Load when the task reviews existing code or designs a public API.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Helper named `formatDate` that secretly holds component state | Name stateful composables `use*`, for example `useMouse()`; keep state inside and return refs the caller can use <https://vuejs.org/guide/reusability/composables> | Readers and auto-imports cannot tell stateful logic from pure helpers, so state gets shared or reset by accident |
| Child writes `props.count++` to change parent data | Treat props as read-only; the child emits an event and the parent updates its own state <https://vuejs.org/guide/components/props> | The next parent render overwrites the child's change, and data flow becomes hard to trace |
| `defineEmits(['save'])` or mixing type-based and runtime `defineEmits` arguments | Prefer type-based `defineEmits<{ save: [payload: { id: number }] }>()` by default; use the object validator form only when runtime payload validation is needed (the two forms cannot be combined) <https://vuejs.org/guide/typescript/composition-api> <https://vuejs.org/guide/components/events> | Invalid payloads pass unchecked, or combining type and runtime arguments fails compilation |
| camelCase listener in a template, `@saveData="..."` | Use kebab-case listeners in templates, `@save-data="..."` <https://vuejs.org/guide/components/events> | Listeners stop matching in in-DOM templates and behave inconsistently across builds |
| `v-for` with no `key`, or `:key="index"` | Give each item a unique stable key, `:key="item.id"`, so Vue can track identity across reorders <https://vuejs.org/guide/essentials/list> | Component state and form input values stick to the wrong row after a reorder or filter |
| Method call in the template for derived data, `{{ total() }}` | Use `computed`, which caches on its reactive dependencies and re-evaluates only when they change <https://vuejs.org/guide/essentials/computed> | The function runs on every render, which turns a cheap list into a slow one |
| Fetching once in `onMounted` plus again in a watcher | One `watch` with `{ immediate: true }` that fetches on mount and on every source change <https://vuejs.org/guide/essentials/watchers> | Two fetch paths drift apart and the component loads twice |
| Returning mutable internals from a composable | Return `readonly()` views for state callers must not write, and keep the writers private <https://vuejs.org/api/reactivity-core> | Any consumer mutates shared state and every other consumer sees the corruption |

```vue
<script setup lang="ts">
const emit = defineEmits({
  save: (payload: { id: number }) => payload.id > 0,
})

function onConfirm(id: number) {
  if (id > 0) emit('save', { id })
}
</script>
```

```vue
<script setup lang="ts">
defineProps<{
  items: readonly { id: number; name: string }[]
}>()
</script>

<template>
  <ul>
    <li v-for="item in items" :key="item.id">
      {{ item.name }}
    </li>
  </ul>
</template>
```

## Sources

- https://vuejs.org/guide/reusability/composables
- https://vuejs.org/guide/components/props
- https://vuejs.org/guide/components/events
- https://vuejs.org/guide/essentials/list
- https://vuejs.org/guide/essentials/computed
- https://vuejs.org/guide/typescript/composition-api
- https://vuejs.org/guide/essentials/watchers
- https://vuejs.org/api/reactivity-core
