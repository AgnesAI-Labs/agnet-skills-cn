# Hono versions and sources

Grounded on 2026-12-12. The `hono`, `hono-openapi`, `@hono/node-server`, and Bun rows were checked again on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `hono` | 5.0.5 | 2026-12-22 | no EOL published (unconfirmed on 2026-12-12) | `https://github.com/honojs/hono/releases/tag/v5.0.5` |
| `hono` v4 line | 4.13.28 | 2026-12-22 | End of April 2027, security fixes only; the policy ends when Node.js 22 reaches end of life | `https://github.com/honojs/hono/issues/5707` |
| `@hono/node-server` | 2.1.13 | 2026-12-15 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/@hono/node-server` |
| `@hono/cli` | 1.0.0 | 2026-12-08 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/@hono/cli` |
| `create-hono` | 0.20.0 | 2026-12-08 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/create-hono` |
| `@hono/standard-validator` | 0.4.1 | 2026-10-26 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/@hono/standard-validator` |
| `@hono/zod-openapi` (OpenAPI 3.1 when an external schema is required; unpicked for TypeScript-only RPC) | 1.6.4 | 2026-12-04 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/@hono/zod-openapi` |
| `hono-openapi` (supports Hono v5 since 1.6.1) | 1.7.0 | 2026-12-21 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/hono-openapi` |
| `@cloudflare/vitest-plugin` | 1.11.3 | 2026-12-10 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/@cloudflare/vitest-plugin` |
| `wrangler` | 4.173.1 | 2026-12-10 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/wrangler` |
| `@cloudflare/vite-plugin` | 2.0.3 | 2026-12-10 | no EOL published (unconfirmed on 2026-12-12) | `https://registry.npmjs.org/@cloudflare/vite-plugin` |
| Bun (1.5 has breaking changes: `Bun.serve()` and `bun build` default to production) | 1.5.0 | 2026-12-18 | no EOL published (unconfirmed on 2026-12-12) | `https://endoflife.date/api/v1/products/bun/` |
| Deno | 2.9.9 | 2026-12-08 | no EOL published (unconfirmed on 2026-12-12) | `https://endoflife.date/api/v1/products/deno/` |

Runtime adapters, each on the `hono` v5 line (peer `hono` `>=4.13.9 || ^5.0.0-0`, except `@hono/node-server`):

| Runtime | Package | Version | Released |
|---|---|---|---|
| Node.js | `@hono/node-server` | 2.1.13 | 2026-12-15 |
| Cloudflare Workers | `@hono/cloudflare-workers` | 1.0.1 | 2026-10-08 |
| Bun | `@hono/bun` | 1.0.1 | 2026-10-08 |
| Deno | `@hono/deno` | 1.0.3 | 2026-10-08 |
| AWS Lambda | `@hono/aws-lambda` | 1.0.3 | 2026-12-12 |
| Lambda@Edge | `@hono/lambda-edge` | 1.0.3 | 2026-12-12 |
| Vercel | `@hono/vercel` | 1.0.1 | 2026-10-08 |
| Netlify | `@hono/netlify` | 1.0.2 | 2026-10-08 |
| Service Worker | `@hono/service-worker` | 1.0.1 | 2026-10-08 |
| Ant | `@hono/ant` | 1.0.0 | 2026-12-07 |

Runtime floors:

- Hono v5 requires Node.js 22.12.0 or later (`engines` of `hono` 5.0.5). Node.js 22 reaches end of life on 2027-04-30 (endoflife.date).
- `@hono/cli` 1.0.0 requires Node.js 22.15.0 or later (`engines` of `@hono/cli` 1.0.0).

## Maintenance evidence

