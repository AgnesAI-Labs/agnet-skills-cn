# Django security

Grounded on 2026-12-12.

Framework security hazards for Django `5.2` through `6.1`. Security defaults already in `SKILL.md` are not repeated here.

## Framework security hazards

| Hazard | Unsafe form | Safe form | Detector |
| --- | --- | --- | --- |
| SQL injection in raw queries | Interpolating values into `raw()`, `cursor.execute()`, `extra()`, or `RawSQL` (`"WHERE name = '%s'" % val`) | Use ORM expressions (`Q`, `F`, `Func`); when raw SQL is required, pass unquoted `%s` placeholders with a separate `params` sequence <https://docs.djangoproject.com/en/6.1/topics/db/sql/> | `ruff` `S610` (`extra()`), `S611` (`RawSQL`) <https://docs.astral.sh/ruff/rules/> |
| XSS in templates and inline script JSON | Unquoted HTML attributes (`<div class={{ var }}>`), `mark_safe(strip_tags(val))`, or `{{ raw_json\|safe }}` inside `<script>` | Quote every HTML attribute (`class="{{ var }}"`), never mark `strip_tags()` output safe without escaping, and pass JSON to JS with `json_script` (`{{ data\|json_script:"cfg" }}`) <https://docs.djangoproject.com/en/6.1/topics/security/> <https://docs.djangoproject.com/en/6.1/ref/utils/> | `ruff` `S308`; audit templates for `\|safe` and `{% autoescape off %}` |
| CSRF bypass and state mutation on `GET` | Decorating mutable endpoints with `@csrf_exempt`, calling `get_or_create()` in `GET` handlers, or leaving `CSRF_COOKIE_SECURE = False` | Keep `CsrfViewMiddleware` enabled, restrict mutations to `POST`/`PUT`/`PATCH`/`DELETE` (`@require_POST`), and set `CSRF_COOKIE_SECURE = True` over HTTPS <https://docs.djangoproject.com/en/6.1/ref/csrf/> | `manage.py check --deploy` (`security.W003`, `security.W016`) <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Host header poisoning and `DEBUG = True` in production | Setting `ALLOWED_HOSTS = ["*"]`, reading `request.META["HTTP_HOST"]` directly, or running `DEBUG = True` in deployment | Enumerate exact domains in `ALLOWED_HOSTS`, read hosts only through `request.get_host()`, validate `Host` at the front-end server, and enforce `DEBUG = False` <https://docs.djangoproject.com/en/6.1/topics/security/> | `manage.py check --deploy` (`security.W018`, `security.W020`) <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Readable or non-revocable signed data | Storing secrets in `signed_cookies` sessions, relying on `signed_cookies` for logout revocation, or treating `Signer` / `signing.dumps()` as encryption | Use server-side sessions (`cached_db` or `db`) when logout must revoke tokens, set `SESSION_COOKIE_SECURE = True` and `SESSION_COOKIE_HTTPONLY = True`, and pass a distinct `salt` per `Signer` purpose <https://docs.djangoproject.com/en/6.1/topics/http/sessions/> <https://docs.djangoproject.com/en/6.1/topics/signing/> | `manage.py check --deploy` (`security.W010` to `security.W015`) <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Weak `SECRET_KEY` and sensitive error reports | Shipping a `django-insecure-` key, keeping retired keys in `SECRET_KEY_FALLBACKS`, or leaving secrets in traceback locals and POST payloads | Load a 50+ char random `SECRET_KEY` from env/secret file, prune `SECRET_KEY_FALLBACKS` promptly, and place `@sensitive_variables()` (outermost) and `@sensitive_post_parameters()` on sensitive handlers <https://docs.djangoproject.com/en/6.1/howto/error-reporting/> | `manage.py check --deploy` (`security.W009`, `security.W025`) <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| User-uploaded media XSS and ASGI upload DoS | Serving `MEDIA_URL` from the app's own domain or a subdomain (`usercontent.example.com`), trusting `ImageField` Pillow checks to block HTML polyglots, or relying only on `DATA_UPLOAD_MAX_MEMORY_SIZE` | Serve uploads from a distinct registrable domain (`usercontent-example.com`), allowlist extensions, disable script execution on media paths, and cap request body size in the front-end web server <https://docs.djangoproject.com/en/6.1/topics/security/> | Deployment review; `manage.py check --deploy` (`security.W006` for `nosniff`) <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Missing TLS, clickjacking, and browser isolation headers | Omitting `SecurityMiddleware` or `XFrameOptionsMiddleware`, leaving `X_FRAME_OPTIONS` looser than `"DENY"`, or serving compressed secrets without BREACH review | Keep `SecurityMiddleware` and `XFrameOptionsMiddleware` with `X_FRAME_OPTIONS = "DENY"`, enable `SECURE_HSTS_SECONDS`, `SECURE_SSL_REDIRECT`, `SECURE_REFERRER_POLICY`, and keep `SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"` <https://docs.djangoproject.com/en/6.1/ref/middleware/> | `manage.py check --deploy` (`security.W001`, `W002`, `W004`, `W005`, `W008`, `W019`, `W021`, `W022`) <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Broken object-level authorization and stale auth sessions | Checking authentication only (`@login_required`) without filtering by owner, ignoring `user.is_active` in custom backends, or changing passwords without rotating session hashes | Scope object queries to the caller (`get_object_or_404(Order, pk=pk, owner=request.user)`), enforce `is_active` in custom backends, and call `update_session_auth_hash(request, user)` (or `aupdate_session_auth_hash()`) on password change <https://docs.djangoproject.com/en/6.1/topics/auth/default/> <https://docs.djangoproject.com/en/6.1/topics/auth/customizing/> | Multi-user authorization tests; `manage.py check` flags `auth.C009` and `auth.C010` only for `is_anonymous` or `is_authenticated` declared as methods on a custom user <https://docs.djangoproject.com/en/6.1/ref/checks/> |
| Untrusted `startapp` / `startproject` templates | Running `django-admin startproject --template=<url>` or `startapp --template=<url>` on unreviewed remote archives | Audit custom template files before running, because Django renders template syntax in `.py` files during scaffolding <https://docs.djangoproject.com/en/6.1/ref/django-admin/> | Manual audit before invoking `--template` |
| Credential brute force with no request throttling | Relying on default auth views alone to slow repeated login attempts | Deploy a Django rate limiting plugin or a web server module to throttle authentication requests <https://docs.djangoproject.com/en/6.1/topics/security/> | Deployment review |

