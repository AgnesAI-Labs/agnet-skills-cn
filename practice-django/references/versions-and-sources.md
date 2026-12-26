# Django versions and sources

Grounded on 2026-12-12; the `django-ninja` and `granian` advisories and the `uvicorn` version were rechecked on 2026-12-22.

## Release lines

| Series | Latest | Series released | Patch released | Mainstream support ends | Security support ends | Python versions |
| --- | --- | --- | --- | --- | --- | --- |
| `6.1` (current) | `6.1.4` | 2026-08-05 | 2026-12-02 | 2027-04-30 | 2027-12-31 | `3.12` to `3.15` (`3.15` added in `6.1.3`) |
| `6.0` | `6.0.11` | 2025-12-03 | 2026-12-02 | 2026-08-04 (ended) | 2027-04-30 | `3.12` to `3.14` |
| `5.2` (LTS) | `5.2.20` | 2025-04-02 | 2026-12-02 | 2025-12-03 (ended) | 2028-04-30 | `3.10` to `3.14` (`3.14` added in `5.2.8`) |
| `4.2` (LTS, EOL) | `4.2.30` | 2023-04-03 | 2026-04-07 | 2023-12-04 (ended) | 2026-04-07 (EOL) | `3.8` to `3.12` |

Roadmap per DEP 20: `6.2 LTS` releases April 2027 and is supported until April 2030. It is the last `A.B` release. From January 2028, annual calendar-versioned releases (`2028`, `2029`) each get three years of support.

Minimum dependencies on Django `6.1`: PostgreSQL `15+`, MySQL `8.4+`, MariaDB `10.11+`, SQLite `3.37.0+`, `asgiref >= 3.9.1`, `psycopg >= 3.1.12` (`3.2+` for `inspectdb` `HStoreField`).

Security baseline: `6.1.4`, `6.0.11`, and `5.2.20` (released 2026-12-02) patch seven CVEs, including `CVE-2026-124827` (`RasterField` file write) and `CVE-2026-132092` (`range` / `in` SQL injection).

## Pick versions

Each pick was checked on 2026-12-12 against PyPI release metadata, GitHub archive status, GitHub security advisories, and OSV (`api.osv.dev/v1/querybatch`). Every listed repository was unarchived with 0 unresolved advisories on the listed version.

| Pick | Version | Released | Replaces | Verification notes |
| --- | --- | --- | --- | --- |
| `django-stubs` | `6.1.3` | 2026-12-05 | `django-types` | Supports Django `5.2`, `6.0`, `6.1`; required by `ty`. |
| `pytest` + `pytest-django` | `9.2.0` / `4.14.0` | 2026-10-27 / 2026-08-10 | `manage.py test` | 0 advisories on both. |
| `hypothesis` | `6.173.2` | 2026-12-11 | Ad hoc edge fixtures | 0 advisories. |
| `django-ninja` | `1.8.0` | 2026-11-08 | `djangorestframework` (`3.18.3`) | Supports Django `6.1` (PyPI classifier); two advisories on the repository security page, neither yet in OSV or the GitHub advisory database: GHSA-8824-xgqv-rgm4 (critical, authentication lost on a shared nested `Router`, fixed in `1.6.4` and `1.7.2`) and GHSA-3xhw-3fh7-p6fv (medium, fixed in `1.6.5` and `1.7.3`); none affects `1.8.0`. |
| `pydantic-settings` | `2.16.4` | 2026-12-03 | `django-environ` (`0.14.0`), `python-dotenv` | One advisory, GHSA-4xgf-cpjx-pc3j (affects `2.12.0` to `2.14.2`, fixed in `2.14.2`); none at `2.16.4`. |
| `psycopg` + `psycopg-pool` | `3.3.10` / `3.3.4` | 2026-12-08 | `psycopg2` (`2.9.13`) | Django's recommended driver. |
| `argon2-cffi` | `25.1.0` | 2025-06-03 | Default PBKDF2, `bcrypt` | Installed via `django[argon2]`. |
| `granian` | `2.8.10` | 2026-12-03 | `gunicorn` (`27.0.1`), `uvicorn` (`0.58.0`, Beta), `daphne`, `uwsgi` | Four advisories: GHSA-f5p7-9fr5-8jmj and GHSA-vrg7-482j-p6f6 (OSV also lists PYSEC-2026-2502 and PYSEC-2026-2503), fixed in `2.7.4`; GHSA-vxg4-47v8-5phf, fixed in `2.8.5`; and GHSA-58xq-375p-x9cm (high), fixed in `2.8.6`. None affects `2.8.10`. |
| `django.tasks` + `huey` | `3.5.5` | 2026-12-11 | `celery` (`5.7.0`) | `HueyBackend` for Django `6.0+` `TASKS`; `django-tasks-db` `0.13.0` and `django-tasks-rq` `0.12.0` remain PyPI Beta. |
| `whitenoise` | `6.12.0` | 2026-02-27 | Unhashed static serving | Integrates with `STORAGES`. |
| `django-storages` | `1.14.6` | 2025-04-02 | Custom S3 / GCS wrappers | |
| `django-allauth` | `65.23.1` | 2026-12-04 | Custom OAuth / account views | Supports Django `6.1`. |
| `django-cors-headers` | `4.9.0` | 2025-09-18 | Custom CORS middleware | |
| `django-debug-toolbar` | `9.0.0` | 2026-12-07 | Ad hoc query printing | Supports Django `6.1`; one advisory, GHSA-pghf-347x-c2gj (OSV alias PYSEC-2021-10), fixed in `1.11.1`, `2.2.1`, and `3.2.1`; none affects `9.0.0`. |
| `django-upgrade` | `1.33.0` | 2026-10-02 | Manual deprecation edits | Targets up to Django `6.1` since `1.31.0`. |

