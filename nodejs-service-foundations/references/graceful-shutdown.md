# Graceful shutdown and draining

Make a Node.js server stop on `SIGTERM` or `SIGINT` without dropping active work. Edit only the server shutdown handler and add one companion test, both reversible through version control. Never touch remote state; the only runtime side effect is starting a short-lived local test server to watch it drain.

## Inputs needed

- `SOURCES`: files under `$CWD/src` or `$CWD/lib` holding the `http.createServer` or Express/Fastify `listen` bootstrap. Required.
- `SERVER_PORT`: TCP port the test server binds. Required.
- `HEALTH_ROUTE`: health or readiness path. Required.
- `DRAIN_TIMEOUT_MS`: milliseconds to wait for in-flight requests before forcing exit. Required positive integer, default `10000`.
- `EXTERNAL_DEPENDENCIES`: every external handle the app opens (database pools, Redis clients, queue producers). Required, may be empty.

## Wire one handler for both signals

Read every file in `SOURCES` and locate the `listen` call and server instance variable. Update any existing named `process.on` handler rather than registering a second listener on the same signal. Route both `SIGTERM` and `SIGINT` to one `shutdown` function guarded by module-scope `let isShuttingDown = false`.

## Fail health before closing the server

First inside `shutdown`, set `isShuttingDown = true`. The health endpoint reads that flag on every request: `200 OK` with `{"status":"ok"}` while serving, `503 Service Unavailable` with `{"status":"shutting_down"}` once draining starts. This flip must land before `server.close()` runs so a health probe right after the signal receives `503` while the server is still up. Put the `isShuttingDown` guard before any I/O call inside in-flight handlers that could fire new queries after the signal.

## Drain connections, then close external handles

After the health flip, call `server.close()` on the real server instance and await it (never a fixed sleep), raced against a `DRAIN_TIMEOUT_MS` timeout. If `server.close()` resolves first, the drain was graceful; if the timer wins, requests remain in flight and exit must be non-zero. Then close every entry in `EXTERNAL_DEPENDENCIES` with its own per-dependency timeout:

- database pools with `pool.end()`
- Redis clients with `redis.quit()`
- queue producers with `producer.disconnect()`

Leave OS-level sockets alone. Await every close; record any unresponsive dependency instead of retrying forever. Partial cleanup counts as failure. Exit `0` only when the server drained inside the deadline and every dependency closed; exit `1` when the drain timed out or any dependency stayed unresponsive.

## Prove it with a companion test

Write `<filename>.test.ts` next to the handler and run it with `node --test` or the project's test runner until green. Spawn the server with `DRAIN_TIMEOUT_MS=500`, then verify:

- `GET /<HEALTH_ROUTE>` returns `200`
- after `SIGTERM`, an immediate health check returns `503` with `shutting_down`
- a long-running request held across the signal completes before exit
- process exits `0` when the long request finishes inside the deadline
- a rerun where the long request outlasts the deadline exits non-zero

Hand back the edited shutdown code and passing companion test showing the `503` health flip ahead of `server.close()`, clean drain inside the deadline, and distinct exit codes for graceful versus deadline-forced termination.
