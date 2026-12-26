# Next.js App Router practices

Grounded on 2026-12-12.

## Boundary and API design

| Bad practice | Best practice | Failure caused | Source |
|---|---|---|---|
| Putting `'use client'` on a layout or shared shell so one widget can use state | Push `'use client'` to leaf interactive files and pass Server Components as `children` or element props | Pulls the entire imported subtree into client JS bundles | <https://nextjs.org/docs/app/getting-started/server-and-client-components> |
| Exporting compound Client Components as static properties (`Menu.Item`) and rendering them from a Server Component | Export subcomponents as named exports (`Menu`, `MenuItem`) or consume the compound component from another Client Component | A Server Component receives a client reference instead of the function, so `Menu.Item` is `undefined` and React throws `Element type is invalid` | <https://nextjs.org/docs/app/guides/server-and-client-boundary> |
| Passing plain callbacks (`onClick`) from a Server Component or naming a Server Function prop without `Action` | Pass only serializable props across the boundary and name Server Function props `action` or `*Action` | Plain functions throw during RSC serialization, and the Next.js TypeScript plugin flags function props not named `action` or `*Action` | <https://nextjs.org/docs/app/guides/server-and-client-boundary> |
| Relying on convention to keep server data modules out of client imports | Add `import 'server-only'` at the top of DAL and `"use server"` modules | Client components can silently import server helpers until runtime failure or bundle leakage | <https://nextjs.org/docs/app/guides/data-security> |
| Fetching an internal Route Handler (`fetch('/api/...')`) from a Server Component | Call the shared server data function directly from the Server Component | Build-time prerendering fails because no server listens during `next build`, and on-demand renders pay an extra HTTP roundtrip | <https://nextjs.org/docs/app/guides/backend-for-frontend> |
| Hand-writing `{ params: Promise<{ id: string }> }` on Route Handlers or root layouts | Use the generated global helpers `RouteContext<'/users/[id]'>` and `LayoutProps<'/'>` (omitting route-group folders) | Types drift silently when dynamic segment folder names change | <https://nextjs.org/docs/app/api-reference/file-conventions/route> |
| Calling `redirect()`, `permanentRedirect()`, or `notFound()` inside a `try/catch` that swallows errors | Move navigation throws outside `try/catch`, or call `unstable_rethrow(err)` at the top of `catch` (cleaning up resources before it or in `finally`) | `catch` traps Next.js internal control-flow exceptions so `not-found.tsx` or redirects never run | <https://nextjs.org/docs/app/api-reference/functions/unstable_rethrow> |
| Calling `revalidatePath` or `updateTag` after `redirect()` in a Server Action | Run revalidation calls before `redirect()` | `redirect()` throws immediately, making trailing revalidation code unreachable and leaving stale data at the destination | <https://nextjs.org/docs/app/guides/server-actions> |
| Setting or deleting cookies (`cookies().set(...)`) or mutating state while rendering a Server Component | Perform cookie and database mutations only inside Server Actions or Route Handlers | Cookie writes fail during Server Component render because HTTP headers cannot be mutated after streaming begins, and GET renders become non-idempotent | <https://nextjs.org/docs/app/api-reference/functions/cookies> |
| Reading a synchronous database driver (such as `better-sqlite3`) directly in a Server Component without request gating | Call `await connection()` from `next/server` before the synchronous query (or `io()` inside `'use cache'` scopes) | Synchronous queries execute during build-time prerendering and bake build-machine data into static output | <https://nextjs.org/docs/app/api-reference/functions/connection> |
| Keeping `export const dynamic`, `revalidate`, `fetchCache`, `dynamicParams`, or `runtime` in routes when `cacheComponents: true` is set | Move cached reads into `'use cache'` helpers with `cacheLife()` and remove unsupported segment config exports | Cache Components rejects legacy route segment caching and runtime exports | <https://nextjs.org/docs/app/api-reference/file-conventions/route> |
| Exporting `runtime` in `proxy.ts` or sharing module-level state between `proxy.ts` and render routes | Keep `proxy.ts` stateless (pass data via headers, cookies, rewrites, or URL) and omit `runtime` | Exporting `runtime` in `proxy.ts` throws an error; Proxy can execute separately from render code | <https://nextjs.org/docs/app/api-reference/file-conventions/proxy> |
| Running startup telemetry or side-effect imports at top level of `layout.tsx` or `instrumentation.ts` | Place startup hooks in `export async function register()` inside root `instrumentation.ts`, gating Node.js vs Edge imports with `process.env.NEXT_RUNTIME` | Top-level side effects execute in incompatible runtimes or re-run across module evaluations | <https://nextjs.org/docs/app/guides/instrumentation> |
| Buffering large file uploads with `request.formData()` or proxying large bodies via `request.text()` in a Route Handler | Issue presigned direct-to-storage upload URLs, stream `request.body` to storage, or use `rewrites` for large proxied responses | Holds the entire payload in server RAM, risking OOM under concurrent uploads | <https://nextjs.org/docs/app/guides/backend-for-frontend> |
| Serving alternate formats (such as HTML vs Markdown) via `Accept` header rewrites without setting `Vary` | Return `Vary: Accept` on every negotiated Route Handler response | Shared CDNs or proxy caches serve Markdown responses to browsers or HTML to agents | <https://nextjs.org/docs/app/guides/backend-for-frontend> |

