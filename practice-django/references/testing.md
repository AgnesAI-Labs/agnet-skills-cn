# Django testing

Grounded on 2026-12-12.

Test runners, property-test and fuzz commands, and Django-specific test smells for Django `5.2` through `6.1`. Basic `pytest-django` markers, `django_assert_num_queries`, and `AsyncClient` `query_params` live in `SKILL.md`.

## Commands

```sh
uv run pytest --reuse-db
uv run pytest --reuse-db --create-db
uv run pytest -n auto
uv run python -Wa manage.py test --parallel --keepdb --shuffle
uv run python manage.py test --debug-sql --timing --durations 10
```

- `--reuse-db` skips test DB creation between runs; pass `--create-db` after schema changes, and `--no-migrations` only when skipping migration execution is intentional <https://pytest-django.readthedocs.io/en/latest/database.html>.
- `pytest -n auto` (with `pytest-xdist`) isolates per-worker test DB names via `django_db_modify_db_settings_xdist_suffix` <https://pytest-django.readthedocs.io/en/latest/database.html>.
- `python -Wa manage.py test` surfaces Django deprecation warnings; `--parallel` distributes `TestCase` subclasses across processes (requires `tblib` for full tracebacks, unavailable on Windows/Oracle) <https://docs.djangoproject.com/en/6.1/topics/testing/overview/> <https://docs.djangoproject.com/en/6.1/ref/django-admin/>.
- Property testing and fuzzing: install `hypothesis[django]`, subclass `hypothesis.extra.django.TestCase` (or `SimpleTestCase`), and drive fuzzing with `test_fn.hypothesis.fuzz_one_input` or `uv run hypothesis fuzz` (HypoFuzz) <https://hypothesis.readthedocs.io/en/latest/reference/api.html> <https://hypothesis.readthedocs.io/en/latest/compatibility.html>.

## Django-specific test smells

| Test smell | Why it fails on Django | Better form |
| --- | --- | --- |
| Subclassing stdlib `unittest.TestCase` for tests that touch models | Skips Django transaction rollback and database flush, leaking rows across tests in order-dependent ways <https://docs.djangoproject.com/en/6.1/topics/testing/overview/> | Use `@pytest.mark.django_db` or subclass `django.test.TestCase`; use `SimpleTestCase` to forbid DB queries in unit tests <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> |
| Defaulting to `TransactionTestCase` or `@pytest.mark.django_db(transaction=True)` | Truncates all tables after each test and wipes data-migration rows (adding `serialized_rollback=True` slows tests approximately 3x) <https://docs.djangoproject.com/en/6.1/topics/testing/overview/> <https://pytest-django.readthedocs.io/en/latest/helpers.html> | Use `TestCase` with `setUpTestData()` for shared immutable setup; reserve `TransactionTestCase` for real commits, `select_for_update()`, `LiveServerTestCase`, or multi-thread tests |
| Expecting `transaction.on_commit()` callbacks to run inside `TestCase` | `TestCase` wraps every test in a rolled-back transaction, so `on_commit()` callbacks never execute <https://docs.djangoproject.com/en/6.1/topics/db/transactions/> | Wrap the call in `with self.captureOnCommitCallbacks(execute=True):` instead of switching to `TransactionTestCase` <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> |
| Testing `select_for_update()` inside `TestCase` | `TestCase`'s outer transaction hides a missing `transaction.atomic()` that will raise `TransactionManagementError` in production <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | Test `select_for_update()` code paths inside `TransactionTestCase` or `@pytest.mark.django_db(transaction=True)` |
| Mutating `django.conf.settings` directly or aliasing settings at module import time | Leaks mutated settings to later tests, skips `setting_changed` cache resets, and module-level aliases ignore overrides <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> | Use `pytest-django`'s `settings` fixture, `@override_settings(...)`, or `modify_settings(...)`, and read `settings.<NAME>` at call time <https://pytest-django.readthedocs.io/en/latest/helpers.html> |
| Using `@given(...)` on `django.test.TestCase` or relying on `pytest-django` DB marks with Hypothesis | Django and `pytest-django` reset the database once per test, not once per generated input (`pytest-django` does not yet implement Hypothesis compatibility) <https://hypothesis.readthedocs.io/en/latest/compatibility.html> | Subclass `hypothesis.extra.django.TestCase` (avoid `hypothesis.extra.django.TransactionTestCase` unless required, or suppress `HealthCheck.too_slow`) and register custom fields via `register_field_strategy()` <https://hypothesis.readthedocs.io/en/latest/reference/api.html> |
| Running Argon2, disk storage, or full `client.login()` in every test | Default password hashers are intentionally slow on user creation and authentication; disk writes leave test files behind <https://docs.djangoproject.com/en/6.1/topics/testing/overview/> <https://docs.djangoproject.com/en/6.1/ref/files/storage/> | Set `PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]` and `InMemoryStorage` in test settings; use `client.force_login(user)` outside auth-flow tests |
| Assuming `Client()` enforces CSRF, or `RequestFactory` runs middleware | `Client()` defaults to `enforce_csrf_checks=False`; `RequestFactory` / `AsyncRequestFactory` skips routing, middleware, sessions, and `request.user` <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> <https://docs.djangoproject.com/en/6.1/topics/testing/advanced/> | Pass `Client(enforce_csrf_checks=True)` to test CSRF; set `request.user` and call `view.setup(request)` when using `RequestFactory` |
| Mutating `client.session["key"] = val` without binding a variable | Each access to `client.session` creates a new `SessionStore`, discarding the write <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> | Bind `session = client.session; session["key"] = val; session.save()` |
| Re-checking permissions on the same `User` instance or assuming caches clear between tests | `ModelBackend` caches permissions on the `User` object (`refresh_from_db()` does not clear it), and Django does not flush `CACHES` between tests <https://docs.djangoproject.com/en/6.1/topics/auth/default/> <https://docs.djangoproject.com/en/6.1/topics/testing/overview/> | Re-fetch `User` from the DB after changing permissions, and clear caches in teardown (or isolate test cache keys) |
| Wrapping `async def test_*` with sync-only decorators (e.g. `@mock.patch`) | Sync decorators wrap coroutine creation rather than execution <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> | Place `@async_to_sync` inside sync decorators, or use context managers inside the `async def` test |
| Testing mail or `django.tasks` by mocking transport internals | Couples tests to backend implementation details | Assert on `django.core.mail.outbox` (`mail.outbox[0].sent_using` in `6.1`) and `default_task_backend.results` with `DummyBackend` (`clear()` between checks) <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> <https://docs.djangoproject.com/en/6.1/topics/tasks/> |

