# Next.js concurrency

Grounded on 2026-12-12.

Next.js runs Server Components, Route Handlers, Server Actions, and `proxy.ts` on the Node.js event loop, serving concurrent requests in one process on self-hosted `next start` or across isolated instances on serverless hosts. Per-request data isolation relies on Async Context and `React.cache`, while the browser client dispatches Server Actions sequentially one at a time. Non-blocking post-response work belongs in `after()` or `event.waitUntil()` for best-effort side effects, or in a durable background job queue when completion must survive timeouts and restarts.

## Concurrency hazards

| Hazard | Unsafe form | Safe form | Detector or control | Source |
|---|---|---|---|---|
| Client-side Server Action serialization | Calling `Promise.all([actionA(), actionB()])` from a Client Component or using Server Actions for parallel reads | Run parallel I/O inside a single Server Action, fetch in parallel in a Server Component, or call a Route Handler for concurrent non-mutation reads | Network tab waterfall inspection; review client code calling Server Actions in `Promise.all` | <https://nextjs.org/docs/app/guides/server-actions>, <https://nextjs.org/docs/app/getting-started/mutating-data> |
| Sequential request waterfalls in Server Components | Awaiting independent `fetch` or ORM calls one after another (`const a = await getA(); const b = await getB()`) | Start independent requests eagerly and await `Promise.all` or `Promise.allSettled`, preload before blocking checks (`void getItem(id)` backed by `fetch` memoization or `React.cache`), and place sibling `<Suspense>` boundaries so sections stream independently | Browser DevTools Network waterfall and React DevTools Suspense timeline | <https://nextjs.org/docs/app/getting-started/fetching-data>, <https://nextjs.org/docs/app/guides/streaming> |
| Cross-request state leak or multi-instance drift | Storing per-request data, caches, or rate-limit counters in module-level `Map` or global variables | Use `React.cache()` for request-scoped ORM deduplication (isolated per request), `'use cache: remote'` with external `cacheHandlers` (Redis/S3) and `refreshTags()` for multi-instance tag coordination (setting `cacheMaxMemorySize: 0` with custom `cacheHandler`), and an external store for rate limits | Load tests across concurrent users and multiple `next start` replicas | <https://nextjs.org/docs/app/getting-started/fetching-data>, <https://nextjs.org/docs/app/guides/self-hosting>, <https://nextjs.org/docs/app/guides/backend-for-frontend> |
| Dropped background promises or non-durable `after()` work | Firing an unawaited promise after returning a response, or using `after()` for payments, emails, or multi-step jobs | Use `after()` from `next/server` (or `event.waitUntil()` in `proxy.ts`) only for best-effort work such as logging/analytics (runs even on errors, `redirect()`, and `notFound()`; self-hosted `next start` drains on `SIGINT`/`SIGTERM`, recommended 10-30 s); use a durable queue such as Workflow SDK (`'use workflow'` / `'use step'`) when losing work on `maxDuration` or crash is a bug | Review Route Handlers and Server Actions for floating promises and `after()` callbacks | <https://nextjs.org/docs/app/api-reference/functions/after>, <https://nextjs.org/docs/app/guides/background-jobs>, <https://nextjs.org/docs/app/api-reference/file-conventions/proxy> |
| Streamed Route Handler cutoff and reverse-proxy buffering | Running long AI or multi-step streams inside a single Route Handler past `maxDuration`, or deploying behind nginx with default response buffering | Move long-lived or crash-resilient agents to background jobs instead of raising `maxDuration` (client disconnects discard remaining stream output); set `X-Accel-Buffering: no` in `next.config.ts` `headers()` for nginx and disable load-balancer buffering end-to-end | Test streaming chunks with `curl -N` through the production proxy | <https://nextjs.org/docs/app/api-reference/file-conventions/route>, <https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/maxDuration>, <https://nextjs.org/docs/app/guides/self-hosting> |
| Blocking parent render before streaming to Client Components | Awaiting slow data in a Server Component before passing it to a child Client Component | Start the promise in the Server Component without `await`, wrap the child in `<Suspense>`, and unwrap the promise in the Client Component with React `use(promise)` | Inspect TTFB and streaming chunks in browser DevTools | <https://nextjs.org/docs/app/getting-started/fetching-data>, <https://nextjs.org/docs/app/guides/server-and-client-boundary> |
| Custom `cacheHandler` losing `Buffer` and `Map` values across pods | Passing cache entries directly through `JSON.stringify`/`JSON.parse` to Redis or S3 | Explicitly serialize and restore `Buffer` (`rscData`) and `Map` (`segmentData`) entries and handle storage timeouts | Test client-side `<Link>` navigation and prefetch against multi-pod Redis cache; watch for `segmentData.get is not a function` | <https://nextjs.org/docs/app/guides/self-hosting> |

## Parallel fetch with request-scoped deduplication

```ts
// app/lib/data.ts
import { cache } from 'react'

export const getUser = cache(async (id: string) => {
  return db.query.users.findFirst({ where: eq(users.id, id) })
})
```

```tsx
// app/artist/[username]/page.tsx
export default async function Page({ params }: PageProps<'/artist/[username]'>) {
  const { username } = await params
  const [artist, albums] = await Promise.all([getArtist(username), getAlbums(username)])
  return <ArtistView artist={artist} albums={albums} />
}
```

## Sources

- <https://nextjs.org/docs/app/guides/server-actions> (supports: sequential client dispatch of Server Actions and parallelizing inside one action or Route Handler)
- <https://nextjs.org/docs/app/getting-started/mutating-data> (supports: sequential Server Function dispatch warning)
- <https://nextjs.org/docs/app/getting-started/fetching-data> (supports: `Promise.all`/`Promise.allSettled`, `React.cache` request-scoped memoization, preloading pattern, and passing pending promises to Client Component `use()`)
- <https://nextjs.org/docs/app/guides/streaming> (supports: sibling `<Suspense>` boundaries streaming independently and pushing dynamic access down)
- <https://nextjs.org/docs/app/api-reference/functions/after> (supports: `after()` best-effort semantics, execution on errors/`redirect`/`notFound`, and `maxDuration` limit)
- <https://nextjs.org/docs/app/guides/background-jobs> (supports: `after()` vs Workflow SDK `'use workflow'` / `'use step'` durability rules)
- <https://nextjs.org/docs/app/api-reference/file-conventions/proxy> (supports: `event.waitUntil(promise)` via `NextFetchEvent` in `proxy.ts`)
- <https://nextjs.org/docs/app/api-reference/file-conventions/route> (supports: `ReadableStream` responses ending at `maxDuration` and losing output on client disconnect)
- <https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/maxDuration> (supports: `maxDuration` scope for routes and page-level Server Actions)
- <https://nextjs.org/docs/app/guides/self-hosting> (supports: `cacheHandler`, `cacheMaxMemorySize: 0`, `Buffer`/`Map` serialization errors such as `segmentData.get is not a function`, `refreshTags()` multi-instance coordination, `X-Accel-Buffering: no`, and `SIGINT`/`SIGTERM` drain period of 10-30 s for `after()`)
- <https://nextjs.org/docs/app/guides/backend-for-frontend> (supports: in-memory rate limiters tracking per instance and resetting on restart, and serverless Route Handlers not sharing state across requests)
- <https://nextjs.org/docs/app/guides/server-and-client-boundary> (supports: passing pending promises from Server Components to Client Component `use()`)
