# Next.js security

Grounded on 2026-12-12.

## Framework-specific hazards

| Hazard | Unsafe form | Safe form | Detector or control | Source |
|---|---|---|---|---|
| Unvalidated Server Action inputs and IDOR | Trusting TypeScript parameter types, accepting a full client `Item` object, or relying on page-level auth redirects | Validate `FormData`/arguments with a schema, check session and resource ownership (`where: { id: itemId, ownerId: session.user.id }`), and return minimal DTOs instead of raw DB rows | Security audit of every `'use server'` export; direct `curl -X POST` tests | <https://nextjs.org/docs/app/guides/data-security>, <https://nextjs.org/docs/app/guides/server-actions> |
| Server Action CSRF and reverse-proxy origin drift | Allowing overly broad origins or exposing mutating `GET` Route Handlers (Route Handlers have no built-in CSRF check) | Keep mutations in `POST` Server Actions or CSRF-protected `POST` Route Handlers; configure `experimental.serverActions.allowedOrigins` with exact `host[:port]` entries (`*` single label, leading `**` multi-label) when behind proxies that overwrite `x-forwarded-host`; note requests lacking an `Origin` header bypass the host comparison | Review `next.config.ts` `experimental.serverActions.allowedOrigins` and `GET` Route Handlers | <https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions>, <https://nextjs.org/docs/app/guides/data-security> |
| Server Action payload DoS | Raising `experimental.serverActions.bodySizeLimit` globally for file uploads | Keep `experimental.serverActions.bodySizeLimit` near its 1 MB default (allowing 10-20 KB for `multipart/form-data` overhead) rather than raising the limit globally for large uploads | Review `experimental.serverActions.bodySizeLimit` in `next.config.ts` | <https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions> |
| Sensitive values captured in inline Server Action closures | Capturing secrets or tokens inside inline `'use server'` closures and relying on automatic closure encryption alone | Re-read secrets from the server DAL inside the action instead of closing over them (captured variables round-trip through the client) | Inspect inline `'use server'` closures for captured secrets or tokens | <https://nextjs.org/docs/app/guides/data-security> |
| Accidental RSC secret/PII serialization | Passing raw ORM rows to Client Components or reading `process.env` in arbitrary UI modules | Return minimized DTOs from a DAL that alone reads `process.env`; enable `experimental: { taint: true }` and mark secret records/tokens with `experimental_taintObjectReference` and `experimental_taintUniqueValue` | React taint runtime errors when a tainted value crosses into a Client Component | <https://nextjs.org/docs/app/guides/data-security> |
| Leaking server secrets via `NEXT_PUBLIC_` | Prefixing API keys or credentials with `NEXT_PUBLIC_` or committing `.env.*` files | Keep secrets unprefixed (server-only by default), inline only public config under `NEXT_PUBLIC_`, and keep `.env.*` in `.gitignore` | Inspect `.next/static/` chunks and `.gitignore` | <https://nextjs.org/docs/app/guides/production-checklist>, <https://nextjs.org/docs/app/guides/self-hosting> |
| Proxy header leakage and Route Handler SSRF | Setting internal headers with `NextResponse.next({ headers })` (exposes them to the client) or forwarding arbitrary paths and incoming `Cookie`/`Authorization` headers to an upstream backend | Pass internal upstream headers via `NextResponse.next({ request: { headers } })`; in proxy Route Handlers map allowed paths through a fixed `Map`, pass `redirect: 'error'` to `fetch`, and attach only explicit headers | Audit `proxy.ts` and `app/api/**/route.ts` for `NextResponse.next` and `fetch` calls | <https://nextjs.org/docs/app/guides/backend-for-frontend> |
| Open redirects in callback Route Handlers | Redirecting directly to `request.nextUrl.searchParams.get('redirect_url')` | Parse `new URL(redirectUrl ?? '/', request.url)` and reject unless `destination.origin === request.nextUrl.origin` | Test callback routes with `redirect_url=https://evil.example` and `//evil.example` | <https://nextjs.org/docs/app/guides/backend-for-frontend> |
| XSS via served uploads or `next/image` SVG/SSRF | Serving uploaded files inline, enabling `images.dangerouslyAllowSVG: true` with `contentDispositionType: 'inline'`, enabling `images.dangerouslyAllowLocalIP: true` on public-input URLs, or using wildcard `remotePatterns` | Serve authorized downloads with `Content-Type: application/octet-stream` and `Content-Disposition: attachment`; keep `dangerouslyAllowLocalIP: false` and `dangerouslyAllowSVG: false` (use `<Image unoptimized />` for trusted SVGs, or retain `contentDispositionType: 'attachment'` and default `contentSecurityPolicy: "script-src 'none'; frame-src 'none'; sandbox;"`); note custom image loaders bypass all `images.*` security options | Audit `next.config.ts` `images` block and file-serving Route Handlers | <https://nextjs.org/docs/app/api-reference/components/image>, <https://nextjs.org/docs/app/guides/backend-for-frontend> |
| Missing or broken CSP nonces | Using `'unsafe-inline'` in production or adding nonces to statically prerendered pages | Generate a per-request nonce in `proxy.ts` (`Buffer.from(crypto.randomUUID()).toString('base64')`), set both `Content-Security-Policy` and `x-nonce` on request and response headers, include `'unsafe-eval'` only when `NODE_ENV === 'development'`, and opt pages into dynamic rendering (`await connection()`) because nonces are incompatible with static shells and PPR | Inspect response `Content-Security-Policy` headers and browser CSP violation console | <https://nextjs.org/docs/app/guides/content-security-policy> |
| CDN caching of authenticated Route Handlers | Setting `Cache-Control: public` with `max-age` or `s-maxage` on a Route Handler that enforces auth or rate limits | Never send `Cache-Control: public` on protected handlers, because CDN cache hits skip the handler and its credential and rate-limit checks | Inspect `Cache-Control` response headers on every authenticated Route Handler | <https://nextjs.org/docs/app/guides/backend-for-frontend> |

