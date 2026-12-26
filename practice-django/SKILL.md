---
name: "practice-django"
name_zh: "《Django》开发实践"
description: "Use when writing, reviewing, or refactoring Django code, models, views, migrations, templates, or settings. Not for plain Python libraries, FastAPI services, or frontend assets."
description_zh: "适用于编写、审查或重构 Django 代码、模型、视图、迁移、模板或配置。不适用于纯 Python 库、FastAPI 服务或前端资源。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "django"
  - "development"
examples:
  - "Use practice django for this task"
  - "Help me apply practice django to my current project"
examples_zh:
  - "使用《Django》开发实践处理此任务"
  - "帮助我将《Django》开发实践应用到当前项目中"
---

# Django practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes the Django forms an agent writes from memory: removed settings and arguments, the 6.x fetch modes, async ORM, and security defaults.

## Before you write

Read `pyproject.toml`, `uv.lock`, `.python-version`, `manage.py`, and the active `settings.py` module. The project's Django and Python pins win; never raise a pin unasked. Python tooling (`uv`, `ruff`, `ty`, `pytest`) follows the project's Python setup and `practice-python`.

Which Python a Django line accepts:

| Django line | Python versions |
| --- | --- |
| `6.1` | `3.12` to `3.15` (`3.15` added in `6.1.3`) |
| `6.0` | `3.12` to `3.14` |
| `5.2` LTS | `3.10` to `3.14` (`3.14` added in `5.2.8`) |

Django `5.2` does not support Python `3.15`. Code written for a `5.2` project must stay valid on its floor, even when the syntax forms in `practice-python` are newer.

Project settings that are easy to get wrong:

- `ty` infers Django fields and relations only with `django-stubs` `6.1.3+` installed in the project environment.
- `ruff` selects the Django rules as `DJ`, the security rules as `S` (their detectors are in `references/security.md`), and `ASYNC`, `DTZ`, and `RUF` as well.
- `pytest` finds the settings through a TOML table:

```toml
[tool.ruff]
target-version = "py314"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "DJ", "S", "ASYNC", "DTZ", "RUF"]

[tool.ruff.lint.per-file-ignores]
"*/migrations/*.py" = ["E501", "RUF012"]
"**/tests/**" = ["S101"]

[tool.pytest]
DJANGO_SETTINGS_MODULE = "config.settings"
```

- New project inside a `uv` project: `django-admin startproject config .`, then `manage.py startapp <app>`. Dependencies: `uv add django "psycopg[binary,pool]" "django[argon2]" granian pydantic-settings`, then `uv add --dev ruff ty django-stubs pytest pytest-django hypothesis`. Run management commands as `uv run python manage.py ...`.

Grounded on 2026-12-12 against Django 6.1.4, Django 5.2.20, `django-stubs` 6.1.3, `pytest-django` 4.14.0.

## Picks for new code

