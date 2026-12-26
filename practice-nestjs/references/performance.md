# NestJS performance

Grounded on 2026-12-12.

Use this file when the task optimizes a measured hot path. Do not guess: every change below names its measurement.

Profile with the Observe SDK: auto-instrumented requests, jobs, errors, and traces reported in Nest building blocks, with production rules capping what one request or job may do (queries, model calls) and a dashboard that fills in on its own <https://docs.nestjs.com/llms.txt>.

| Change | How to measure it |
|---|---|
| Cache hot `GET` endpoints with `CacheInterceptor` (global via `APP_INTERCEPTOR` or per controller) and layered TTL from `practices.md` | Hit rate and handler time in Observe traces before and after; a second identical `GET` must skip the handler <https://docs.nestjs.com/data/caching.md> |
| Move multi-instance caching off the default in-memory store to a Keyv Redis store with `createKeyv('redis://localhost:6379')`, and always attach an `error` listener since a Redis drop otherwise crashes the app | Cross-instance hit rate in traces; kill the Redis connection in staging and confirm the process survives <https://docs.nestjs.com/data/caching.md> |
| Bound BullMQ retention with `removeOnComplete` and `removeOnFail` (a boolean, a count, or a `KeepJobs` object) | Redis memory and completed-set size across a load run, against the previous unbounded config <https://docs.nestjs.com/application/queues.md> |
| Move CPU-bound work out of handlers into queue workers, per `concurrency.md` | Handler time and p99 in Observe traces before and after the move <https://docs.nestjs.com/application/queues.md> <https://docs.nestjs.com/llms.txt> |

## Sources

- https://docs.nestjs.com/llms.txt supports the Observe SDK, production rules, and the dashboard.
- https://docs.nestjs.com/data/caching.md supports `CacheInterceptor` scope, TTL layering, the Redis store setup, and the `error`-listener warning.
- https://docs.nestjs.com/application/queues.md supports the retention options and the worker offload pattern.
