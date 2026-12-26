# Express performance

Grounded on 2026-12-12.

Read this when the task optimizes a measured hot path. Blocking calls, worker pools, and cluster state live in `concurrency.md`.

## How to profile

Confirm `process.env.NODE_ENV` is `"production"` before measuring. Production enables view caching and terse error pages, and published tests put the gain near a factor of three. <https://expressjs.com/en/advanced/best-practice-performance/>

## Changes that reliably matter

| Change | How to apply | How to measure |
|---|---|---|
| Run production mode | Set `Environment=NODE_ENV=production` in the service unit | Log `process.env.NODE_ENV` at startup and compare render latency with development <https://expressjs.com/en/advanced/best-practice-performance/> |
| Compress responses | `app.use(compression())` with `threshold` and `filter`, or gzip at the reverse proxy for high traffic sites | Assert `Content-Encoding: gzip` and compare byte counts with and without it <https://expressjs.com/en/resources/middleware/compression/> |
| Cache static assets | `express.static` with `maxAge: "1d"` and `immutable: true` on fingerprinted names, keep `etag` and `lastModified` on | Assert `Cache-Control` and `ETag` headers, then 304 on `If-None-Match` <https://expressjs.com/en/5x/api/express/> |
| Log without blocking | `pino-http` for request logs and the `debug` module for debug logs, no `console.log` in the request path | `rg "console\.(log|error)"` returns nothing under route files <https://expressjs.com/en/advanced/best-practice-performance/> |
| Serve repeats from cache | Reverse proxy cache in front of the app for repeated `GET` responses | Repeat the same `GET` and count upstream hits reaching the app <https://expressjs.com/en/advanced/best-practice-performance/> |

## Sources

- `NODE_ENV`, gzip, logging, and cache guidance: <https://expressjs.com/en/advanced/best-practice-performance/>
- `compression` `threshold`, `filter`, and `res.flush`: <https://expressjs.com/en/resources/middleware/compression/>
- `express.static` `maxAge`, `immutable`, and `etag`: <https://expressjs.com/en/5x/api/express/>