| Pick | Replaces | Why |
| --- | --- | --- |
| `ty` with `django-stubs` | `mypy`, `pyright`, `django-types` | `ty` is the Python pick; `django-stubs` `6.1.3+` lets it infer fields and relations. |
| `pytest` with `pytest-django` | `manage.py test` | Fixtures and parallel runs while existing `TestCase` suites keep working. |
| `django-ninja` | `djangorestframework` | Pydantic v2 schemas validate input before handlers run and emit OpenAPI. |
| `pydantic-settings` | `django-environ`, raw `os.environ` | Typed settings validated at startup with per-field errors. |
| `psycopg[pool]` | `psycopg2` | Django's recommended driver; enables `OPTIONS["pool"]` and async. |
| `granian` | `gunicorn`, `uvicorn`, `daphne` | Documented by Django `6.1` for both ASGI and WSGI. |
| `django.tasks` with `huey` | `celery` | First-party `6.0+` task API with `ENQUEUE_ON_COMMIT`. |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Changed in |
| --- | --- | --- |
| `DEFAULT_FILE_STORAGE`, `STATICFILES_STORAGE`, `get_storage_class()` | `STORAGES["default"]`, `STORAGES["staticfiles"]`, `storages[alias]` | Removed 5.1 |
| `Meta.index_together` | `Meta.indexes = [models.Index(fields=[...])]` | Removed 5.1 |
| `SHA1PasswordHasher`, `UnsaltedMD5PasswordHasher` | `Argon2PasswordHasher` or `PBKDF2PasswordHasher` | Removed 5.1 |
| `CICharField`, `CIEmailField`, `CITextField` | `CharField(db_collation=...)` or `TextField` | Removed 5.1 |
| `assertQuerysetEqual`, `assertFormsetError` | `assertQuerySetEqual`, `assertFormSetError` | Removed 5.1 |
| `CheckConstraint(check=Q(...))` | `CheckConstraint(condition=Q(...), name=...)` | Removed 6.0 |
| Positional `BaseConstraint` args, `obj.save(True)`, positional `asave()` | Keyword arguments, `obj.save(update_fields=[...])` | Removed 6.0 |
| `format_html(f"<b>{val}</b>")` | `format_html("<b>{}</b>", val)`; a call with no arguments fails | Removed 6.0 |
| `BigAutoField` set in every `settings.py` and `AppConfig` | Omit it; `BigAutoField` is the default. Set `AutoField` only for legacy 32-bit primary keys. | Changed 6.0 |
| `forms.URLField` assuming `"http"`, or `FORMS_URLFIELD_ASSUME_HTTPS` | The default scheme is `"https"`; the transitional setting is removed. | Changed 6.0 |
| `as_sql()` returning `(sql, [p1, p2])` | Return `tuple[str, tuple]`, as in `(*lhs_params, *rhs_params)` | Changed 6.0 |
| `ADMINS = [("Name", "ops@example.com")]` | `["ops@example.com"]` or `['"Name" <ops@example.com>']` | Deprecated 6.0 |
| Positional `fail_silently` or extra `EmailMessage` args | Keyword arguments | Deprecated 6.0 |
| `contrib.postgres.aggregates.StringAgg(..., ordering=...)` | `django.db.models.StringAgg(..., delimiter=Value(","), order_by=...)` | Deprecated 6.0, `ordering=` removed 6.1 |
| `login(request, None)` falling back to `request.user` | Pass the explicit `user` to `login()` / `alogin()` | Removed 6.1 |
| `finders.find(path, all=True)` | `finders.find(path, find_all=True)` | Removed 6.1 |
| `RemoteUserMiddleware` overriding only `process_request()` | Override both `process_request()` and `aprocess_request()` | Removed 6.1 |
| `transaction.savepoint()` | `transaction.savepoint_create()` or nested `transaction.atomic()` | Deprecated 6.1 |
| `contrib.postgres.aggregates.BitAnd` / `BitOr` / `BitXor` | `django.db.models.BitAnd` / `BitOr` / `BitXor` | Deprecated 6.1 |
| `salted_hmac(salt, value)` | Pass `algorithm="sha256"` | Deprecated 6.1 |
| `EMAIL_BACKEND`, `EMAIL_*`, `get_connection()`, `connection=` | The `MAILERS` dict, `mail.mailers[alias]`, and `using="alias"` | Deprecated 6.1, removal 2028 |
| `qs.select_related()`, `ModelAdmin.list_select_related = True` | `select_related("author")`, `fetch_mode(models.FETCH_PEERS)`, or `fetch_mode(models.FETCH_RAISE)` | Deprecated 6.1 |
| `qs.values_list(flat=True)` | `qs.values_list("pk", flat=True)` | Deprecated 6.1 |
| `filter(data=None)` on a top-level `JSONField` | `filter(data=JSONNull())` for JSON `null`, `filter(data__isnull=True)` for SQL `NULL` | Deprecated 6.1 |
| `"Bcc"` in `EmailMessage` `headers` | The `bcc=[...]` keyword; the header form raises `ValueError` | Changed 6.1 |
| `q1.values("a").union(q2.values("a"))` keeping `Meta.ordering` | Call `.order_by()` with no arguments after combining | Changed 6.1 |
| `first()` / `last()` after `.order_by()` assuming primary-key order | Pass `.order_by("pk")` when the order must be deterministic | Changed 6.1 |
| `{{ book..title }}` | `{{ book.title }}` | Deprecated 6.1 |
| `on_delete` signals on large child tables | `on_delete=models.DB_CASCADE`, `DB_SET_NULL`, or `DB_SET_DEFAULT`; deletion runs in SQL without loading rows. It does not fire `pre_delete` / `post_delete`. | 6.1 |
| Slicing or paginating an unordered queryset | Check `qs.totally_ordered` | 6.1 |
| Hand-written pagination links, template fragments as files | `{% querystring page=page.next_page_number %}` (multiple mappings since 6.0); `{% partialdef name %}`, `{% partial name %}`, `template.html#name` | 5.1, 6.0 |
| A table with a natural multi-column key | `CompositePrimaryKey("version", "name")`; `QuerySet.raw()` and non-`__in` subquery lookups support it | 5.2, 6.0 |
| Reloading a row after an `F()` assignment | `F()` assignments and `GeneratedField` values refresh on `save()` through `RETURNING` on PostgreSQL, SQLite, and Oracle; they are marked deferred on MySQL and MariaDB | 6.0 |
| `RasterField` treated as editable | `RasterField.editable` is `False`; treat it as untrusted input | 6.1.4, 5.2.20 |
| `EmailMessage.message()` returning the old message class | It returns Python's `email.message.EmailMessage` | 6.0 |
| Background work through ad hoc post-commit hooks | `@django.tasks.task` on a module-level function with JSON-round-trippable arguments; `ImmediateBackend` and `DummyBackend` never in production | 6.0 |
| A task enqueued, an email sent, or a cache updated inside a transaction | `transaction.on_commit(partial(fn, ...))`, so a rollback never triggers the side effect | stable API |

