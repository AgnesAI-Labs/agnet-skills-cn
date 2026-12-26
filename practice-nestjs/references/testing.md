# NestJS testing

Grounded on 2026-12-12.

Use this file when the task writes or repairs tests. Handler and e2e commands in `SKILL.md` stay there.

Test tools, each with its exact command:

- Install with `npm i --save-dev @nestjs/testing`; keep test files next to the class under test with a `.spec` or `.test` suffix <https://docs.nestjs.com/fundamentals/testing.md>.
- Build the module with `Test.createTestingModule({ controllers, providers }).compile()`; read static instances with `moduleRef.get(X)` and scoped ones with `await moduleRef.resolve(X)` <https://docs.nestjs.com/fundamentals/testing.md>.
- Swap doubles with `overrideProvider(X).useValue/useClass/useFactory`; guards, interceptors, filters, and pipes have matching `overrideGuard`, `overrideInterceptor`, `overrideFilter`, and `overridePipe` methods <https://docs.nestjs.com/fundamentals/testing.md>.
- Auto-mock broad graphs with `.useMocker((token) => ...)`; `REQUEST` and `INQUIRER` providers cannot be auto-mocked and need explicit overrides <https://docs.nestjs.com/fundamentals/testing.md>.
- Drive HTTP with supertest on `request(app.getHttpServer()).get('/cats').expect(200)`; on Fastify call `app.inject({ method: 'GET', url: '/cats' })` after `ready()`; on the Node adapter pass `new NodeAdapter()` to `createNestApplication` <https://docs.nestjs.com/fundamentals/testing.md>.
- Always `await app.init()` before requests and `await app.close()` in `afterAll` <https://docs.nestjs.com/fundamentals/testing.md>.
- AI code that calls models uses `FakeModel` from `@nestjs/ai/testing`, which answers with queued answers and records every call <https://docs.nestjs.com/llms.txt>.

Test smells specific to this stack:

| Smell | Why it hurts here | Fix |
|---|---|---|
| Asserting on `resolve()` identity | Each call returns a unique instance from its own sub-tree, so reference checks always fail <https://docs.nestjs.com/fundamentals/testing.md> | Assert behavior, not identity |
| Overriding with the production database-backed provider | Live connections make e2e slow and order-dependent | `overrideProvider(X).useValue(double)` with in-memory data |
| A missing `await app.close()` | Open handles hang the runner and poison parallel suites sharing one process | Close in `afterAll`, every suite |
| Mocking `REQUEST` through `useMocker` | Those tokens are predefined and never reach the factory | Override them explicitly with `overrideProvider` |

## Sources

- https://docs.nestjs.com/fundamentals/testing.md supports every command and smell above.
- https://docs.nestjs.com/llms.txt supports `FakeModel` from `@nestjs/ai/testing`.