The Python tool versions (`uv`, `ruff`, `ty`, `pytest`) live in `practice-python/references/versions-and-sources.md`.

## Maintenance checks

- Recheck each pick for archive status, open advisories, and Django `6.x` support before refreshing.
- `ruff` `DJ` rules maintained here: `DJ008` (`__str__` on models), `DJ012` (model body ordering), `DJ013` (`@receiver` outermost).
- `ty` Django support infers field types, `null=True`, automatic `id` / `pk`, forward `ForeignKey` / `OneToOneField` and `<field>_id`, `get_<field>_display()`, `get_next_by_<field>()`, and `Meta` overrides.
- Standard layout: `config/` holding `__init__.py`, `asgi.py`, `settings.py`, `urls.py`, `wsgi.py`; each app holding `admin.py`, `apps.py`, `migrations/`, `models.py`, `tasks.py`, `tests/`, `urls.py`, `views.py`.

## Sources

- https://endoflife.date/api/v1/products/django/
- https://www.djangoproject.com/download/
- https://www.djangoproject.com/community/ecosystem/
- https://docs.djangoproject.com/en/6.1/releases/6.1/
- https://docs.djangoproject.com/en/6.1/releases/6.1.4/
- https://docs.djangoproject.com/en/6.1/releases/6.0/
- https://docs.djangoproject.com/en/6.1/releases/5.2/
- https://docs.djangoproject.com/en/6.1/releases/5.2.20/
- https://docs.djangoproject.com/en/6.1/releases/5.1/
- https://docs.djangoproject.com/en/6.1/releases/security/
- https://docs.djangoproject.com/en/6.1/topics/async/
- https://docs.djangoproject.com/en/6.1/topics/db/fetch-modes/
- https://docs.djangoproject.com/en/6.1/topics/db/models/
- https://docs.djangoproject.com/en/6.1/topics/db/queries/
- https://docs.djangoproject.com/en/6.1/topics/db/optimization/
- https://docs.djangoproject.com/en/6.1/topics/db/transactions/
- https://docs.djangoproject.com/en/6.1/ref/models/constraints/
- https://docs.djangoproject.com/en/6.1/ref/models/expressions/
- https://docs.djangoproject.com/en/6.1/ref/databases/
- https://docs.djangoproject.com/en/6.1/ref/django-admin/
- https://docs.djangoproject.com/en/6.1/ref/files/storage/
- https://docs.djangoproject.com/en/6.1/topics/auth/customizing/
- https://docs.djangoproject.com/en/6.1/topics/auth/passwords/
- https://docs.djangoproject.com/en/6.1/topics/security/
- https://docs.djangoproject.com/en/6.1/howto/csp/
- https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/
- https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
- https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/granian/
- https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
- https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/granian/
- https://docs.djangoproject.com/en/6.1/howto/static-files/deployment/
- https://docs.djangoproject.com/en/6.1/topics/email/
- https://docs.djangoproject.com/en/6.1/topics/tasks/
- https://docs.djangoproject.com/en/6.1/topics/testing/tools/
- https://docs.djangoproject.com/en/6.1/intro/tutorial01/
- https://docs.astral.sh/ty/features/third-party/django/
- https://docs.astral.sh/ty/reference/versioning/
- https://docs.astral.sh/uv/guides/projects/
- https://docs.astral.sh/ruff/formatter/
- https://docs.astral.sh/ruff/rules/
- https://github.com/typeddjango/django-stubs
- https://pytest-django.readthedocs.io/en/latest/
- https://hypothesis.readthedocs.io/en/latest/reference/strategies.html#django
- https://django-ninja.dev/
- https://django-ninja.dev/guide/errors/
- https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/
- https://huey.readthedocs.io/en/latest/contrib.html
- https://github.com/coleifer/huey
- https://whitenoise.readthedocs.io/en/latest/django.html
- https://pypi.org/pypi/django/json
- https://pypi.org/pypi/django-stubs/json
- https://pypi.org/pypi/pytest/json
- https://pypi.org/pypi/pytest-django/json
- https://pypi.org/pypi/hypothesis/json
- https://pypi.org/pypi/django-ninja/json
- https://pypi.org/pypi/pydantic-settings/json
- https://pypi.org/pypi/psycopg/json
- https://pypi.org/pypi/psycopg-pool/json
- https://pypi.org/pypi/argon2-cffi/json
- https://pypi.org/pypi/granian/json
- https://pypi.org/pypi/huey/json
- https://pypi.org/pypi/whitenoise/json
- https://pypi.org/pypi/django-storages/json
- https://pypi.org/pypi/django-allauth/json
- https://pypi.org/pypi/django-cors-headers/json
- https://pypi.org/pypi/django-debug-toolbar/json
- https://pypi.org/pypi/django-upgrade/json
- https://api.osv.dev/v1/querybatch