## Nonce-based CSP in `proxy.ts`

```ts
import { NextRequest, NextResponse } from 'next/server'

export function proxy(request: NextRequest) {
  const nonce = Buffer.from(crypto.randomUUID()).toString('base64')
  const isDev = process.env.NODE_ENV === 'development'
  const csp = `default-src 'self'; script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${isDev ? " 'unsafe-eval'" : ''}; object-src 'none'; frame-ancestors 'none';`
  const requestHeaders = new Headers(request.headers)
  requestHeaders.set('x-nonce', nonce)
  requestHeaders.set('Content-Security-Policy', csp)
  const response = NextResponse.next({ request: { headers: requestHeaders } })
  response.headers.set('Content-Security-Policy', csp)
  return response
}
```

## Sources

- <https://nextjs.org/docs/app/guides/data-security> (supports: Server Action direct POST exposure, input validation, IDOR ownership checks, DTO minimization, `experimental.taint`, `experimental_taintObjectReference`, `experimental_taintUniqueValue`, closure encryption)
- <https://nextjs.org/docs/app/guides/server-actions> (supports: Server Action security boundary, ownership lookup pattern, 1 MB default limit, action ID rotation)
- <https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions> (supports: `experimental.serverActions.allowedOrigins` matching rules, missing `Origin` bypass, `bodySizeLimit` 1 MB default and 10-20 KB multipart overhead)
- <https://nextjs.org/docs/app/guides/self-hosting> (supports: `NEXT_PUBLIC_` build-time inlining)
- <https://nextjs.org/docs/app/guides/production-checklist> (supports: `.env.*` `.gitignore` rule and `NEXT_PUBLIC_` discipline)
- <https://nextjs.org/docs/app/guides/backend-for-frontend> (supports: `NextResponse.next({ request: { headers } })` vs response headers, backend proxy allowlist `Map` and `redirect: 'error'`, callback open-redirect origin check, `Content-Disposition: attachment` on user uploads, CDN `Cache-Control: public` auth bypass)
- <https://nextjs.org/docs/app/api-reference/components/image> (supports: `dangerouslyAllowLocalIP: false` default since 16.0.0, `dangerouslyAllowSVG: false`, `contentDispositionType: 'attachment'`, default image CSP, custom loaders bypassing `images.*` security options)
- <https://nextjs.org/docs/app/guides/content-security-policy> (supports: per-request `x-nonce` and `Content-Security-Policy` in `proxy.ts`, dev-only `'unsafe-eval'`, dynamic rendering requirement and PPR incompatibility)
