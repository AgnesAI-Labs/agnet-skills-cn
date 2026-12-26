# Next.js common failures

Grounded on 2026-12-12.

## Build, prerender, and runtime failure triage

| Symptom | Cause | Fix | Confirm | Source |
|---|---|---|---|---|
| `Missing Suspense boundary with useSearchParams` during `next build` | `useSearchParams()` ran outside `<Suspense>`, opting the page into full CSR bailout | Wrap the smallest child component calling `useSearchParams()` in `<Suspense>`, pass the `searchParams` promise from a Server Component and read it with `use()`, or call `await connection()` for dynamic rendering | Run `pnpm exec next build --debug-prerender` and verify zero CSR bailout errors | <https://nextjs.org/docs/messages/missing-suspense-with-csr-bailout> |
| `Uncached data was accessed outside of <Suspense>` or `Next.js encountered uncached/runtime data during prerendering or a navigation` (often blaming `/_not-found`) | With `cacheComponents: true`, uncached I/O, `cookies()`, `headers()`, `params`, `searchParams`, or a short cache (`expire < 5m`, `stale < 30s`, or `revalidate: 0`) ran above `<Suspense>`; `/_not-found` fails when the root layout does this | Push the read and a `<Suspense>` boundary down to the leaf, pass `params`/`searchParams` as a promise without awaiting at the top, add `generateStaticParams`, wrap static data in `'use cache'`, or opt one segment out with `export const instant = false` | Run `pnpm exec next build --debug-prerender --debug-build-paths=/route` | <https://nextjs.org/docs/messages/blocking-route>, <https://nextjs.org/docs/messages/blocking-prerender-runtime>, <https://nextjs.org/docs/messages/blocking-prerender-dynamic> |
| `Cannot access Date.now(), Date(), or new Date() before other uncached data or Request data in a Server Component` | Reading wall-clock time before request/uncached data breaks prerender determinism | Use `performance.now()` for elapsed timing, move build-time timestamps into `'use cache'`, render user-local dates in a Client Component, or guard server-side time checks with `await connection()` inside `<Suspense>` | Run `pnpm exec next build --debug-prerender` | <https://nextjs.org/docs/messages/next-prerender-current-time> |
| `DynamicServerError - Dynamic Server Usage` at build time | `cookies()` or `headers()` was called inside `setTimeout`, `setInterval`, or an unawaited promise after Async Context detached | Read `cookies()`/`headers()` in the request call stack before entering the timer or callback, and await all promises that read request APIs | Run `pnpm build` | <https://nextjs.org/docs/messages/dynamic-server-error> |
| `Text content does not match server-rendered HTML` (hydration mismatch) | Invalid HTML nesting (`<p>` in `<p>`, `<div>` in `<p>`, nested `<a>`/`<button>`), `typeof window !== 'undefined'` branching, `toLocaleDateString()` server vs browser locale mismatch, or iOS auto-linking | Fix HTML nesting; for browser-only UI use `use(browser())` inside `<Suspense>` or `next/dynamic` with `ssr: false` in a Client Component; for locale dates/themes run a pre-paint inline script with `suppressHydrationWarning` on that element | Run `TZ=UTC LANG=ja_JP.UTF-8 pnpm dev` and inspect browser console for zero hydration errors | <https://nextjs.org/docs/messages/react-hydration-error>, <https://nextjs.org/docs/app/guides/preventing-flash-before-hydration> |
| `Failed to find Server Action` or `Server Reference ID did not match the expected format` | Client browser still holds assets from a prior build (action IDs rotate at most every 14 days), or self-hosted instances built with different encryption keys | Set a shared build-time base64 AES key (16, 24, or 32 bytes; Next.js generates 32 bytes by default) in `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` across all instances, configure `deploymentId` in `next.config.ts` to trigger hard navigation on skew, and show a retry/refresh path | Deploy two instances with the same key and `deploymentId` and submit an action | <https://nextjs.org/docs/messages/failed-to-find-server-action>, <https://nextjs.org/docs/app/guides/self-hosting> |
| `React client hook in Server Component` | A module without `'use client'` imports `useState`, `useEffect`, or another client hook | Add `'use client'` as the first line before imports in the leaf interactive module | Run `pnpm build` | <https://nextjs.org/docs/messages/react-client-hook-in-server-component> |
| `next/image` `Un-configured Host` error on a remote URL | Protocol, hostname, port, pathname glob, or `search` string does not match `images.remotePatterns` exactly; `new URL(...)` without query sets `search: ''`, rejecting query strings | Configure an exact object entry in `images.remotePatterns` and omit `search` if arbitrary query strings are expected | Render the route in `pnpm dev` and verify the `/_next/image` request returns 200 | <https://nextjs.org/docs/messages/next-image-unconfigured-host> |
| `ssr: false is not allowed with next/dynamic in Server Components` | `dynamic(() => import(...), { ssr: false })` was called directly inside a Server Component | Move the `next/dynamic` wrapper into a `'use client'` file and import that wrapper from the Server Component | Run `pnpm build` | <https://nextjs.org/docs/app/guides/lazy-loading> |
| POST or upload request body silently truncated at 10 MB when `proxy.ts` exists | Proxy buffers request bodies up to `experimental.proxyClientMaxBodySize` (10 MB default), logs a warning, and forwards a partial body without returning an error | Exclude upload routes in `proxy.ts` `config.matcher` or raise `experimental.proxyClientMaxBodySize` | Send a >10 MB payload and check received byte count and server logs | <https://nextjs.org/docs/app/api-reference/config/next-config-js/proxyClientMaxBodySize>, <https://nextjs.org/docs/app/guides/backend-for-frontend> |
| Runtime error calling `cookies()` or `headers()` inside `after()` in a Server Component | Server Components cannot read Request-time APIs inside `after()` because it runs after React rendering completes | Read `cookies()` or `headers()` during the Server Component render and pass the extracted values into the `after()` closure (Route Handlers and Server Functions may call them inside `after()`) | Request the route in `pnpm dev` and confirm `after()` completes cleanly | <https://nextjs.org/docs/app/api-reference/functions/after> |
| Out-of-memory crash during `next build` (`Running TypeScript` or `Generating static pages`) | Prerender/server source maps or large dependency graphs exhaust Node.js heap | Inspect with `next build --experimental-debug-memory-usage` (send `SIGUSR2` for a heap snapshot) and set `enablePrerenderSourceMaps: false`, `experimental.serverSourceMaps: false`, and `productionBrowserSourceMaps: false` | Run `pnpm build` and check peak heap output | <https://nextjs.org/docs/app/guides/memory-usage> |