## Sources

- <https://docs.djangoproject.com/en/6.1/topics/testing/overview/> (`-Wa`, `unittest.TestCase` warning, `serialized_rollback`, `MD5PasswordHasher` in tests, caches not cleared between tests)
- <https://docs.djangoproject.com/en/6.1/topics/testing/tools/> (`SimpleTestCase`, `TestCase`, `TransactionTestCase`, `setUpTestData()`, `captureOnCommitCallbacks()`, `override_settings()`, `Client(enforce_csrf_checks=True)`, `client.session`, `mail.outbox` and `sent_using`, async test decorators)
- <https://docs.djangoproject.com/en/6.1/topics/testing/advanced/> (`RequestFactory`, `AsyncRequestFactory`, `view.setup(request)`)
- <https://docs.djangoproject.com/en/6.1/ref/django-admin/> (`test --parallel`, `--keepdb`, `--shuffle`, `--debug-sql`, `--timing`, `--durations`, `tblib`)
- <https://docs.djangoproject.com/en/6.1/topics/db/transactions/> (`on_commit()` in `TestCase`)
- <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> (`select_for_update()` inside `TestCase` vs `TransactionTestCase`)
- <https://docs.djangoproject.com/en/6.1/ref/files/storage/> (`InMemoryStorage` for tests)
- <https://docs.djangoproject.com/en/6.1/topics/auth/default/> (`ModelBackend` permission caching and `refresh_from_db()` caveat)
- <https://docs.djangoproject.com/en/6.1/topics/tasks/> (`DummyBackend.results` and `clear()`)
- <https://pytest-django.readthedocs.io/en/latest/database.html> (`--reuse-db`, `--create-db`, `--no-migrations`, `pytest-xdist` suffix)
- <https://pytest-django.readthedocs.io/en/latest/helpers.html> (`settings` fixture, `django_db(transaction=True)`, `force_login()`)
- <https://hypothesis.readthedocs.io/en/latest/compatibility.html> (Django per-input DB reset requirement, `pytest-django` compatibility note, HypoFuzz)
- <https://hypothesis.readthedocs.io/en/latest/reference/api.html> (`hypothesis.extra.django.TestCase`, `register_field_strategy()`, `fuzz_one_input`)
