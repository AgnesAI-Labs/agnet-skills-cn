# Express concurrency

Grounded on 2026-12-12.

Express runs all handlers on the single Node.js event loop thread. Async I/O yields the loop while it waits. CPU work and sync calls hold the loop and delay every request in the process. <https://expressjs.com/en/advanced/best-practice-performance/>

Cancel-on-disconnect with `req.signal` stays in `SKILL.md` and is not repeated here.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Sync call in a handler | `fs.readFileSync` or `crypto.pbkdf2Sync` inside a route | Async `fs.readFile` with `next(err)` on failure, or move the call to startup | `node --trace-sync-io` prints a warning and stack for the call <https://expressjs.com/en/advanced/best-practice-performance/> |
| CPU bound work on the loop | Image resize, large payload parse, or hashing inline in the route | Fixed worker pool at startup with `piscina`, dispatch per request with `pool.run` | Two parallel slow requests show the second waiting behind the first <https://expressjs.com/en/advanced/best-practice-performance/> |
| Local state under a cluster | Default `MemoryStore` sessions plus in-process maps with several workers | External session store and stateless handlers | Two workers return different session state for the same client <https://expressjs.com/en/resources/middleware/session/> |
| Parallel requests overwrite a session | `resave: true` saves untouched sessions back at the end of each request | `resave: false` when the store implements `touch` | Parallel-request test shows one request clobbering the other <https://expressjs.com/en/resources/middleware/session/> |
| Deploy drops in-flight requests | No `SIGTERM` handling, process exits at once | `server.close()` on `SIGTERM`, plus a health endpoint for the load balancer | Send `SIGTERM` and watch in-flight requests finish first <https://expressjs.com/en/advanced/healthcheck-graceful-shutdown/> |

## Sources

- Sync functions, worker threads with `piscina`, and cluster memory warning: <https://expressjs.com/en/advanced/best-practice-performance/>
- `MemoryStore` production warning and `resave` behavior: <https://expressjs.com/en/resources/middleware/session/>
- `SIGTERM` shutdown and health checks: <https://expressjs.com/en/advanced/healthcheck-graceful-shutdown/>
