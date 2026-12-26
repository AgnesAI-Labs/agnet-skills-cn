# Express versions and sources

Grounded on 2026-12-12. The `rate-limiter-flexible` row was checked again on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `express` | 5.3.0 | 2026-10-09 | ongoing | `https://endoflife.date/api/v1/products/express/` |
| `@types/express` | 5.0.6 | 2025-12-01 | none announced | `https://registry.npmjs.org/@types/express` |
| `router` | 2.3.0 | 2026-11-17 | none announced | `https://registry.npmjs.org/router` |
| `helmet` | 9.0.0 | 2026-12-08 | none announced | `https://raw.githubusercontent.com/helmetjs/helmet/main/CHANGELOG.md` |
| `cors` | 2.8.6 | 2026-01-22 | none announced | `https://github.com/expressjs/cors/releases.atom` |
| `express-rate-limit` | 8.7.6 | 2026-12-10 | none announced | `https://github.com/express-rate-limit/express-rate-limit/releases/tag/v8.7.6` |
| `rate-limiter-flexible` (cited, unpicked) | 11.9.0 | 2026-12-20 | none announced | `https://registry.npmjs.org/rate-limiter-flexible` |
| `pino` | 10.4.0 | 2026-10-02 | none announced | `https://github.com/pinojs/pino/releases/tag/v10.4.0` |
| `pino-http` | 11.0.0 | 2025-10-04 | none announced | `https://github.com/pinojs/pino-http/releases.atom` |
| `http-errors` | 2.0.1 | 2025-11-20 | none announced | `https://github.com/jshttp/http-errors/releases.atom` |
| `supertest` | 7.3.2 | 2026-11-07 | none announced | `https://github.com/forwardemail/supertest/releases/tag/v7.3.2` |
| `express-session` | 1.19.0 | 2026-01-22 | none announced | `https://registry.npmjs.org/express-session` |
| `body-parser` | 2.4.0 | 2026-10-22 | none announced | `https://github.com/expressjs/body-parser/releases/tag/v2.4.0` |
| `multer` | 2.5.0 | 2026-10-22 | none announced | `https://github.com/expressjs/multer/releases/tag/v2.5.0` |
| `cookie-parser` | 1.4.7 | 2024-10-08 | none announced | `https://registry.npmjs.org/cookie-parser` |
| `compression` | 1.8.2 | 2026-09-11 | none announced | `https://registry.npmjs.org/compression` |

Notes:

- `router` 2.3.0 pins `path-to-regexp ^8.0.0`; keep the lockfile at 8.4.0 or later, because 8.0.0 through 8.3.0 have a high denial of service advisory (GHSA-j3q9-mxjg-w52f). Do not adopt the standalone `9.0.1` line for Express routes.
- `body-parser`: set an explicit `limit`; invalid limits fail open on old lines and throw on current ones.
- `multer`: set explicit `limits` for `fileSize` and `files`; stay at 2.5.0 or later for the denial of service fix.
- `helmet` 9.0.0 needs Node.js 22 or newer.
- `compression`: use it in the app, or move gzip to the reverse proxy for high traffic sites.

## Maintenance evidence

| Pick | Latest checked | Archive status | Advisories seen |
|---|---|---|---|
| `express` 5.3.0 | registry plus release tag `v5.3.0` | active, released 2026-10-09 | 3 entries: 1 rejected, 2 moderate past issues |
| `helmet` 9.0.0 | registry plus changelog | active | none |
| `cors` 2.8.6 | registry plus releases feed | active | none |
| `express-rate-limit` 8.7.6 | registry plus release tag `v8.7.6` | active | 3 entries |
| `pino` 10.4.0 and `pino-http` 11.0.0 | registry plus both release tags | active | none on either advisory page |
| `http-errors` 2.0.1 | registry plus release tag `v2.0.1` | active, released 2025-11-20 | none |
| `supertest` 7.3.2 | registry plus release tag `v7.3.2` | active | none |
| `multer` 2.5.0 | registry plus release tag `v2.5.0` | active | 15 past entries (14 denial of service, 1 file size limit bypass), fixed in 2.5.0 |
| `body-parser` 2.4.0 | registry plus release tag `v2.4.0` | active | 4 past denial of service entries, latest fixed in 2.4.0 |
| `cookie-parser` 1.4.7 | registry | active | 0 |
| `express-session` 1.19.0 | registry | active | 0 |
| `compression` 1.8.2 | registry | active | 1 past denial of service entry, fixed in 1.8.2 |

Adoption evidence: none recorded on 2026-12-12.

## Sources

- `https://endoflife.date/api/v1/products/express/`
- `https://expressjs.com/en/guide/migrating-5/`
- `https://expressjs.com/en/5x/guide/error-handling/`
- `https://expressjs.com/en/5x/guide/routing/`
- `https://expressjs.com/en/5x/guide/behind-proxies/`
- `https://expressjs.com/en/advanced/best-practice-security/`
- `https://expressjs.com/en/advanced/best-practice-performance/`
- `https://expressjs.com/en/support/`
- `https://github.com/expressjs/express/releases`
- `https://github.com/expressjs/express/security/advisories`
- `https://raw.githubusercontent.com/expressjs/express/v5.3.0/lib/response.js`
- `https://raw.githubusercontent.com/expressjs/express/v5.3.0/lib/request.js`
- `https://raw.githubusercontent.com/pillarjs/path-to-regexp/v8.2.0/src/index.ts`
- `https://raw.githubusercontent.com/pillarjs/finalhandler/v2.1.0/index.js`
- `https://registry.npmjs.org/router`
- `https://registry.npmjs.org/@types/express`
- `https://github.com/helmetjs/helmet/security/advisories`
- `https://github.com/expressjs/cors/security/advisories`
- `https://github.com/express-rate-limit/express-rate-limit/security/advisories`
- `https://github.com/pinojs/pino/security/advisories`
- `https://github.com/pinojs/pino-http/security/advisories`
- `https://github.com/forwardemail/supertest/security/advisories`
- `https://github.com/expressjs/multer/releases/tag/v2.5.0`
- `https://github.com/expressjs/multer/security/advisories`
- `https://github.com/expressjs/body-parser/security/advisories`
- `https://github.com/expressjs/cookie-parser/security/advisories`
- `https://github.com/expressjs/session/security/advisories`
- `https://github.com/expressjs/compression/security/advisories`
- `https://github.com/jshttp/http-errors/security/advisories`
- `https://raw.githubusercontent.com/express-rate-limit/express-rate-limit/main/source/validations.ts`
- `https://registry.npmjs.org/rate-limiter-flexible`