Forms that have no version gate and are wrong as usually written from memory:

- In an `async def` view, build querysets with the non-blocking methods (`filter()`, `select_related("author")`, `prefetch_related()`) and execute with `aget()`, `afirst()`, `acreate()`, `adelete()`, `acount()`, `aexists()`, `asave()`, or `async for`. An unfetched relation or a `defer()` / `only()` field raises `SynchronousOnlyOperation`.
- `transaction.atomic()` does not run in async mode. Put the whole unit in one synchronous helper and cross the boundary once with `await sync_to_async(fn, thread_sensitive=True)(...)`; never call it per row. Never set `DJANGO_ALLOW_ASYNC_UNSAFE` in production.
- `fetch_mode()` on a queryset controls lazy loads across its fetched tree. `FETCH_PEERS` turns N+1 foreign-key, one-to-one, generic-relation, and deferred-field accesses into 2 queries. `FETCH_RAISE` raises `FieldFetchBlocked` on an unintended lazy load. A custom manager's `get_queryset()` can set it model-wide.
- `PasswordHasher` order: put `"django.contrib.auth.hashers.Argon2PasswordHasher"` first in `PASSWORD_HASHERS` (needs `argon2-cffi`) and keep the existing hashers below it so passwords upgrade at login.
- `ty` with `django-stubs` cannot infer a string-referenced foreign key on its own. Annotate it: `book: "models.ForeignKey[Book]" = models.ForeignKey("Book", on_delete=models.CASCADE)`. It does not check reverse relations or query keyword names.
- Behind a transaction pooler such as PgBouncer, set `DISABLE_SERVER_SIDE_CURSORS = True` or wrap `iterator()` in `transaction.atomic()`.
- When decorating `View.dispatch()` with `method_decorator()`, declare `async def dispatch(...)`.

Security defaults:

- `"django.contrib.auth.middleware.LoginRequiredMiddleware"` in `MIDDLEWARE` denies unauthenticated views by default; mark public views `@login_not_required`.
- `"django.middleware.csp.ContentSecurityPolicyMiddleware"` with `SECURE_CSP` built from `django.utils.csp.CSP` constants (`CSP.SELF`, `CSP.NONCE`). Add `"django.template.context_processors.csp"` and emit nonces with `{% csp_nonce_attr %}` (also `{% csp_nonce_attr form.media %}`, 6.1). Never cache HTML that carries a per-request nonce.
- Every `ModelForm` declares explicit `fields = [...]`. `fields = "__all__"` (`DJ007`) and `exclude = [...]` (`DJ006`) expose new columns to mass assignment.
- Never pass `locals()` to `render()` (`DJ003`), and never pass untrusted data to `mark_safe()`.

Settings blocks:

```python
import os

SMTP_HOST = os.environ["SMTP_HOST"]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "CONN_MAX_AGE": 0,
        "CONN_HEALTH_CHECKS": True,
        "OPTIONS": {"pool": {"min_size": 2, "max_size": 10, "timeout": 10}},
    },
}
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {"host": SMTP_HOST, "use_tls": True},
    },
}
TASKS = {
    "default": {
        "BACKEND": "huey.contrib.djhuey.tasks_backend.HueyBackend",
        "ENQUEUE_ON_COMMIT": True,
    },
}
```

`CONN_MAX_AGE = 0` with `OPTIONS["pool"]` is the ASGI-safe setup; per-thread persistent connections do not fit ASGI concurrency. `WhiteNoiseMiddleware` goes right after `SecurityMiddleware`.

Testing: `@pytest.mark.django_db` for tests that touch the database, `django_assert_num_queries` or `TestCase.assertNumQueries()` against N+1 regressions, `django.test.AsyncClient` for async views with `query_params={...}` (5.1), and `hypothesis.extra.django.from_model()` / `from_form()` inside transactional tests.

Serving with Granian from the directory holding `manage.py`: `uv run granian config.asgi:application --interface asgi`, or `config.wsgi:application --interface wsgi`.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Django-specific gates, under `timeout`. Then run the gates in `practice-python`, including its type check, unchanged.

```sh
timeout 60 uv run python manage.py check
timeout 60 uv run python manage.py check --deploy --fail-level WARNING
timeout 60 uv run python manage.py makemigrations --check --dry-run
```

`check --deploy` fails on `mail.E001` (a development email backend in production) and `mail.W001` (no `"default"` mailer). In `6.1`, `check` supplies all database aliases when `--database` is omitted; database-tagged checks need `--database` or `--tag database`.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
| --- | --- |
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task pins a package, checks a release or support date, or needs the fixed version of a CVE |
