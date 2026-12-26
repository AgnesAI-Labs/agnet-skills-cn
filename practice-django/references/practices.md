# Django practices

Grounded on 2026-12-12.

Framework-level design and code review practices for Django `5.2` through `6.1`. General Python practices live in `practice-python`.

## Model, view, and migration review pairs

| Bad practice | Best practice | Failure caused |
| --- | --- | --- |
| Setting `null=True` on `CharField` or `TextField` without `unique=True` and `blank=True` | Store empty text as `""` (`null=False`, `blank=True`); add `null=True` only when `unique=True` and `blank=True` must allow multiple blank rows <https://docs.djangoproject.com/en/6.1/ref/models/fields/> | Creates two "no data" states (`NULL` and `""`), breaks equality filters, and triggers `ruff` `DJ001` <https://docs.astral.sh/ruff/rules/> |
| Assuming `Model.save()` validates fields and constraints | Validate untrusted writes through `ModelForm.is_valid()` or call `obj.full_clean()` before `obj.save()` <https://docs.djangoproject.com/en/6.1/ref/models/instances/> | `save()` skips `clean_fields()`, `clean()`, `validate_unique()`, and `validate_constraints()`, persisting invalid data until a DB error fires |
| Overriding `Model.__init__()` for custom construction | Add a `@classmethod` factory on the model or a creation method on a custom `models.Manager` <https://docs.djangoproject.com/en/6.1/ref/models/instances/> | Altering `__init__()` breaks `from_db()` / `save()` signatures and can trigger infinite recursion when accessing model fields |
| Putting a mutable object in a field default (`JSONField(default={})`) | Pass a callable (`JSONField(default=dict)`) <https://docs.djangoproject.com/en/6.1/ref/models/fields/> | Every model instance shares one mutable object; flagged by system check `fields.E010` <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Overriding `save()` or `pre_save`/`post_save` signals as the only invariant gate | Enforce data invariants with `Meta.constraints` (`CheckConstraint`, `UniqueConstraint`) and explicit service methods <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> | `QuerySet.update()`, `bulk_create()`, `bulk_update()`, and `QuerySet.delete()` skip `save()`, `delete()`, and save signals |
| Importing live model classes inside `RunPython` migrations (`from app.models import Order`) | Resolve historical models with `apps.get_model("app", "Order")` and pass `.using(schema_editor.connection.alias)` <https://docs.djangoproject.com/en/6.1/ref/migration-operations/> | Replaying migrations after later model changes crashes on missing columns; omitting `.using()` writes to `"default"` on multi-DB setups |
| Adding a non-nullable `unique=True` field with a callable default in one `AddField` migration | Split into three migrations: `AddField(..., null=True)`, `RunPython` backfill, then `AlterField(..., unique=True, null=False)` <https://docs.djangoproject.com/en/6.1/howto/writing-migrations/> | Django evaluates the default once for all existing rows and fails with `IntegrityError` |
| Mixing DDL and `RunPython` in one PostgreSQL migration, or putting `AddIndexConcurrently` in an atomic migration | Separate schema and data migrations; set `atomic = False` for `AddIndexConcurrently` / `RemoveIndexConcurrently`; split `AddConstraintNotValid` and `ValidateConstraint` across two migrations <https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/operations/> | PostgreSQL fails with pending trigger events (`OperationalError`) or rejects `CONCURRENTLY` inside a transaction <https://docs.djangoproject.com/en/6.1/ref/migration-operations/> |
| Importing `django.contrib.auth.models.User` directly in foreign keys or signal senders | Point foreign keys and signal senders at `settings.AUTH_USER_MODEL`, and call `get_user_model()` at runtime; set a custom user model before the first migration <https://docs.djangoproject.com/en/6.1/topics/auth/customizing/> | Breaks projects that swap `AUTH_USER_MODEL` (`fields.E301`) and causes migration dependency surgery mid-project <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Running queries in `AppConfig.ready()` or dispatching internal logic through custom signals | Import `signals` modules in `AppConfig.ready()` (pass `dispatch_uid` for bound receivers), keep DB queries out of `ready()`, and call project functions directly instead of custom signals <https://docs.djangoproject.com/en/6.1/topics/signals/> | Queries in `ready()` hit the production DB during `manage.py test` startup; repeated `ready()` calls duplicate bound receivers <https://docs.djangoproject.com/en/6.1/ref/applications/> |
| Mutating attributes configured through `View.as_view(...)` or sharing mutable class attributes on a `View` | Compute per-request state in `setup()`, `get_context_data()`, or method locals <https://docs.djangoproject.com/en/6.1/topics/class-based-views/intro/> | Attributes passed to `as_view()` are created once at URLconf import time and leak state across concurrent requests |
| Using `TextChoices` / `IntegerChoices` member names `choices`, `labels`, `values`, or `names` | Avoid reserved enum property names, and do not reorder `choices` casually <https://docs.djangoproject.com/en/6.1/ref/models/fields/> | Collides with Django's generated enum properties; reordering `choices` generates unnecessary migrations |
| Passing a non-`dict` list directly to `JsonResponse(items)` | Return a `dict` envelope (`JsonResponse({"items": items})`), or pass `safe=False` explicitly when a top-level array is required <https://docs.djangoproject.com/en/6.1/ref/request-response/> | `JsonResponse` defaults to `safe=True` and raises `TypeError` for non-`dict` payloads |
| Modifying schema via `RunSQL` without updating Django's migration state | Wrap raw DDL in `SeparateDatabaseAndState(database_operations=..., state_operations=...)` and inspect with `sqlmigrate` and `makemigrations --dry-run` <https://docs.djangoproject.com/en/6.1/ref/migration-operations/> | Autodetector drifts from the real schema and generates destructive follow-up migrations |

