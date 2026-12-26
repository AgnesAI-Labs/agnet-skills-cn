# Vue and Nuxt input and secret safety

Grounded on 2026-12-12.

Load when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| XSS through raw HTML | `<div v-html="userProvidedHtml">` or `h('div', { innerHTML: userProvidedHtml })` | Interpolate with `{{ userProvidedHtml }}`, which escapes through `textContent`; render HTML only from trusted strings <https://vuejs.org/guide/best-practices/security> | `vue/no-v-html`, on in `flat/recommended`, with `ignorePattern` for audited names <https://eslint.vuejs.org/rules/no-v-html> |
| `javascript:` URL in a link | `<a :href="userProvidedUrl">` | Sanitize URLs on the backend before saving them; never rely on a frontend check <https://vuejs.org/guide/best-practices/security> | Backend tests with `javascript:` payloads; review of every dynamic `href` |
| Clickjacking through user styles | `:style="userProvidedStyles"` | Bind an object with only the props users may control, such as `{ color: userProvidedColor }`; never render user content in `style` tags <https://vuejs.org/guide/best-practices/security> | Review of every dynamic `style` binding |
| User content compiled as a template | `createApp({ template: userString })` | Ship only static trusted templates; treat template compilation as code execution <https://vuejs.org/guide/best-practices/security> | Review of every `template:` string and every `mount()` target |
| Mounting on a node that holds server-rendered user content | Mounting the app on markup the server built from user input | Mount on an empty node the app fully controls <https://vuejs.org/guide/best-practices/security> | Review of `mount()` targets in SSR pages |
| Secret shipped to the browser or weak app secret | API key under `runtimeConfig.public`, a secret committed in `nuxt.config`, or a private `runtimeConfig` value rendered or passed to `useState()` | Keep secrets in server-only `runtimeConfig` keys, declare required ones with a Standard JSON Schema (or leave empty in config and supply via `NUXT_` env vars at deploy); never render them or pass them to `useState()`; set `NUXT_APP_SECRET` to at least 32 random bytes <https://nuxt.com/docs/4.x/guide/going-further/runtime-config> | Inspect the page payload for secret values; for schema-declared keys with no default, Nuxt warns at build and refuses to start until the `NUXT_` env var is provided |
| Unvalidated server input | `readBody(event)` used raw in a query, file path, or redirect | Validate with `getValidatedQuery` or `readValidatedBody` and a Standard Schema validator <https://github.com/nuxt/nuxt/blob/main/packages/nuxt/src/server/validate.ts> | Tests that send malformed bodies, oversized payloads, and wrong types |
| Server route that assumes only the app calls it | No session or capability check in the handler; every file under `server/` answers any HTTP client <https://nuxt.com/docs/4.x/directory-structure/server> | Verify the session and authorize the action inside the handler before touching data | Authenticated and anonymous requests logged in tests; anonymous writes rejected |
| JavaScript in event attributes | `<button :onclick="userProvidedJs">` or any user-fed `on*` binding | Never bind user strings to `on*` attributes; handle the event in code and treat the input as data <https://vuejs.org/guide/best-practices/security> | Review of every `on*` binding; tests that submit script strings as field values |
| Shared module state across SSR requests | Module-level `reactive()` singletons holding per-user data | Keep per-request state in a `Pinia` store, app-level `provide`, or Nuxt `useState()` instead of module singletons that survive across requests <https://vuejs.org/guide/scaling-up/ssr> | Two sequential SSR requests with different users; the second response holds no data from the first |
| Spoofed forwarded proxy headers | Calling `getRequestIP(event, { xForwardedFor: true })` or `getRequestHost`/`getRequestProtocol` with `xForwardedHost`/`xForwardedProto` without a proxy that overwrites those headers | Leave forwarded headers untrusted by default; enable those flags only behind a controlled proxy that overwrites the header rather than appending to it <https://nuxt.com/docs/4.x/guide/going-further/server-imports> | Tests sending forged `X-Forwarded-For` and `X-Forwarded-Host` headers directly to the server |
| Forwarding sensitive headers to external APIs | Passing all headers from `useRequestHeaders()` to a third-party API | Allowlist only the exact headers required by a trusted internal API; never proxy `host`, `x-forwarded-*`, `cf-connecting-ip`, `content-length`, or `content-type` blindly <https://nuxt.com/docs/4.x/getting-started/data-fetching> | Review every `useRequestHeaders` call for an explicit header allowlist and target origin |

```vue
<script setup lang="ts">
defineProps<{
  userProvidedString: string
}>()
</script>

<template>
  <!-- Escaped by Vue; no script inside can run. -->
  <h1>{{ userProvidedString }}</h1>
</template>
```

```ts
// server/api/items.post.ts
import { defineHandler, readValidatedBody } from 'nuxt/server'
import * as v from 'valibot'
import { saveItem } from '#server/utils/items'

const ItemSchema = v.object({
  name: v.pipe(v.string(), v.minLength(1)),
})

export default defineHandler(async (event) => {
  const body = await readValidatedBody(event, ItemSchema)
  return saveItem(body)
})
```

## Sources

- https://vuejs.org/guide/best-practices/security
- https://eslint.vuejs.org/rules/no-v-html
- https://nuxt.com/docs/4.x/guide/going-further/runtime-config
- https://nuxt.com/docs/4.x/guide/going-further/server-imports
- https://nuxt.com/docs/4.x/directory-structure/server
- https://nuxt.com/docs/4.x/getting-started/data-fetching
- https://github.com/nuxt/nuxt/blob/v4.7.1/packages/nuxt/src/server/validate.ts
- https://vuejs.org/guide/scaling-up/ssr