## Code shapes

Interleaving a Server Component inside a Client Component without pulling server code into the client bundle:

```tsx
// app/page.tsx (Server Component)
import { Modal } from '@/app/ui/modal' // 'use client'
import { Cart } from '@/app/ui/cart'   // Server Component

export default function Page() {
  return (
    <Modal title={<div>Your cart</div>}>
      <Cart />
    </Modal>
  )
}
```

Revalidation before redirect in a Server Action:

```ts
'use server'
import { updateTag } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPostAction(formData: FormData) {
  const id = await createPostInDal(formData)
  updateTag('posts')
  redirect(`/posts/${id}`)
}
```

## Sources

- <https://nextjs.org/docs/app/getting-started/server-and-client-components> (supports: `'use client'` leaf placement and interleaving Server Components via `children`)
- <https://nextjs.org/docs/app/guides/server-and-client-boundary> (supports: compound component static properties throwing `Element type is invalid`, serializable props, `action`/`*Action` TypeScript plugin rule)
- <https://nextjs.org/docs/app/guides/data-security> (supports: `import 'server-only'` in DAL and `'use server'` modules)
- <https://nextjs.org/docs/app/guides/backend-for-frontend> (supports: avoiding Server Component fetches to internal Route Handlers, streaming `request.body` and presigned uploads, `Vary: Accept` for content negotiation)
- <https://nextjs.org/docs/app/api-reference/file-conventions/route> (supports: global `RouteContext<'/...'>` helper and Cache Components incompatibility with `dynamic`/`revalidate`/`fetchCache`/`dynamicParams`/`runtime` exports)
- <https://nextjs.org/docs/app/guides/preventing-flash-before-hydration> (supports: global `LayoutProps<'/'>` helper)
- <https://nextjs.org/docs/app/api-reference/functions/unstable_rethrow> (supports: rethrowing `redirect()`, `permanentRedirect()`, and `notFound()` inside `try/catch`)
- <https://nextjs.org/docs/app/guides/server-actions> (supports: placing revalidation before `redirect()` because `redirect()` throws)
- <https://nextjs.org/docs/app/api-reference/functions/cookies> (supports: cookie mutations allowed only in Server Functions and Route Handlers)
- <https://nextjs.org/docs/app/api-reference/functions/connection> (supports: `await connection()` for synchronous drivers like `better-sqlite3` and `io()` inside `'use cache'`)
- <https://nextjs.org/docs/app/api-reference/file-conventions/proxy> (supports: `runtime` config throwing in `proxy.ts` and avoiding shared globals between Proxy and render code)
- <https://nextjs.org/docs/app/guides/instrumentation> (supports: `register()` in `instrumentation.ts` and `process.env.NEXT_RUNTIME` gating)