## Historical `RunPython` migration shape

```python
from django.db import migrations
def backfill_slugs(apps, schema_editor):
    Article = apps.get_model("blog", "Article")
    db = schema_editor.connection.alias
    for row in Article.objects.using(db).filter(slug="").iterator(chunk_size=500):
        row.slug = f"article-{row.pk}"
        row.save(using=db, update_fields=["slug"])
class Migration(migrations.Migration):
    operations = [migrations.RunPython(backfill_slugs, migrations.RunPython.noop)]
```

## Sources

- <https://docs.djangoproject.com/en/6.1/ref/models/fields/> (`null` vs `blank` on strings, `JSONField(default=dict)`, `TextChoices` / `IntegerChoices` reserved names and migration ordering)
- <https://docs.djangoproject.com/en/6.1/ref/models/instances/> (`save()` skipping `full_clean()`, avoiding `__init__()` overrides)
- <https://docs.djangoproject.com/en/6.1/ref/models/querysets/> (`update()`, `bulk_create()`, `bulk_update()`, `delete()` bypassing `save()`/`delete()` and signals)
- <https://docs.djangoproject.com/en/6.1/ref/migration-operations/> (`RunPython` historical models via `apps.get_model()`, `schema_editor.connection.alias`, `SeparateDatabaseAndState`, PostgreSQL DDL + `RunPython` pending trigger events)
- <https://docs.djangoproject.com/en/6.1/howto/writing-migrations/> (three-step unique field migration, `atomic = False` batched data migrations)
- <https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/operations/> (`AddIndexConcurrently`, `RemoveIndexConcurrently`, `AddConstraintNotValid`, `ValidateConstraint`)
- <https://docs.djangoproject.com/en/6.1/topics/auth/customizing/> (`AUTH_USER_MODEL`, `get_user_model()`, custom user before first migration)
- <https://docs.djangoproject.com/en/6.1/ref/applications/> (`AppConfig.ready()` DB query warning and multiple-call idempotency)
- <https://docs.djangoproject.com/en/6.1/topics/signals/> (direct function calls over custom signals, `dispatch_uid` for bound receivers)
- <https://docs.djangoproject.com/en/6.1/topics/class-based-views/intro/> (`View.as_view()` import-time attribute configuration)
- <https://docs.djangoproject.com/en/6.1/ref/request-response/> (`JsonResponse` `safe=True` default)
- <https://docs.djangoproject.com/en/6.1/ref/checks/> (`fields.E010`, `fields.E301`)
- <https://docs.astral.sh/ruff/rules/> (`DJ001`)
