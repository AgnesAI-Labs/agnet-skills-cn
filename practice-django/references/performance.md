# Django performance

Grounded on 2026-12-12.

Profiling tools and high-impact optimizations for Django `5.2` through `6.1`. Fetch modes, cascade deletes, and connection pools are covered in `SKILL.md`.

## How to profile on Django

- Inspect per-request queries, timing, cache hits, templates, and queued `django.tasks` (`6.0+`) in development with `django-debug-toolbar` (`SQLPanel` includes direct `EXPLAIN` links; `ProfilingPanel` requires `runserver --nothreading` on Python `3.12+`) <https://django-debug-toolbar.readthedocs.io/en/latest/panels.html>.
- Print real database execution plans with `qs.explain(analyze=True, verbose=True)` (or `await qs.aexplain(...)`; supports `format="JSON"` on PostgreSQL and MySQL) <https://docs.djangoproject.com/en/6.1/ref/models/querysets/>.
- Inspect executed SQL with `django.db.connection.queries` and `reset_queries()` when `DEBUG = True` <https://docs.djangoproject.com/en/6.1/faq/models/>, or with `django.test.utils.CaptureQueriesContext` and `manage.py test --debug-sql` when `DEBUG = False` <https://docs.djangoproject.com/en/6.1/ref/django-admin/>.

## Changes that reliably matter

| Change | Why it matters | How to measure |
| --- | --- | --- |
| Use `qs.count()`, `qs.exists()`, and `qs.contains(obj)` when you do not iterate `qs`; reuse `bool(qs)` / `len(qs)` when you do | `len(qs)` hydrates every model row into Python, while calling `exists()` or `count()` before iterating adds redundant queries <https://docs.djangoproject.com/en/6.1/topics/db/optimization/> | Compare query count in `CaptureQueriesContext` or `SQLPanel` |
| Filter prefetched relations via `Prefetch(lookup, queryset=..., to_attr=...)` instead of calling `.filter()` on a prefetched manager in loops | Calling `obj.items.filter(...)` after `prefetch_related("items")` bypasses the prefetch cache and triggers N+1 queries <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Compare query count in `CaptureQueriesContext` or `SQLPanel` |
| Read foreign-key IDs with `entry.blog_id` instead of `entry.blog.id`, and clear unused `Meta.ordering` with `.order_by()` | `entry.blog` fetches the parent row; default `Meta.ordering` forces `ORDER BY` sorts on queries that do not need ordering <https://docs.djangoproject.com/en/6.1/topics/db/optimization/> | Inspect generated SQL in `SQLPanel` and `qs.explain(analyze=True)` |
| Use `values()`, `values_list()`, or `in_bulk()` (chainable after `values()`/`values_list()` in `6.1`) when model methods are unneeded | Avoids instantiating full model objects and descriptors for read-only projections <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Compare request time in `TimerPanel` and peak memory with `tracemalloc` |
| Stream large single-pass queries with `iterator(chunk_size=...)` (or `aiterator(chunk_size=...)`) | Disables `QuerySet` result caching; `chunk_size` is required when combining `iterator()` with `prefetch_related()` (default is `2000` without prefetch) <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Compare RSS / `tracemalloc` peak allocation across full-table scans |
| Batch writes with `bulk_create(objs, batch_size=...)`, `bulk_update(objs, fields, batch_size=...)`, `QuerySet.update()`, and M2M `add(a, b)` / `through.objects.bulk_create()` | Replaces N write round-trips with one query per batch; slice generators into batches before `bulk_create()` and `bulk_update()` because `bulk_create()` casts generators to a list and `bulk_update()` builds `WHEN` clauses upfront <https://docs.djangoproject.com/en/6.1/topics/db/optimization/> <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Compare query count and total SQL duration in `CaptureQueriesContext` |
| Use `defer()` and `only()` selectively for large text/JSON columns after profiling | Databases still read most non-text columns off disk, and touching a deferred field later fires an extra query per instance <https://docs.djangoproject.com/en/6.1/topics/db/optimization/> | Verify query count does not rise in `CaptureQueriesContext` and check `qs.explain(analyze=True)` |
| Add targeted `Meta.indexes` (`GinIndex` for PostgreSQL `JSONField`) and align PostgreSQL role defaults (`client_encoding`, `default_transaction_isolation`, `timezone`) | Removes sequential scans (`db_index=True` on `CharField`/`TextField` creates an extra pattern-ops index on PostgreSQL for `LIKE`); matching role defaults skips per-connection setup queries <https://docs.djangoproject.com/en/6.1/ref/databases/> <https://docs.djangoproject.com/en/6.1/ref/models/fields/> | Compare plans with `qs.explain(analyze=True)` and PostgreSQL connection logs |
| Cache repeated instance computation with `@cached_property`, bind repeated template queries with `{% with %}`, and use `cached_db` sessions + `ConditionalGetMiddleware` | Avoids duplicate callable queries in templates and database reads for hot sessions; keep `DEBUG = False` so Django enables `django.template.loaders.cached.Loader` automatically <https://docs.djangoproject.com/en/6.1/topics/performance/> <https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/> | Measure render and DB time in `TemplatesPanel`, `SQLPanel`, and HTTP `304` hit rate |

## Inspecting a query plan and query budget

```python
from django.db import connection
from django.test.utils import CaptureQueriesContext

print(Order.objects.filter(status="open").explain(analyze=True, verbose=True))

with CaptureQueriesContext(connection) as ctx:
    list(Order.objects.select_related("customer").filter(status="open")[:50])
print(f"queries={len(ctx)}")
```

## Sources

- <https://django-debug-toolbar.readthedocs.io/en/latest/panels.html> (`SQLPanel`, `TimerPanel`, `TemplatesPanel`, `CachePanel`, `TasksPanel` on `6.0+`, `ProfilingPanel` `--nothreading` on Python `3.12+`)
- <https://docs.djangoproject.com/en/6.1/topics/db/optimization/> (`count()`/`exists()`/`contains()`, `entry.blog_id`, clearing `Meta.ordering`, `defer()`/`only()` caution, bulk create/update/M2M patterns)
- <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> (`explain()`, `Prefetch(..., to_attr=...)`, prefetched `.filter()` cache miss, `iterator(chunk_size=...)`, `in_bulk()` after `values()`/`values_list()` in `6.1`, `bulk_create()`/`bulk_update()` memory caveats)
- <https://docs.djangoproject.com/en/6.1/topics/performance/> (`@cached_property`, `ConditionalGetMiddleware`, `{% block %}` vs `{% include %}`, cached template loader)
- <https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/> (automatic cached template loader when `DEBUG = False`, cached sessions)
- <https://docs.djangoproject.com/en/6.1/ref/databases/> (PostgreSQL role defaults and `varchar`/`text` pattern-ops index)
- <https://docs.djangoproject.com/en/6.1/ref/models/fields/> (`GinIndex` for PostgreSQL `JSONField`)
- <https://docs.djangoproject.com/en/6.1/faq/models/> (`connection.queries`, `reset_queries()`)
- <https://docs.djangoproject.com/en/6.1/ref/django-admin/> (`manage.py test --debug-sql`)
