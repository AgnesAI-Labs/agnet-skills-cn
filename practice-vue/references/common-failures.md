# Vue and Nuxt failure repair

Grounded on 2026-12-12.

Load when a build, test, or run fails and the cause is not yet known.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| Console shows `Maximum recursive updates exceeded` <https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/scheduler.ts> | A watcher, computed, or effect writes to a value it also reads, directly or through a cycle | Break the cycle: guard the write with a comparison, move the write out of the tracked scope, or split the state | The message is gone and the effect runs once per change |
| Console shows `Hydration node mismatch` with server and client HTML <https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/hydration.ts> | Server and client rendered different markup, often from invalid HTML nesting (such as `<div>` inside `<p>`), `Date.now()`, `Math.random()`, or a browser-only API read during SSR | Fix invalid HTML nesting and move nondeterministic or client-only output into `onMounted()` or a client-only branch so the first render matches | Dev SSR renders with no hydration warning |
| Console shows `Extraneous non-props attributes (...)` <https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/componentRenderUtils.ts> | Attributes fall through onto a component with more than one root node, so Vue has nowhere to put them | Give the component a single root element, or bind the attributes explicitly where they belong | The warning is gone and classes, listeners, and styles land on the intended node |
| Console shows `inject() can only be used inside setup() or functional components.` <https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/apiInject.ts> | `inject()` runs outside `setup()`, for example in a plain helper or a late callback | Call `inject()` at the top of `setup()` and pass the value down as an argument | The message is gone and the injected value resolves |
| Server request fails with `500` starting with `[NUXT_E8012]` <https://github.com/nuxt/nuxt/blob/v4.7.1/packages/nitro-server/src/runtime/diagnostics.ts> | A `nuxt/server` helper (`readValidatedBody`, `getValidatedQuery`, `handleCors`, `useSession`) received an h3 event from the auto-imported `defineEventHandler` | Import `defineHandler` explicitly from `nuxt/server` in the same file as the helpers | The route answers without `NUXT_E8012` <https://nuxt.com/docs/4.x/getting-started/upgrade#nuxt_e8012> |
| Server route throws `[NUXT_E8016]` <https://github.com/nuxt/nuxt/blob/v4.7.1/packages/nitro-server/src/runtime/diagnostics.ts> | `defineHandler` from `nuxt/server` received an h3 object handler (`{ handler, onRequest, onBeforeResponse }`) instead of a function | Pass the handler function directly to `defineHandler`, or import `defineEventHandler` from `h3` for h3-only hooks | The route starts and serves requests cleanly |
| `nuxt dev` fails with `Cannot find package '...' imported from .nuxt/dev/index.mjs` under Nitro v3 <https://nuxt.com/docs/4.x/getting-started/upgrade#what-changes-with-nitro-v3> | Server code imports a transitive package not listed in `package.json`, which Nitro v3 leaves external | Add the imported package explicitly to `package.json` dependencies | `nuxt dev` and `nuxt build` resolve the import |
| `deriveSecret` or `nuxt/server` `useSession` throws a `500` naming `NUXT_APP_SECRET` <https://nuxt.com/docs/4.x/guide/going-further/server-imports> | `runtimeConfig.appSecret` is unset or shorter than 32 characters (or a digit-only value was parsed as a number by `destr` under Nitro v2) | Set `NUXT_APP_SECRET` to at least 32 random bytes (for example from `openssl rand -base64 32`), quoting digit-only values | Session and secret derivation succeed in production build |
| Watcher keeps firing or leaks memory after component unmount <https://vuejs.org/guide/essentials/watchers#stopping-a-watcher> | `watch` or `watchEffect` was created inside an async callback (such as `setTimeout`) instead of synchronously in `setup()` | Create watchers synchronously inside `<script setup>`, or save and call the returned stop handle manually | Effect stops running after unmount |

## Sources

- https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/scheduler.ts
- https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/hydration.ts
- https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/componentRenderUtils.ts
- https://github.com/vuejs/core/blob/v3.5.47/packages/runtime-core/src/apiInject.ts
- https://vuejs.org/guide/scaling-up/ssr
- https://github.com/nuxt/nuxt/blob/v4.7.1/packages/nitro-server/src/runtime/diagnostics.ts
- https://nuxt.com/docs/4.x/getting-started/upgrade
- https://nuxt.com/docs/4.x/guide/going-further/server-imports
- https://vuejs.org/guide/essentials/watchers
