# NestJS versions and sources

Grounded on 2026-12-12. The NestJS row and the safe Node.js releases were checked again on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| NestJS (`@nestjs/core`, `@nestjs/platform-node`, `@nestjs/testing`) | 12.7.4 | 2026-12-21 | no published EOL, maintained | `https://endoflife.date/api/v1/products/nestjs/` |
| `@nestjs/cli` | 12.0.15 | 2026-11-20 | follows Nest 12 | `https://registry.npmjs.org/@nestjs/cli/latest` |
| `@nestjs/config` | 12.1.1 | 2026-11-06 | follows Nest 12 | `https://registry.npmjs.org/@nestjs/config/latest` |
| `@nestjs/drizzle` with `drizzle-orm` | 0.0.2 with 0.45.4 | 2026-10-12 | none published | `https://registry.npmjs.org/@nestjs/drizzle/latest` |
| `@nestjs/authentication` | 1.0.0 | 2026-12-04 | none published | `https://registry.npmjs.org/@nestjs/authentication/latest` |
| `@nestjs/observe` | 0.3.30 | 2026-12-02 | none published | `https://registry.npmjs.org/@nestjs/observe/latest` |
| `@nestjs/passport` (for Passport strategies) | 12.0.2 | 2026-11-13 | none published | `https://registry.npmjs.org/@nestjs/passport/latest` |
| `class-validator` (legacy DTOs only) | 0.15.1 | 2026-02-26 | none published | `https://registry.npmjs.org/class-validator/latest` |
| RxJS | 7.8.2, peer range `^7.1.0` | 2025-02-22 | none published | `https://registry.npmjs.org/rxjs/latest` |

Runtime floors:

- Nest 12 runs on Node.js 20.19 or later, or 22.12 or later on the 22.x line.
- CLI generators need Node.js 22.22.3 or later, 24.15 or later, or 26 or later.
- The two lines above are compatibility floors, not safe versions. Run 22.24.0, 24.24.0, or 26.15.1, or a later release of the same line: earlier ones have high or critical advisories.
- Nest 11 stays maintained, with active support ended 2026-08-27. Nest 10 and older are end of life.

## Maintenance checks

- Packages above are unconfirmed on 2026-12-12 for archive status and advisories unless a row says otherwise.
- `@nestjs/passport` 12.0.2 stays maintained for teams that keep Passport strategies.
- `@nestjs/observe` runs beside OpenTelemetry through its `openTelemetry` option.
- Adoption evidence: none recorded on 2026-12-12.

## Sources

- `https://endoflife.date/api/v1/products/nestjs/`
- `https://docs.nestjs.com/migration-guide`
- `https://docs.nestjs.com/faq/versions`
- `https://docs.nestjs.com/http/performance`
- `https://docs.nestjs.com/application/validation`
- `https://docs.nestjs.com/application/serialization`
- `https://docs.nestjs.com/application/configuration`
- `https://docs.nestjs.com/application/logger`
- `https://docs.nestjs.com/data/drizzle`
- `https://docs.nestjs.com/data/overview`
- `https://docs.nestjs.com/security/authentication`
- `https://docs.nestjs.com/security/encryption-and-hashing`
- `https://docs.nestjs.com/security/csrf`
- `https://docs.nestjs.com/security/helmet`
- `https://docs.nestjs.com/observability/overview`
- `https://docs.nestjs.com/observability/opentelemetry`
- `https://docs.nestjs.com/fundamentals/testing`
- `https://docs.nestjs.com/fundamentals/lifecycle-events`
- `https://docs.nestjs.com/faq/request-lifecycle`
- `https://docs.nestjs.com/fundamentals/injection-scopes`
- `https://docs.nestjs.com/recipes/async-local-storage`
- `https://docs.nestjs.com/recipes/passport`
- `https://github.com/nestjs/nest/releases/tag/v12.1.0`
- `https://github.com/nestjs/nest/releases/tag/v12.2.0`
- `https://github.com/nestjs/nest/releases/tag/v12.3.0`
- `https://github.com/nestjs/nest/releases/tag/v12.4.0`
- `https://github.com/nestjs/nest/releases/tag/v12.5.0`
- `https://github.com/nestjs/nest/releases/tag/v12.6.0`
- `https://github.com/nestjs/nest/releases/tag/v12.7.0`
- `https://github.com/nestjs/nest/releases/tag/v12.7.4`
- `https://registry.npmjs.org/@nestjs/core/latest`
- `https://registry.npmjs.org/@nestjs/cli/latest`
- `https://registry.npmjs.org/@nestjs/testing/latest`
- `https://registry.npmjs.org/@nestjs/platform-node/latest`