| Pick or package | Latest checked | Archive status | Advisories seen |
|---|---|---|---|
| `hono` 5.0.5 | release tag `v5.0.5` | active | GHSA-mw99-gmf7-9h45 (high, `>= 5.0.0, < 5.0.5`) and GHSA-c3fr-c59r-vjqg (`>= 5.0.0, < 5.0.5`) patched in 5.0.5. GHSA-fp85-3h2p-83r3 (`>= 5.0.3, < 5.0.5`) patched in 5.0.5. GHSA-4g8q-x826-x59j and GHSA-j3r2-rrfw-mq2r (`>= 5.0.0, < 5.0.3`) patched in 5.0.3. OSV listed none of them for 5.0.1 on 2026-12-22, so read the GitHub advisory pages |
| `hono` v4 pins | v4 release line | active | GHSA-mw99-gmf7-9h45 (high, `< 4.13.28`), GHSA-c3fr-c59r-vjqg (`< 4.13.28`), and GHSA-fp85-3h2p-83r3 (`= 4.13.27`) patched in 4.13.28. GHSA-4g8q-x826-x59j, GHSA-j3r2-rrfw-mq2r, GHSA-35wx-x9pq-979x, GHSA-w7f3-43qv-6mx9, and GHSA-wc4m-2pcm-27j4 patched in 4.13.27. GHSA-fchq-xxfc-3c5m (low, AWS Lambda adapters, `< 4.13.26`) patched in 4.13.26. GHSA-586x-c76g-h528, GHSA-656w-x92q-369m, GHSA-mhwf-w6q6-q58w patched in 4.13.23. GHSA-74fm-fwc7-3fwp (`>= 4.13.11, <= 4.13.17`) and GHSA-39q9-qp46-w8xg (`>= 4.12.16, <= 4.13.17`) patched in 4.13.18. GHSA-4h7h-rv7c-7m2v (`>= 4.5.1, <= 4.13.15`) patched in 4.13.16. GHSA-92p4-j3wq-jmqx (`>= 4.5.1, <= 4.13.17`) and GHSA-h25j-2p75-qj33 (`>= 4.13.16, <= 4.13.17`) patched in 4.13.18. GHSA-46wx-v44x-9hh2 and GHSA-4m76-xfj5-7975 (`< 4.13.16`) patched in 4.13.16 |
| `@hono/node-server` 2.1.13 | registry | active | `GHSA-8wcc-wqxr-28qp` fixed in 2.1.10 and `GHSA-qhm2-7mpr-ghjp` fixed in 2.1.11. Eight advisories published on 2026-12-15 (seven moderate, one low) fixed in 2.1.13, among them `GHSA-v2xw-v38h-4hcm`: `serveStatic` without a `root` can read files outside the working directory; peer `hono` `^4 \|\| ^5.0.0-0` |
| `@hono/cli` 1.0.0 | registry | active | 0 published (unconfirmed on 2026-12-12) |
| `@hono/standard-validator` 0.4.1 | registry | active | 0 for validator packages; advisories affect `@hono/oauth-providers`; peer `hono` `>=4.11.2` |
| `@hono/zod-openapi` 1.6.4 | registry | active | `GHSA-mrhx-c7xc-m3w5` and `GHSA-m95q-7qp3-xv42` do not affect `zod` 4.6.7 (unconfirmed on 2026-12-12); peer `hono` `>=4.10.0` |
| `hono-openapi` 1.7.0 | registry | active | peer range `^4.11.2 \|\| ^5.0.0` covers Hono v5 since 1.6.1; 1.6.0 and earlier do not |
| `@cloudflare/vitest-plugin` 1.11.3 | registry | active | advisories checked (unconfirmed on 2026-12-12) |
| Bun 1.5.0, Deno 2.9.9 | endoflife | maintained | none checked |

Adoption evidence: none recorded on 2026-12-12.

## Sources

