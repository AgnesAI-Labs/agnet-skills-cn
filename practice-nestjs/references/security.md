# NestJS security hazards

Grounded on 2026-12-12.

Use this file when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses. Guard placement and validation picks stay in `SKILL.md`; a hazard stated here is not stated there.

| Unsafe form | Safe form | Detector |
|---|---|---|
| `enableCors()` with no `origin` on an intranet or allowlisted service | List the frontend origins explicitly; never combine `origin: true` with `credentials: true`, since the echo lets any site send authenticated requests <https://docs.nestjs.com/security/cors.md> | An e2e test asserting `Access-Control-Allow-Origin` on a cross-origin request |
| Sessions left in the default store | Persist sessions and tokens through a database store; with `NODE_ENV` set to `production` the module refuses to start without one <https://docs.nestjs.com/security/authentication.md> | A boot test with `NODE_ENV=production` and no store fails at startup |
| No brute-force protection on sign-in and token routes | `ThrottlerModule.forRoot` with named throttlers plus `APP_GUARD` `ThrottlerGuard`, tightened per route with `@Throttle` and opened with `@SkipThrottle` where safe <https://docs.nestjs.com/security/rate-limiting.md> | An e2e test asserting `429` past the limit |
| `trustProxy` as a hop-count number on Fastify v12 | Pass the proxy address or range instead: a number trusts no proxy, so `request.ip` is the proxy and every client behind it shares one bucket <https://docs.nestjs.com/security/rate-limiting.md> | Two clients behind the proxy get independent buckets in a test |
| A custom `getTracker()` reading `req.ips[0]` on Fastify | On Fastify `request.ips` runs from the closest address to the furthest, so the first entry is the proxy, not the client <https://docs.nestjs.com/security/rate-limiting.md> | Keep the default tracker, which uses `request.ip`, instead of copying the Express `req.ips[0]` form | Two clients behind the proxy get independent buckets in a test |
| A WebSocket `ThrottlerGuard` bound with `APP_GUARD` or `app.useGlobalGuards()` | Bind the guard per gateway, listen for the `exception` event on limit, and read the client from `client._socket` (ws) or `client.conn` (socket.io) <https://docs.nestjs.com/security/rate-limiting.md> | Over-limit socket traffic emits `exception` without touching HTTP routes |
| Default in-memory throttler storage on a service with more than one instance | Use the community Redis storage provider so every instance shares one source of truth <https://docs.nestjs.com/security/rate-limiting.md> | Two instances behind the proxy share one limit in a test |
| Uploads accepted without checks and served under client names | `ParseFilePipe` with `MaxFileSizeValidator` and `FileTypeValidator`; `fileIsRequired: false` for optional files; treat `file.mimetype` and `file.originalname` as client-controlled unless `overrideMimeType: true` <https://docs.nestjs.com/http/file-upload.md> | An e2e test uploading an oversized and a mislabeled file is rejected with `400` |
| Password hashes leaving the data layer, or unknown-email timing leaks | Repository methods return hash-free `User` objects only; verify with `PasswordHasher.verify` against a dummy hash so timing does not reveal registered emails <https://docs.nestjs.com/security/authentication.md> | A test asserting no `passwordHash` key on returned users and equal timing for known and unknown emails |

## Sources

- https://docs.nestjs.com/security/cors.md supports the default `*` origin, the network-location warning, and the `origin: true` plus `credentials` warning.
- https://docs.nestjs.com/security/authentication.md supports the production store refusal, the hash-free `User` shape, `PasswordHasher`, and the dummy-hash verify.
- https://docs.nestjs.com/security/rate-limiting.md supports the throttler setup, the Fastify `trustProxy` number trap, the Fastify `request.ips` ordering warning, the WebSocket guard rules, and the Redis storage provider as the single source of truth for distributed servers.
- https://docs.nestjs.com/http/file-upload.md supports `ParseFilePipe`, both built-in validators, `fileIsRequired: false`, and the client-controlled metadata warning with the generate-names and `nosniff` guidance.