## Safe object scoping and JSON-to-JS output

```python
from django.shortcuts import get_object_or_404, render
from django.views.decorators.debug import sensitive_post_parameters


@sensitive_post_parameters("api_token")
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, owner=request.user)
    return render(request, "orders/detail.html", {"order": order, "payload": {"id": order.pk}})
```

```html
{{ payload|json_script:"order-payload" }}
```

## Sources

- <https://docs.djangoproject.com/en/6.1/topics/security/> (unquoted attributes, SQL injection, Host header validation, distinct-domain media serving, ASGI upload body-size limit, authentication throttling)
- <https://docs.djangoproject.com/en/6.1/topics/db/sql/> (parameterized `raw()` and `cursor.execute()`, unquoted `%s` placeholders)
- <https://docs.djangoproject.com/en/6.1/ref/utils/> (`json_script()`, `strip_tags()` safety warning)
- <https://docs.djangoproject.com/en/6.1/ref/csrf/> (`CsrfViewMiddleware`, `@csrf_exempt`, safe `GET` methods, `CSRF_COOKIE_SECURE`)
- <https://docs.djangoproject.com/en/6.1/topics/http/sessions/> (`signed_cookies` readability and replay/logout limits, `SESSION_COOKIE_HTTPONLY`)
- <https://docs.djangoproject.com/en/6.1/topics/signing/> (`Signer`, `salt` namespaces, signing vs encryption)
- <https://docs.djangoproject.com/en/6.1/howto/error-reporting/> (`@sensitive_variables()`, `@sensitive_post_parameters()`, `SafeExceptionReporterFilter`)
- <https://docs.djangoproject.com/en/6.1/ref/middleware/> (`SecurityMiddleware`, `XFrameOptionsMiddleware`, `GZipMiddleware` Heal The Breach, COOP)
- <https://docs.djangoproject.com/en/6.1/topics/auth/default/> (`update_session_auth_hash()`, `aupdate_session_auth_hash()`, permission checks)
- <https://docs.djangoproject.com/en/6.1/topics/auth/customizing/> (`is_active` enforcement in custom auth backends)
- <https://docs.djangoproject.com/en/6.1/ref/django-admin/> (`startproject` / `startapp` `--template` security warning)
- <https://docs.djangoproject.com/en/6.1/ref/checks/> (`security.W001` through `security.W025`, `auth.C009`, `auth.C010`)
- <https://docs.astral.sh/ruff/rules/> (`S308`, `S610`, `S611`)
