# Next.js performance

Grounded on 2026-12-12.

## Profiling and measurement

Run measurements against a production build (`pnpm build && pnpm start`) before changing code, except where a tool targets `next dev`.

```sh
# Turbopack Bundle Analyzer (Next.js 16.1+); save and export JSONL snapshots (16.4+)
pnpm next analyze --output --snapshot before
pnpm next analyze export --snapshot before > bundle-before.jsonl

# V8 CPU profiles saved to .next-profiles/ on exit
pnpm next build --experimental-cpu-prof
pnpm next start --experimental-cpu-prof

# React production Profiler build and Node.js build heap profile
pnpm next build --profile
node --heap-prof node_modules/next/dist/bin/next build
```

- Bundle analysis on Webpack builds uses `@next/bundle-analyzer` with `ANALYZE=true pnpm build` (<https://nextjs.org/docs/app/guides/package-bundling>).
- Development diagnostics: `next experimental-request-insights` inspects recent App Router request timelines (<https://nextjs.org/docs/app/api-reference/cli/next>), and `logging: { fetches: { fullUrl: true, hmrRefreshes: true }, serverFunctions: true }` in `next.config.ts` logs fetch URLs, HMR cache hits, and Server Function durations (<https://nextjs.org/docs/app/api-reference/config/next-config-js/logging>).
- Real-user Web Vitals (TTFB, FCP, LCP, INP, CLS, including `navigationType: "soft-navigation"`): isolate `useReportWebVitals` from `next/web-vitals` inside one small `'use client'` module imported by root layout, passing a module-level stable callback so metrics are not duplicated (<https://nextjs.org/docs/app/api-reference/functions/use-report-web-vitals>).
- Lab audit: run Lighthouse in incognito against `next build && next start` (<https://nextjs.org/docs/app/guides/production-checklist>), and wire OpenTelemetry in `instrumentation.ts` `register()` (<https://nextjs.org/docs/app/guides/instrumentation>).

## Changes that reliably matter

| Optimization | Concrete mechanism | How to measure | Source |
|---|---|---|---|
| Move transform-only UI libraries to Server Components | Render syntax highlighters, markdown parsers, and static charts in Server Components so only HTML ships to the browser | Diff client route JS bytes in `next analyze --output --snapshot` before and after | <https://nextjs.org/docs/app/guides/package-bundling> |
| Trim barrel-file imports | Add third-party barrel packages to `experimental.optimizePackageImports` in `next.config.ts` (skip built-in defaults such as `lucide-react`, `date-fns`, `lodash-es`, `@mui/material`, `recharts`, and `effect`) | Compare module count and chunk bytes in `next analyze` and dev/build times | <https://nextjs.org/docs/app/api-reference/config/next-config-js/optimizePackageImports> |
| Lazy-load large, rarely opened Client Components | Load modals or heavy editors with `next/dynamic` inside `startTransition` (avoiding ancestor `<Suspense>` flashes), or preload via hover/focus or `<Activity mode="hidden">`; do not lazy-load small components (extra request overhead), and note dynamically importing a Client Component from a Server Component does not code-split | Compare initial route JS in `next analyze` and INP on open interaction | <https://nextjs.org/docs/app/guides/lazy-loading> |
| Tune `next/image` for LCP and transfer size | Set `preload` (replaces deprecated `priority` since 16.0.0) plus `fetchPriority="high"` on the single known LCP hero image, or `loading="eager"` plus `fetchPriority="high"` for above-the-fold images; always set `sizes` on `fill` or responsive images (omitting `sizes` assumes `100vw`); consider `images.formats: ['image/avif', 'image/webp']` (about 20% smaller than WebP but about 50% slower first encode and separate disk cache per format) | Check LCP and transferred image bytes in DevTools Network and Lighthouse | <https://nextjs.org/docs/app/api-reference/components/image> |
| Cap self-hosted image memory and disk cache | Tune `images.maximumResponseBody` (50 MB default, added 16.1.2) and `images.maximumDiskCacheSize` (50% of free disk at startup by default, added 16.1.7) on constrained servers; check sharp's Linux memory allocator note on glibc hosts | Monitor server RSS and `<distDir>/cache/images` size under load | <https://nextjs.org/docs/app/api-reference/components/image>, <https://nextjs.org/docs/app/guides/self-hosting> |
| Self-host fonts with zero CLS | Load fonts via `next/font/google` (variable fonts preferred) or `next/font/local` with `adjustFontFallback` (`true` default for Google, `'Arial'` default for local) instead of external `<link>` stylesheets | Check CLS and external font requests in Lighthouse | <https://nextjs.org/docs/app/api-reference/components/font> |
| Defer third-party scripts per route | Place `next/script` in the specific layout/page that needs it rather than root layout, use `strategy="afterInteractive"` (default) or `strategy="lazyOnload"` (note `strategy="worker"` does not work with App Router), and set `id` on inline scripts | Check TBT and INP in Lighthouse | <https://nextjs.org/docs/app/guides/scripts> |
| Opt native or heavy server packages out of bundling | Add unbundled Node.js dependencies not in Next.js's built-in list (which already includes `sharp`, `pg`, `pino`, `better-sqlite3`, `@node-rs/argon2`) to `serverExternalPackages` in `next.config.ts` | Compare server bundle size in `next analyze` (server filter) and `next build` duration | <https://nextjs.org/docs/app/api-reference/config/next-config-js/serverExternalPackages> |
| Lower initial server startup RAM | Set `experimental.preloadEntriesOnStart: false` in `next.config.ts` when cold startup memory matters more than first-request latency (pages stay loaded once visited) | Measure `next start` RSS immediately after boot | <https://nextjs.org/docs/app/guides/memory-usage> |

## Sources

- <https://nextjs.org/docs/app/guides/package-bundling> (supports: `next analyze` in 16.1+, `--output --snapshot`, `next analyze export` in 16.4+, `@next/bundle-analyzer`, moving heavy render-only work to Server Components)
- <https://nextjs.org/docs/app/api-reference/cli/next> (supports: `--experimental-cpu-prof`, `--profile`, `next experimental-request-insights`)
- <https://nextjs.org/docs/app/guides/memory-usage> (supports: `node --heap-prof`, `experimental.preloadEntriesOnStart: false`)
- <https://nextjs.org/docs/app/api-reference/config/next-config-js/logging> (supports: `logging.fetches.fullUrl`, `logging.fetches.hmrRefreshes`, `logging.serverFunctions`)
- <https://nextjs.org/docs/app/api-reference/functions/use-report-web-vitals> (supports: `useReportWebVitals` metrics, `soft-navigation`, stable callback, isolated `'use client'` module)
- <https://nextjs.org/docs/app/guides/production-checklist> (supports: Lighthouse in incognito against `next build && next start`)
- <https://nextjs.org/docs/app/guides/instrumentation> (supports: OpenTelemetry setup in `instrumentation.ts` `register()`)
- <https://nextjs.org/docs/app/api-reference/config/next-config-js/optimizePackageImports> (supports: `experimental.optimizePackageImports` and built-in default package list)
- <https://nextjs.org/docs/app/guides/lazy-loading> (supports: `next/dynamic` with `startTransition`, hover/focus preload, `<Activity mode="hidden">`, small-component request overhead, no code-splitting for Server Component dynamic import of Client Components)
- <https://nextjs.org/docs/app/api-reference/components/image> (supports: `preload` replacing deprecated `priority` in 16.0.0, `fetchPriority="high"`, `sizes` vs `100vw`, AVIF trade-offs, `maximumResponseBody` 50 MB in 16.1.2, `maximumDiskCacheSize` 50% disk in 16.1.7)
- <https://nextjs.org/docs/app/guides/self-hosting> (supports: glibc Linux memory allocator note for sharp)
- <https://nextjs.org/docs/app/api-reference/components/font> (supports: `next/font/google`, `next/font/local`, variable fonts, `adjustFontFallback` defaults)
- <https://nextjs.org/docs/app/guides/scripts> (supports: layout-scoped `next/script`, `afterInteractive`/`lazyOnload`, `worker` unsupported in App Router, required `id` on inline scripts)
- <https://nextjs.org/docs/app/api-reference/config/next-config-js/serverExternalPackages> (supports: `serverExternalPackages` and built-in default external packages)
