# Express security

Grounded on 2026-12-12.

Read this when the task handles untrusted input, authentication, secrets, file paths, or subprocesses. Redirect allowlists, `trust proxy`, `helmet`, and `X-Powered-By` stay in `SKILL.md`.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Session cookie readable or forged | Default `name` `"connect.sid"`, `secure: false`, `sameSite: false`, one secret string in the repo | `name: "sessionId"`, `cookie: { secure: true, httpOnly: true, sameSite: "lax" }`, secret from the environment with rotation via an array, `trust proxy` set behind TLS | Read `Set-Cookie` in a `supertest` response and assert the flags <https://expressjs.com/en/resources/middleware/session/> |
| CORS wildcard with credentials | `origin: "*"` together with `credentials: true` | Explicit `origin` list with `credentials: true`, or `"*"` without credentials | Send an `OPTIONS` preflight and assert the reflected origin and `Vary: Origin` <https://expressjs.com/en/resources/middleware/cors/> |
| Request body denial of service | No `limit` or `parameterLimit`, or several parsers stacked on one route | `express.json({ limit: "100kb" })` and `express.urlencoded({ limit, parameterLimit })` sized to the route | Post an oversized body in a test and assert the handler never runs <https://expressjs.com/en/5x/api/express/> |
| Upload abuse and path handling | `multer({ dest: "uploads/" })` with no `limits`, `originalname` used as the saved name, `preservePath: true` | `limits: { fileSize, files, fields }` plus `fileFilter` and a random `filename` from `crypto.randomBytes` | Upload over `fileSize` and assert the request is rejected before the handler runs <https://expressjs.com/en/resources/middleware/multer/> |
| Template injection through locals | `res.locals.user = req.body` passes user keys to the view engine | Copy explicit fields such as `res.locals.user = req.user` | Search with `rg "res.locals\.\w+ = req\.(body|query|params)"` and clear each hit <https://expressjs.com/en/5x/api/response/> |
| Untrusted body shape | `req.body.foo.toString()` without checks | Check `typeof` or `Buffer.isBuffer` before calling methods on body values | Send missing and wrong-type fields and assert a 400 path <https://expressjs.com/en/5x/api/express/> |
| Brute force on login endpoints | A login route with no attempt limits | Block consecutive failures per user plus IP over a long window with `rate-limiter-flexible` | Repeat failed logins and assert the route blocks them <https://expressjs.com/en/advanced/best-practice-security/> |
| Regular expression denial of service | A route tests user input against a pattern never screened for backtracking | Screen each pattern with `recheck` | Screen route patterns with `recheck` <https://expressjs.com/en/advanced/best-practice-security/> |
| Known vulnerable dependency | Skipping audits in CI | `npm audit` and `snyk test` on every change | Both commands report no unreviewed findings <https://expressjs.com/en/advanced/best-practice-security/> |

## Sources

- Session cookie options, `genid`, secret rotation, and `MemoryStore` warning: <https://expressjs.com/en/resources/middleware/session/>
- CORS `origin`, `credentials`, and preflight handling: <https://expressjs.com/en/resources/middleware/cors/>
- Body parser `limit`, `parameterLimit`, and untrusted `req.body` warnings: <https://expressjs.com/en/5x/api/express/>
- Multer `limits`, `fileFilter`, `preservePath`, and `MulterError`: <https://expressjs.com/en/resources/middleware/multer/>
- `res.locals` user input warning: <https://expressjs.com/en/5x/api/response/>
- Dependency audit and unsafe pattern review: <https://expressjs.com/en/advanced/best-practice-security/>
- Login brute force protection with `rate-limiter-flexible`: <https://expressjs.com/en/advanced/best-practice-security/>
- Regular expression denial of service and `recheck`: <https://expressjs.com/en/advanced/best-practice-security/>
