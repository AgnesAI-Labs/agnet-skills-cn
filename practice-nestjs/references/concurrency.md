# NestJS concurrency

Grounded on 2026-12-12.

Use this file when the task adds threads, async tasks, shared state, locks, channels, or cancellation.

Nest handlers run on the Node.js event loop, so synchronous CPU-bound work in a handler blocks every request; the queues guide names this directly and tells such work to move to other processes <https://docs.nestjs.com/application/queues.md>. The framework answer is Redis-backed queues: producers add serializable jobs, `WorkerHost` consumers process them, and unfinished jobs resume after restarts. Work that must run once across instances takes a `@nestjs/locks` lease checked in a shared store, and per-request budgets are enforced with Observe production rules <https://docs.nestjs.com/llms.txt>.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Blocked event loop | Synchronous transcoding, hashing, or parsing inside the handler | A producer `audioQueue.add('transcode', data)` plus `@Processor('audio') class AudioConsumer extends WorkerHost` with `process(job)`; job data must be serializable <https://docs.nestjs.com/application/queues.md> | An Observe production rule capping per-request work, plus e2e latency before and after <https://docs.nestjs.com/llms.txt> |
| Lost jobs on restart | Pending work held in process memory | Persisted queues (Redis, or the PostgreSQL backend with `migrate: true` creating its own `bullmq` schema); each queue reprocesses leftover jobs on start <https://docs.nestjs.com/application/queues.md> | A restart test asserting the leftover job completes |
| Duplicate scheduled work across instances | The same cron handler live in every instance | Put `@OnOneInstance()` or `@WithoutOverlapping()` on the scheduled job, or take the same named lock with `Locks.withLock()`; the holder renews the lease and every instance checks it in a shared store <https://docs.nestjs.com/reliability/locks.md> <https://docs.nestjs.com/llms.txt> | A two-instance run showing a single execution |
| Silent job failure | Fire-and-forget `add()` with no outcome handling | `attempts` with `backoff` and listeners on status events so services learn of completion and errors (retention bounds in `performance.md`) <https://docs.nestjs.com/application/queues.md> | A failing-job test asserting retries, then a failed-set entry |

## Sources

- https://docs.nestjs.com/application/queues.md supports the event-loop guidance, producers, serializable job data, `WorkerHost` consumers, restart recovery, job options, and status listeners.
- https://docs.nestjs.com/llms.txt supports `@nestjs/locks` leases, `@nestjs/schedule`, `@nestjs/bullmq`, and Observe production rules.
- https://docs.nestjs.com/reliability/locks.md supports the `@OnOneInstance()` and `@WithoutOverlapping()` decorators, `Locks.withLock()`, and holder-renewed leases checked in a shared store.
