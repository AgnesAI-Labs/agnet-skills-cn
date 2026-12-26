# TypeScript testing

Grounded on 2026-12-12.

| Tool | Command | What it covers |
|---|---|---|
| `vitest` type tests | `pnpm exec vitest run --typecheck` | Static type tests (`*.test-d.ts`) using `expectTypeOf` or `assertType` <https://vitest.dev/guide/testing-types> |
| `vitest` targeted and diagnostic runs | `pnpm exec vitest run --changed` or `pnpm exec vitest doctor` | Runs only tests affected by git changes, or benchmarks faster pool/isolation settings <https://vitest.dev/guide/cli> |
| `node:test` failure reruns | `node --test --test-rerun-failures /path/to/state.json` | Persists passed test locations and reruns only tests that have not yet passed <https://nodejs.org/docs/latest/api/test.html> |
| `fast-check` | `await fc.assert(fc.property(...arbitraries, predicate))` | Sync and async property checks from declared arbitraries; always `await fc.assert` <https://fast-check.dev/docs/core-blocks/properties/> |

## Smells on this stack

| Smell | Fix |
|---|---|
| Property test with no declared arbitrary, or heavy `.filter` / `fc.pre` rejection | Write `fc.property(arbitrary, predicate)` and constrain the arbitrary directly (for example `fc.string({ minLength: 2 })`) instead of dropping generated values <https://fast-check.dev/docs/core-blocks/properties/> |
| Property predicate mutating generated inputs in place | Clone inputs before mutating them; mutating inputs corrupts shrinking and failure output <https://fast-check.dev/docs/core-blocks/properties/> |
| Unawaited `t.test(...)` subtests in `node:test` | `await t.test(...)`; subtests still running when their parent finishes are cancelled and fail the test <https://nodejs.org/docs/latest/api/test.html> |
| Concrete object passed to `expectTypeOf(x).toEqualTypeOf(y)` or unchecked `@ts-expect-error` typos | Pass a type argument (`toEqualTypeOf<Expected>()`) for actionable mismatch errors, and include type-test files in `test.include` if you want runtime checks against identifier typos <https://vitest.dev/guide/testing-types> |
| `vitest related` in git hooks or scripts without `--run` | Pass `vitest related --run` (or `vitest run --changed`) so Vitest does not stay in watch mode <https://vitest.dev/guide/cli> |

## Sources

- https://vitest.dev/guide/testing-types (`--typecheck`, `*.test-d.ts`, `expectTypeOf` type arguments, and `@ts-expect-error` typo risk)
- https://vitest.dev/guide/cli (`vitest run --changed`, `vitest related --run`, and `vitest doctor`)
- https://nodejs.org/docs/latest/api/test.html (`--test-rerun-failures` and awaiting `t.test` subtests)
- https://fast-check.dev/docs/core-blocks/properties/ (`await fc.assert(fc.property(...))`, input-mutation warning, and arbitrary constraints over `.filter`/`fc.pre`)
