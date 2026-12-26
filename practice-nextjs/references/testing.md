# Next.js testing

Grounded on 2026-12-12.

## Unit and component testing with Vitest

Use Vitest with React Testing Library for synchronous Client Components, synchronous Server Components, and pure helpers (<https://nextjs.org/docs/app/guides/testing/vitest>). Vitest 5 with jsdom 31 requires Node.js 24.15 or later and `@types/node@24` (replacing `@types/node@20` from `create-next-app`) (<https://nextjs.org/docs/app/guides/testing/vitest>).

```sh
pnpm add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom vite-tsconfig-paths @types/node@24
pnpm exec vitest run
pnpm exec vitest run __tests__/page.test.tsx
```

```ts
// vitest.config.mts
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import tsconfigPaths from 'vite-tsconfig-paths'

export default defineConfig({
  plugins: [tsconfigPaths(), react()],
  test: { environment: 'jsdom' },
})
```

Test files may live in `__tests__/` or colocated inside `app/`; use explicit mocks only when unit-testing custom `onNavigate` handlers or `useLinkStatus` UI (<https://nextjs.org/docs/app/guides/testing/vitest>).

## End-to-end testing with Playwright

Playwright verifies async Server Components, layouts, Server Actions, and real App Router navigation across Chromium, Firefox, and WebKit against a running production server (<https://nextjs.org/docs/app/guides/testing/playwright>).

```sh
pnpm create playwright
pnpm exec playwright install-deps   # CI Linux OS dependencies
pnpm build && pnpm start            # Start server in another process or via webServer
pnpm exec playwright test
pnpm exec playwright test tests/example.spec.ts --project=chromium
```

When using `output: 'standalone'`, copy static assets into `.next/standalone` after `next build` and point Playwright's `webServer` at the generated server (<https://nextjs.org/docs/app/guides/testing/playwright>):

```ts
// playwright.config.ts
import { defineConfig } from '@playwright/test'
const baseURL = 'http://localhost:3000'

export default defineConfig({
  webServer: {
    command: 'node .next/standalone/server.js',
    env: { HOSTNAME: 'localhost', PORT: '3000' },
    url: baseURL,
  },
  use: { baseURL },
})
```

For production-build testing of Cache Components shells with `@next/playwright` `instant()`, gate `experimental.exposeTestingApiInProductionBuild` behind a test-only env flag (`process.env.EXPOSE_TESTING_API === '1'`) and pass `{ baseURL }` to `instant()` on initial-load tests so the pause attaches before `page.goto()` (<https://nextjs.org/docs/app/guides/testing/playwright>).

## Next.js-specific test smells

| Smell | Failure caused | Fix | Source |
|---|---|---|---|
| Running `pnpm test` when `"test": "vitest"` is configured | Vitest enters watch mode by default and hangs in CI or agent gates | Invoke `pnpm exec vitest run` for one-shot runs | <https://nextjs.org/docs/app/guides/testing/vitest> |
| Running Playwright E2E only against `next dev` | Misses build-time prerendering errors, production bundling differences, and `output: 'standalone'` asset copying bugs | Run Playwright against `pnpm build && pnpm start` (or `.next/standalone/server.js`) in CI | <https://nextjs.org/docs/app/guides/testing/playwright> |
| Mocking `next/navigation` in Vitest without E2E route coverage | Tests pass while real route layouts, redirects, or Server Actions fail | Keep navigation mocks narrow (`onNavigate`, `useLinkStatus`) and cover actual routing flows in Playwright | <https://nextjs.org/docs/app/guides/testing/vitest> |
| Calling `instant(page, fn)` on initial page load without `{ baseURL }` | Helper cannot attach the navigation pause before `page.goto()`, causing flaky assertions against already-streamed content | Pass `{ baseURL }` from Playwright's fixture into `instant()` on initial-load tests | <https://nextjs.org/docs/app/guides/testing/playwright> |
| Leaving `experimental.exposeTestingApiInProductionBuild: true` unconditionally in `next.config.ts` | Ships internal testing API hooks in deployed production builds | Gate the option behind a dedicated test-server env variable (`process.env.EXPOSE_TESTING_API === '1'`) | <https://nextjs.org/docs/app/guides/testing/playwright> |
| Testing Route Handlers only via mocked frameworks instead of Web `Request`/`Response` | Hides body-consumption bugs (reading `request.text()`/`json()` twice without `request.clone()`) and response header contracts | Call Route Handler exports with Web `Request`/`NextRequest` or hit them through Playwright against `next start` | <https://nextjs.org/docs/app/guides/backend-for-frontend> |

## Sources

- <https://nextjs.org/docs/app/guides/testing> (supports: test layer split and E2E recommendation for `async` Server Components)
- <https://nextjs.org/docs/app/guides/testing/vitest> (supports: Vitest 5 + jsdom 31 Node 24.15+ / `@types/node@24` setup, `vitest.config.mts`, watch-mode default, `__tests__` vs `app/` colocation, `onNavigate`/`useLinkStatus` mocking note)
- <https://nextjs.org/docs/app/guides/testing/playwright> (supports: `pnpm create playwright`, `playwright install-deps`, production `next build && next start` recommendation, `output: 'standalone'` `webServer` config, `@next/playwright` `instant()` `{ baseURL }` and `experimental.exposeTestingApiInProductionBuild`)
- <https://nextjs.org/docs/app/guides/backend-for-frontend> (supports: single-read `Request` body and `request.clone()` behavior in Route Handlers)
