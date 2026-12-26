# Django common failures

Grounded on 2026-12-12.

Frequent Django `5.2` through `6.1` runtime, migration, ASGI, and deployment failures with root causes and confirmation steps.

## Failure triage table

| Symptom | Cause | Fix | How to confirm |
| --- | --- | --- | --- |
| `django.core.exceptions.AppRegistryNotReady: Apps aren't loaded yet.` | Code imported a model or called the ORM at module import time in `apps.py`, `settings.py`, or a standalone script before app initialization finished <https://docs.djangoproject.com/en/6.1/ref/exceptions/> | Move model imports inside `AppConfig.ready()` or function bodies; in standalone scripts set `DJANGO_SETTINGS_MODULE` and call `django.setup()` before importing models <https://docs.djangoproject.com/en/6.1/ref/applications/> | Run `uv run python manage.py check` |
| `django.db.transaction.TransactionManagementError: An error occurred in the current transaction.` | Code caught `DatabaseError` or `IntegrityError` inside `transaction.atomic()` and executed another query before exiting the block <https://docs.djangoproject.com/en/6.1/topics/db/transactions/> | Wrap the fallible block in a nested `with transaction.atomic():` savepoint and place `try`/`except` outside that inner `atomic()` block | Re-run the view or test and confirm queries after the caught error succeed |
| `django.core.exceptions.SynchronousOnlyOperation` in an async view or IPython/Jupyter shell | Sync-only code such as `request.user`, `connection.cursor()`, or a sync helper ran on a thread with an active event loop <https://docs.djangoproject.com/en/6.1/topics/async/> | Use `await request.auser()`, `await request.session.aget()`, or `await cache.aget()` in async views; in IPython run `%autoawait off` <https://docs.djangoproject.com/en/6.1/ref/request-response/> | Exercise the view through `AsyncClient` or Granian ASGI |
| `django.db.utils.DatabaseError: DatabaseWrapper objects created in a thread can only be used in that same thread.` | Passed a resolved `connection` method or handle (such as `sync_to_async(connection.cursor)()`) across threads <https://docs.djangoproject.com/en/6.1/topics/async/> | Encapsulate all database and `connection` usage inside one sync helper function and wrap that helper with `sync_to_async()` | Re-run the async path and verify no thread-affinity error occurs |
| `django.core.exceptions.DisallowedHost` (HTTP `400`) | A reverse proxy forwarded a `Host` header not matched by `ALLOWED_HOSTS` (`USE_X_FORWARDED_HOST` unset or multiple proxies sending comma-separated forwarded headers), or a test used a custom host <https://docs.djangoproject.com/en/6.1/ref/request-response/> | Enable `USE_X_FORWARDED_HOST = True` behind one trusted proxy (or rewrite forwarded headers in middleware for multiple proxies); in tests add custom hosts via `@override_settings(ALLOWED_HOSTS=[...])` <https://docs.djangoproject.com/en/6.1/topics/testing/advanced/> | Test with `Client().get("/", headers={"host": "example.com"})` |
| HTTP `403` CSRF verification failure on HTTPS POST, or system check `4_0.E001` | `CSRF_TRUSTED_ORIGINS` lacks a scheme (`https://`), `SECURE_PROXY_SSL_HEADER` is unset behind TLS termination, or `Referrer-Policy: no-referrer` strips the `Referer` header on HTTPS <https://docs.djangoproject.com/en/6.1/ref/csrf/> | Put full scheme origins (`"https://example.com"`) in `CSRF_TRUSTED_ORIGINS`, set `SECURE_PROXY_SSL_HEADER` only when the proxy strips client copies, and use `same-origin` or `strict-origin-when-cross-origin` for `SECURE_REFERRER_POLICY` <https://docs.djangoproject.com/en/6.1/ref/checks/> | Run `manage.py check --deploy` and submit an HTTPS POST with matching `Origin` and CSRF token |
| `ValueError` for a missing staticfiles manifest entry during tests or `runserver --insecure` | `STORAGES["staticfiles"]` points to `ManifestStaticFilesStorage` (or a subclass) with `DEBUG = False` and no `staticfiles.json` from `collectstatic` <https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/> | Override `STORAGES["staticfiles"]` to `django.contrib.staticfiles.storage.StaticFilesStorage` in test settings; run `manage.py collectstatic --noinput` in release builds | Run `uv run pytest` and render a template using `{% static %}` |
| `CommandError: Conflicting migrations detected` | Parallel branches created sibling migrations on the same app with the same parent dependency <https://docs.djangoproject.com/en/6.1/topics/migrations/> | Run `uv run python manage.py makemigrations --merge` (or linearize `dependencies`) and inspect with `migrate --plan` <https://docs.djangoproject.com/en/6.1/ref/django-admin/> | Run `uv run python manage.py makemigrations --check --dry-run` |
| `django.urls.exceptions.NoReverseMatch` | `reverse()` or `{% url %}` passed missing/mismatched path converter arguments, omitted an app namespace, or named an unregistered URL pattern <https://docs.djangoproject.com/en/6.1/ref/exceptions/> | Verify `app_name`, route `name`, and converter types in `urlpatterns`; fix `urls.W001`, `urls.W002`, `urls.W003`, `urls.W005`, and `urls.W010` warnings <https://docs.djangoproject.com/en/6.1/ref/checks/> | Run `uv run python manage.py check --tag urls` and re-run the view test |
| `django.db.utils.NotSupportedError: FOR UPDATE cannot be applied to the nullable side of an outer join` | Called `select_for_update()` alongside `select_related()` over a nullable `ForeignKey` <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Restrict locked tables with `select_for_update(of=("self",))` or filter nulls with `.exclude(rel=None)` | Re-run the locking query on PostgreSQL inside `TransactionTestCase` |
| `django.core.exceptions.FieldDoesNotExist` on `Manager.raw()` | Raw SQL query omitted the model's primary key column <https://docs.djangoproject.com/en/6.1/topics/db/sql/> | Include the primary key column in the `SELECT` list (or alias it with `AS id` / `translations={...}`) | Re-run the raw query test and iterate all returned instances |
| `<Model>.NotUpdated`, a subclass of `django.core.exceptions.ObjectNotUpdated` (Django `6.0+`) | `Model.save(force_update=True)` <https://docs.djangoproject.com/en/6.1/ref/models/instances/> matched zero rows in the database <https://docs.djangoproject.com/en/6.1/ref/exceptions/> | Handle `Model.NotUpdated` (or `ObjectNotUpdated`) when an update races with a delete, or omit `force_update=True` when insert-or-update is intended | Run a test covering update against a deleted primary key |
| `django.contrib.sessions.exceptions.SessionInterrupted` (HTTP `400`) | A concurrent request flushed or deleted the session while another request was saving it <https://docs.djangoproject.com/en/6.1/ref/exceptions/> | Avoid racing logout or session flushes with parallel write requests, and catch `SessionInterrupted` if callers can hit it | Reproduce with concurrent session-modifying requests in `TransactionTestCase` |
| `OperationalError` or `IntegrityError` on PostgreSQL insert after setting explicit primary keys | Manual `pk=` inserts do not advance PostgreSQL's identity sequence <https://docs.djangoproject.com/en/6.1/ref/databases/> | Avoid hardcoding auto-increment primary keys, or reset sequences with SQL from `manage.py sqlsequencereset <app>` <https://docs.djangoproject.com/en/6.1/ref/django-admin/> | Run `sqlsequencereset`, apply it, and confirm a fresh `.create()` succeeds |

