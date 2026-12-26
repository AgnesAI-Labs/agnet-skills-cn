# Vue component testing

Grounded on 2026-12-12.

Load when the task writes or repairs tests.

Under the project's Vitest DOM setup (see `SKILL.md`), mount with `mount` from `@vue/test-utils`, which builds a Vue app holding the component and returns a wrapper for assertions <https://test-utils.vuejs.org/api>.

| Test smell | Fix |
|---|---|
| Asserting immediately after an async change, so the test reads stale DOM | `await flushPromises()` first; it flushes all resolved promise handlers before the assertion runs <https://test-utils.vuejs.org/api> |
| Reading `wrapper.vm` internals to verify behavior | Assert rendered output and `emitted()` events instead; internals change while behavior stays <https://test-utils.vuejs.org/api> |
| Mounted wrappers with `attachTo` leaking across tests through `document.body` | Call `wrapper.unmount()` after each test, or register `enableAutoUnmount(afterEach)` to destroy mounted wrappers automatically <https://test-utils.vuejs.org/api> |
| One `mount` covering a parent and every child at once when only one unit is under test | Use `shallowMount` to stub children and isolate the unit; keep full `mount` for integration paths <https://test-utils.vuejs.org/api> |
| Calling `setProps`, `setValue`, or `trigger` without `await`, or asserting right after a direct reactive state mutation | `await` `setProps`, `setValue`, and `trigger` directly (each returns a `Promise` that resolves after Vue updates the DOM); call `await nextTick()` after mutating external reactive state directly <https://test-utils.vuejs.org/api> |
| Driving a form without exercising the input | Use `setValue` for text, checkbox, radio, select, and contenteditable elements, then assert the emitted or rendered result <https://test-utils.vuejs.org/api> |
| Only unit mounts for a routed server-rendered flow | Cover user flows with `@nuxt/test-utils/e2e` or Playwright; mounts do not exercise routing, server routes, or hydration <https://nuxt.com/docs/4.x/getting-started/testing.md> <https://vuejs.org/guide/scaling-up/testing> |
| Testing a composable that uses lifecycle hooks or `provide`/`inject` by calling it directly | Wrap the composable in a host component helper (`createApp({ setup() { ... } })`) and call `app.unmount()` when testing `onUnmounted` <https://vuejs.org/guide/scaling-up/testing> |
| Asserting `isVisible()` or clicking a checkbox to update `v-model` on a detached wrapper | Mount with `attachTo: document.body` so DOM visibility and native change events run, then unmount after the test <https://test-utils.vuejs.org/api> |
| Switching a Nuxt test file's environment with a `// @vitest-environment nuxt` comment | Route test files via Vitest project `include` globs instead; the comment skips the Nuxt Vite plugins configured by `defineVitestProject` <https://nuxt.com/docs/4.x/getting-started/testing> |
| Mutating shared global Nuxt app state across tests in the Nuxt environment | Avoid mutating global state or reset it in teardown; one global Nuxt app (including plugins and `app.vue`) initializes before tests run <https://nuxt.com/docs/4.x/getting-started/testing> |

```ts
import { expect, test } from 'vitest'
import { flushPromises, mount } from '@vue/test-utils'
import Counter from './Counter.vue'

test('increments on click', async () => {
  const wrapper = mount(Counter)
  await wrapper.find('button').trigger('click')
  await flushPromises()
  expect(wrapper.find('[data-testid="count"]').text()).toBe('1')
  wrapper.unmount()
})
```

## Sources

- https://test-utils.vuejs.org/api
- `SKILL.md` in this skill (Vitest `happy-dom` environment for component tests)
- https://nuxt.com/docs/4.x/getting-started/testing
- https://vuejs.org/guide/scaling-up/testing
