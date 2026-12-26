# Django concurrency

Grounded on 2026-12-12.

Under WSGI, Django runs each request synchronously on a worker process or thread with one database connection per thread. Under ASGI, Django serves requests on an asyncio event loop, bridges synchronous middleware or ORM helpers through `asgiref.sync.sync_to_async()` per-request worker threads, and shares a connection pool across concurrent requests. Cross-request data consistency relies on database transactions (`transaction.atomic()`), SQL expressions (`F()`), row locks (`select_for_update()`), and out-of-band task workers (`django.tasks`).

The async ORM, connection pool, and `on_commit()` rules are in `SKILL.md`.

## Concurrency hazards

| Hazard | Unsafe form | Safe form | Detector |
| --- | --- | --- | --- |
| Lost update on model fields | Reading an object, incrementing in Python (`obj.stock -= 1`), and calling `obj.save()` | Update atomically in SQL (`Item.objects.filter(pk=pk).update(stock=F("stock") - 1)`) or lock the row inside `transaction.atomic()` with `select_for_update()` <https://docs.djangoproject.com/en/6.1/ref/models/expressions/> | Concurrent `TransactionTestCase` test |
| Row-lock deadlock and queue contention | Locking rows with `select_for_update()` in inconsistent order, or blocking worker pools on locked rows | Order locked rows deterministically (`.order_by("pk")`), use `no_key=True` on PostgreSQL when child FK inserts run concurrently, and use `skip_locked=True` or `nowait=True` for job queues <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Database deadlock errors (`OperationalError`) and `TransactionTestCase` lock tests |
| Duplicate rows in `get_or_create()` / `update_or_create()` | Calling `get_or_create(slug=slug)` or `update_or_create()` on fields without a database uniqueness constraint | Back lookup columns with `unique=True` or `UniqueConstraint` so the DB enforces atomicity; on MySQL wrap related-table `QuerySet.update()` in `transaction.atomic()` <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Concurrent `TransactionTestCase` test; `MultipleObjectsReturned` |
| Sync middleware or sync streaming under ASGI | Putting sync-only middleware in front of async views, passing a sync iterator to `StreamingHttpResponse` under ASGI, or streaming large files with sync `FileResponse` under ASGI | Mark dual middleware with `@sync_and_async_middleware`, pass an `async def` generator to `StreamingHttpResponse` under ASGI, and avoid synchronous file streaming on ASGI loops <https://docs.djangoproject.com/en/6.1/topics/async/> <https://docs.djangoproject.com/en/6.1/ref/request-response/> | Enable `DEBUG` on `django.request` logger and watch for `"Asynchronous handler adapted for middleware ..."` and sync-iterator warnings |
| Dropped cleanup on ASGI client disconnect | Catching `BaseException` or swallowing `asyncio.CancelledError` in long-lived async views or `StreamingHttpResponse` generators | Catch `asyncio.CancelledError`, release resources, and immediately `raise` <https://docs.djangoproject.com/en/6.1/topics/async/> <https://docs.djangoproject.com/en/6.1/ref/request-response/> | Async disconnect tests and `ruff` `ASYNC` rules |
| Disabling `thread_sensitive` or misusing `ATOMIC_REQUESTS` | Setting `sync_to_async(..., thread_sensitive=False)` for DB code (spawns a new thread per call), or writing DB rows inside a `StreamingHttpResponse` under `ATOMIC_REQUESTS = True` | Keep `thread_sensitive=True` (each ASGI request gets its own per-context worker; scale the connection pool instead) and place DB writes in explicit `transaction.atomic()` blocks before returning a streaming response <https://docs.djangoproject.com/en/6.1/topics/async/> <https://docs.djangoproject.com/en/6.1/topics/db/transactions/> | Thread-affinity errors and transaction logs |
| Stale DB connections in custom threads or workers | Running ORM queries in long-lived background threads outside Django's request-response cycle without closing aged connections | Call `django.db.close_old_connections()` around each unit of work and keep `CONN_HEALTH_CHECKS = True` <https://docs.djangoproject.com/en/6.1/ref/databases/> | `OperationalError` / `InterfaceError` after DB restart or idle timeout |
| Unshared or non-atomic cache state across workers | Using default `LocMemCache` with multiple worker processes (breaks `cache` sessions and cross-worker invalidation) or doing `cache.get()` then `cache.set()` for counters | Use `RedisCache` or `PyMemcacheCache` in production, use `cache.add()` or `cache.incr()` (atomic only when the backend supports it natively), and call `await cache.aget()` / `aset()` in async views <https://docs.djangoproject.com/en/6.1/topics/cache/> <https://docs.djangoproject.com/en/6.1/topics/http/sessions/> | Multi-worker integration tests |
| Unreverted Python model state after rollback | Reading in-memory model fields after catching an error from a rolled-back `transaction.atomic()` block | Restore modified attributes manually or call `obj.refresh_from_db()` after rollback <https://docs.djangoproject.com/en/6.1/topics/db/transactions/> | Unit test asserting object state after rollback |

## Row locking and async disconnect cleanup

```python
from django.db import transaction

def claim_next_job():
    with transaction.atomic():
        job = (
            Job.objects.select_for_update(skip_locked=True)
            .filter(status=Job.Status.PENDING).order_by("pk").first()
        )
        if job is not None:
            job.status = Job.Status.RUNNING
            job.save(update_fields=["status"])
        return job
```

```python
import asyncio

async def event_stream():
    try:
        async for chunk in source():
            yield chunk
    except asyncio.CancelledError:
        await release_stream_handle()
        raise
```

## Sources

- <https://docs.djangoproject.com/en/6.1/ref/models/expressions/> (avoiding race conditions with `F()`)
- <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> (`select_for_update()` `nowait`/`skip_locked`/`no_key`, `get_or_create()`/`update_or_create()` uniqueness requirement, MySQL `update()` race caveat)
- <https://docs.djangoproject.com/en/6.1/topics/async/> (ASGI adaptation, per-context `thread_sensitive=True` workers, `django.request` adaptation log, `asyncio.CancelledError`)
- <https://docs.djangoproject.com/en/6.1/ref/request-response/> (`StreamingHttpResponse` async iterator requirement under ASGI, `FileResponse` ASGI caveat, disconnect handling)
- <https://docs.djangoproject.com/en/6.1/ref/utils/> (`@sync_and_async_middleware`)
- <https://docs.djangoproject.com/en/6.1/topics/db/transactions/> (`ATOMIC_REQUESTS` streaming caveat, un-reverted model attributes on rollback)
- <https://docs.djangoproject.com/en/6.1/ref/databases/> (`close_old_connections()`, `CONN_HEALTH_CHECKS`, per-thread connections)
- <https://docs.djangoproject.com/en/6.1/topics/cache/> (`RedisCache`, `PyMemcacheCache`, `incr()` atomicity caveat, `aget()`/`aset()`)
- <https://docs.djangoproject.com/en/6.1/topics/http/sessions/> (`LocMemCache` not multi-process safe)