- `https://github.com/honojs/hono/releases/tag/v5.0.5`
- `https://github.com/honojs/hono/releases/tag/v4.13.28`
- `https://github.com/honojs/hono/releases/tag/v5.0.1`
- `https://github.com/honojs/hono/security/advisories/GHSA-mw99-gmf7-9h45`
- `https://github.com/honojs/hono/security/advisories/GHSA-74fm-fwc7-3fwp`
- `https://github.com/honojs/hono/security/advisories/GHSA-39q9-qp46-w8xg`
- `https://github.com/honojs/hono/security/advisories/GHSA-4h7h-rv7c-7m2v`
- `https://github.com/honojs/hono/security/advisories/GHSA-92p4-j3wq-jmqx`
- `https://github.com/honojs/hono/security/advisories/GHSA-46wx-v44x-9hh2`
- `https://github.com/honojs/hono/security/advisories/GHSA-4m76-xfj5-7975`
- `https://github.com/honojs/hono/security/advisories/GHSA-h25j-2p75-qj33`
- `https://github.com/honojs/hono/releases/tag/v5.0.0`
- `https://github.com/honojs/hono/issues/5707`
- `https://github.com/honojs/hono/security/advisories/GHSA-586x-c76g-h528`
- `https://github.com/honojs/hono/security/advisories/GHSA-656w-x92q-369m`
- `https://github.com/honojs/hono/security/advisories/GHSA-mhwf-w6q6-q58w`
- `https://github.com/honojs/node-server/security/advisories/GHSA-qhm2-7mpr-ghjp`
- `https://github.com/honojs/node-server/security/advisories/GHSA-8wcc-wqxr-28qp`
- `https://github.com/honojs/hono/security/advisories`
- `https://github.com/honojs/node-server/releases`
- `https://github.com/honojs/middleware/security/advisories`
- `https://github.com/honojs/cli/security/advisories`
- `https://github.com/cloudflare/workers-sdk/security/advisories`
- `https://github.com/vitest-dev/vitest/security/advisories/GHSA-xp26-3454-mjgp`
- `https://raw.githubusercontent.com/honojs/hono/main/docs/MIGRATION.md`
- `https://raw.githubusercontent.com/honojs/middleware/main/packages/standard-validator/README.md`
- `https://raw.githubusercontent.com/honojs/starter/main/templates/nodejs/package.json`
- `https://raw.githubusercontent.com/honojs/starter/main/templates/nodejs/AGENTS.md`
- `https://endoflife.date/api/v1/products/bun/`
- `https://endoflife.date/api/v1/products/deno/`
- `https://endoflife.date/api/v1/products/nodejs/`
- `https://registry.npmjs.org/hono`
- `https://registry.npmjs.org/@hono/cli`
- `https://registry.npmjs.org/@hono/node-server`
- `https://registry.npmjs.org/@hono/cloudflare-workers`
- `https://registry.npmjs.org/@hono/bun`
- `https://registry.npmjs.org/@hono/deno`
- `https://registry.npmjs.org/@hono/aws-lambda`
- `https://registry.npmjs.org/@hono/lambda-edge`
- `https://registry.npmjs.org/@hono/vercel`
- `https://registry.npmjs.org/@hono/netlify`
- `https://registry.npmjs.org/@hono/service-worker`
- `https://registry.npmjs.org/@hono/ant`
- `https://registry.npmjs.org/@hono/standard-validator`
- `https://registry.npmjs.org/@hono/zod-openapi`
- `https://registry.npmjs.org/hono-openapi`
- `https://registry.npmjs.org/create-hono`
- `https://registry.npmjs.org/@cloudflare/vitest-plugin`
- `https://registry.npmjs.org/@cloudflare/vite-plugin`
- `https://registry.npmjs.org/wrangler`
- `https://hono.dev/docs/agents/cli`
- `https://hono.dev/docs/concepts/routers`
- `https://hono.dev/docs/getting-started/nodejs`
- `https://hono.dev/docs/getting-started/cloudflare-workers`
- `https://hono.dev/docs/getting-started/deno`
- `https://hono.dev/docs/guides/best-practices`
- `https://hono.dev/docs/guides/rpc`
- `https://hono.dev/docs/guides/validation`
- `https://hono.dev/docs/guides/middleware`
- `https://hono.dev/docs/guides/testing`
- `https://hono.dev/docs/helpers/handler`
- `https://hono.dev/docs/helpers/factory`
- `https://hono.dev/docs/helpers/streaming`
- `https://hono.dev/docs/helpers/cookie`
- `https://hono.dev/docs/helpers/route`
- `https://hono.dev/docs/helpers/adapter`
- `https://hono.dev/docs/helpers/testing`
- `https://hono.dev/docs/api/hono`
- `https://hono.dev/docs/api/context`
- `https://hono.dev/docs/api/request`
- `https://hono.dev/docs/api/routing`
- `https://hono.dev/docs/api/exception`
- `https://hono.dev/docs/middleware/builtin/secure-headers`
- `https://hono.dev/docs/middleware/builtin/csrf`
- `https://hono.dev/docs/middleware/builtin/cors`
- `https://hono.dev/docs/middleware/builtin/jwt`
- `https://hono.dev/docs/middleware/builtin/body-limit`
- `https://hono.dev/docs/middleware/builtin/timeout`
- `https://hono.dev/docs/middleware/builtin/mount`
- `https://hono.dev/docs/middleware/builtin/context-storage`
- `https://hono.dev/docs/middleware/builtin/combine`
- `https://hono.dev/docs/getting-started/bun`
