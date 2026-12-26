# Hono testing

Grounded on 2026-12-12.

## Tools

- Unit and route tests call `app.request()`. Pass bindings as the third argument: `app.request('/hello', {}, env)`. Send an explicit `Content-Type` on JSON bodies. On Workers with the vitest plugin, `import { env } from 'cloudflare:workers'` provides the bindings from the wrangler config. <https://hono.dev/docs/guides/testing> <https://hono.dev/examples/cloudflare-vitest>
- Configure the plugin with `cloudflareTest({ wrangler: { configPath: './wrangler.jsonc' } })` in `vitest.config.ts`. <https://hono.dev/examples/cloudflare-vitest>
- Background work needs `createExecutionContext()` and `waitOnExecutionContext(ctx)` from `cloudflare:test`; assert side effects only after the wait. `D1` tests reseed with `applyD1Migrations()` and isolate with `reset()`. <https://developers.cloudflare.com/workers/testing/vitest-integration/test-apis/>
- Multi step flows run through `hono batch` JSONL: each line carries `method`, `path`, `body`, `headers`, `expect`, and `save`; cookies carry over between steps and `{{id}}` reuses saved values. Write each `expect` from the route's contract, such as the status and the required fields, and rerun until `failed` is `0`. `hono snapshot` records what the app returns now, wrong answers included, so use its output only as a list of routes to cover and replace every `expect` it wrote. `hono diff` shows which responses changed against `HEAD`: a change is a prompt to check, and no change does not prove a response is right. <https://hono.dev/docs/agents/cli>

## Test smells

| Smell | Signal | Fix |
|---|---|---|
| bindings faked by hand | tests build their own `env` object that drifts from wrangler config | import `env` from `cloudflare:workers` so tests use the real bindings <https://hono.dev/examples/cloudflare-vitest> |
| background writes asserted too early | test reads the KV or D1 value right after the response | wait with `waitOnExecutionContext(ctx)` before asserting <https://developers.cloudflare.com/workers/testing/vitest-integration/test-apis/> |
| refactors checked with two manual requests | only the happy path is retested by hand | write `hono batch` cases whose `expect` comes from the route contract, error paths included, and run `hono diff` before pushing to see which responses the refactor changed <https://hono.dev/docs/agents/cli> |
| captured responses used as expectations | `expect` lines copied from `hono snapshot` output, which also prints param routes and non `GET` routes without an `expect` | replace each captured `expect` with a status and fields taken from the route contract, and cover the routes `snapshot` skipped in `batch` <https://hono.dev/docs/agents/cli> |

## Sources

- `https://hono.dev/docs/guides/testing` supports the `app.request` and `env` argument claims.
- `https://hono.dev/examples/cloudflare-vitest` supports the plugin config and `env` import claims.
- `https://developers.cloudflare.com/workers/testing/vitest-integration/test-apis/` supports the execution context and storage claims.
- `https://hono.dev/docs/agents/cli` supports the batch, snapshot, and diff claims.