## Diagnostic commands

```sh
# Unminified prerender stack traces for one or more routes
pnpm exec next build --debug-prerender --debug-build-paths=/dashboard

# Continuous build memory telemetry and SIGUSR2 heap snapshots
pnpm exec next build --experimental-debug-memory-usage

# Catch server/client locale and timezone hydration bugs locally
TZ=UTC LANG=ja_JP.UTF-8 pnpm dev
```

## Sources

- <https://nextjs.org/docs/messages/missing-suspense-with-csr-bailout> (supports: `Missing Suspense boundary with useSearchParams` causes, fixes, and `next build --debug-prerender`)
- <https://nextjs.org/docs/messages/blocking-route> (supports: `Uncached data was accessed outside of <Suspense>` causes and `params`/`searchParams` promise forwarding)
- <https://nextjs.org/docs/messages/blocking-prerender-runtime> (supports: runtime data prerender errors, short cache thresholds `< 5m`/`< 30s`/`0`, `/_not-found` root-layout trap, `export const instant = false`, and `--debug-build-paths`)
- <https://nextjs.org/docs/messages/blocking-prerender-dynamic> (supports: uncached data prerender errors and `<Suspense>` fallback determinism gotchas)
- <https://nextjs.org/docs/messages/next-prerender-current-time> (supports: `Date.now()`/`new Date()` prerender error and `performance.now()`/`connection()` fixes)
- <https://nextjs.org/docs/messages/dynamic-server-error> (supports: `DynamicServerError` when Async Context is lost across timers or unawaited promises)
- <https://nextjs.org/docs/messages/react-hydration-error> (supports: hydration mismatch causes, `use(browser())`, `ssr: false`, `suppressHydrationWarning`, and iOS `format-detection` meta tag)
- <https://nextjs.org/docs/app/guides/preventing-flash-before-hydration> (supports: `TZ=UTC LANG=ja_JP.UTF-8` local reproduction and pre-paint inline script pattern)
- <https://nextjs.org/docs/messages/failed-to-find-server-action> (supports: `Failed to find Server Action` and `Server Reference ID did not match the expected format` causes and `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY`)
- <https://nextjs.org/docs/app/guides/self-hosting> (supports: `deploymentId` skew protection and `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` build-time 16/24/32-byte AES key alignment)
- <https://nextjs.org/docs/messages/react-client-hook-in-server-component> (supports: client hook in Server Component error and `'use client'` fix)
- <https://nextjs.org/docs/messages/next-image-unconfigured-host> (supports: exact `images.remotePatterns` matching and `new URL` empty `search` trap)
- <https://nextjs.org/docs/app/guides/lazy-loading> (supports: `ssr: false` disallowed in Server Components)
- <https://nextjs.org/docs/app/api-reference/config/next-config-js/proxyClientMaxBodySize> (supports: 10 MB default Proxy body buffering and silent truncation)
- <https://nextjs.org/docs/app/guides/backend-for-frontend> (supports: excluding upload routes in `proxy.ts` matcher)
- <https://nextjs.org/docs/app/api-reference/functions/after> (supports: `cookies()`/`headers()` restriction inside `after()` in Server Components)
- <https://nextjs.org/docs/app/guides/memory-usage> (supports: `--experimental-debug-memory-usage`, `SIGUSR2` heap snapshots, and disabling prerender/server/browser source maps)