## Safe savepoint recovery inside `atomic()`

```python
from django.db import IntegrityError, transaction


@transaction.atomic
def attach_tag(post, slug):
    try:
        with transaction.atomic():
            return post.tags.create(slug=slug)
    except IntegrityError:
        return post.tags.get(slug=slug)
```

## Sources

- <https://docs.djangoproject.com/en/6.1/ref/exceptions/> (`AppRegistryNotReady`, `NoReverseMatch`, `ObjectNotUpdated`, `SessionInterrupted`, `SynchronousOnlyOperation`, `TransactionManagementError`)
- <https://docs.djangoproject.com/en/6.1/ref/applications/> (`AppConfig.ready()` model import timing)
- <https://docs.djangoproject.com/en/6.1/topics/db/transactions/> (catching `DatabaseError`/`IntegrityError` outside nested `transaction.atomic()`)
- <https://docs.djangoproject.com/en/6.1/topics/async/> (`SynchronousOnlyOperation`, `%autoawait off`, `DatabaseWrapper` thread-affinity error)
- <https://docs.djangoproject.com/en/6.1/ref/request-response/> (`HttpRequest.auser()`, `HttpRequest.get_host()`, `DisallowedHost`)
- <https://docs.djangoproject.com/en/6.1/ref/csrf/> (`CSRF_TRUSTED_ORIGINS`, HTTPS `Referer` checking, `no-referrer` breakage)
- <https://docs.djangoproject.com/en/6.1/ref/checks/> (`4_0.E001`, `urls.W001` to `urls.W010`)
- <https://docs.djangoproject.com/en/6.1/topics/testing/advanced/> (`@override_settings(ALLOWED_HOSTS=[...])` in tests)
- <https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/> (`ManifestStaticFilesStorage` `ValueError` and test storage override)
- <https://docs.djangoproject.com/en/6.1/topics/migrations/> (conflicting migrations)
- <https://docs.djangoproject.com/en/6.1/ref/django-admin/> (`makemigrations --merge`, `migrate --plan`, `sqlsequencereset`)
- <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> (`select_for_update()` outer-join `NotSupportedError`)
- <https://docs.djangoproject.com/en/6.1/topics/db/sql/> (`raw()` requiring primary key column)
- <https://docs.djangoproject.com/en/6.1/ref/databases/> (manual primary key inserts and PostgreSQL sequence drift)
- <https://docs.djangoproject.com/en/6.1/ref/models/instances/> (`save(force_update=True)` raises `NotUpdated` when no rows match, Django 6.0)
