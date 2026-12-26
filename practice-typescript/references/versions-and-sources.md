# Versions and sources

Grounded on 2026-12-22.

Loaded only when refreshing `practice-typescript` or checking where a fact came from. Each row gives the version, its release date, and its support end, with the source page to reopen.

## Dated versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `typescript` | 7.1.2 | 2026-12-17 | until 7.2 ships | https://github.com/microsoft/TypeScript/releases/tag/v7.1.2 |
| `typescript` pre-release | 7.2.0-dev (npm `next`) | nightly builds only; stay on 7.1.2 | n/a | https://github.com/microsoft/TypeScript/releases |
| ECMAScript | ES2026 (17th edition) | 2026-06 | annual edition | https://ecma-international.org/publications-and-standards/standards/ecma-262/ |
| Node.js 26 (Active LTS) | 26.15.1 | 2026-12-17 (line released 2026-05-05, LTS from 2026-10-28) | active ends 2027-10-20; EOL 2029-04-30 | https://raw.githubusercontent.com/nodejs/Release/main/schedule.json |
| Node.js 24 (Maintenance LTS) | 24.24.0 | 2026-12-09 | active ends 2026-10-20; EOL 2028-04-30 | https://raw.githubusercontent.com/nodejs/Release/main/schedule.json |
| Node.js 22 (Maintenance LTS) | 22.24.0 | 2026-12-09 | active ended 2025-10-21; EOL 2027-04-30 | https://raw.githubusercontent.com/nodejs/Release/main/schedule.json |
| Node.js 25 and 20 | 25.9.0 and 20.20.2 | n/a | EOL 2026-06-01 and 2026-04-30; do not use | https://raw.githubusercontent.com/nodejs/Release/main/schedule.json |
| Node.js 27 | alpha; starts 2027-04-22 | n/a | do not target | https://raw.githubusercontent.com/nodejs/Release/main/schedule.json |
| Temporal (built in) | on by default in Node.js 26.0.0 | 2026-05-05 | built in | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal |
| Undici (inside Node.js 26.15.1 `fetch`) | 8.14.1 | 2026-12-04 | built in | https://registry.npmjs.org/undici/latest |
| `pnpm` | 12.30.1 | 2026-12-17 | rolling | https://github.com/pnpm/pnpm/releases/tag/v12.30.1 |
| `@biomejs/biome` | 2.6.11 | 2026-12-12 | rolling | https://github.com/biomejs/biome/releases |
| `oxlint` | 1.99.0 | 2026-12-21 | rolling | https://github.com/oxc-project/oxc/releases |
| `oxlint-tsgolint` | 7.1.2000 | 2026-12-17 | rolling | https://github.com/oxc-project/tsgolint/releases |
| `vitest` | 5.1.2 | 2026-11-25 | rolling | https://registry.npmjs.org/vitest/latest |
| `effect` | 4.2.1 | 2026-12-06 | rolling | https://registry.npmjs.org/effect/latest |
| `valibot` | 1.6.0 | 2026-12-04 | rolling | https://registry.npmjs.org/valibot/latest |
| `zod` | 4.6.7 | 2026-10-12 | kept only where a project already uses it | https://registry.npmjs.org/zod/latest |
| `arktype` | 3.0.11 | 2026-12-18 | an option only; the skill picks `valibot` | https://registry.npmjs.org/arktype/latest |
| `fast-check` | 5.0.1 | 2026-12-17 | rolling | https://registry.npmjs.org/fast-check/latest |
| `rolldown` | 1.5.1 | 2026-12-16 | rolling | https://registry.npmjs.org/rolldown/latest |
| `tsdown` | 0.23.11 | 2026-12-19 | pre-1.0; the project's own builder wins | https://registry.npmjs.org/tsdown/latest |
| `tsup` | 9.0.0 | 2026-10-14 | stable major line for `esbuild` bundling | https://registry.npmjs.org/tsup/latest |
| `esbuild` | 0.28.2 | 2026-08-08 | pre-1.0 | https://registry.npmjs.org/esbuild/latest |
| `oxfmt` | 0.84.0 | 2026-12-21 | pre-1.0; not picked | https://registry.npmjs.org/oxfmt/latest |
| `typescript-eslint` | 8.77.0 | 2026-12-21 | peers stop below TS 7 (typescript >=4.8.4 <6.1.0); not picked | https://registry.npmjs.org/typescript-eslint/latest |

## Pick maintenance checks

Checked on 2026-12-12: repository status (archived or active), published GitHub advisories, and adoption evidence.

| Pick | Status and advisories |
|---|---|
| `pnpm` | active `pnpm/pnpm`; 38 historical advisories, patched promptly in v12; stay on the 12 line, not the `v13.0.0-alpha.0` pre-release |
| `biome` | active `biomejs/biome`; 0 published GitHub advisories; chosen over `oxfmt` because `oxfmt` is pre-1.0 |
| `oxlint` and `oxlint-tsgolint` | active `oxc-project/oxc` and `oxc-project/tsgolint`; 0 published GitHub advisories on both; `oxlint-tsgolint` runs 61 of 63 targeted typescript-eslint type-aware rules in v7.1.2000, and the `tsrs` Rust backend is picked up automatically when installed |
| `typescript` | active `microsoft/TypeScript`; 0 published GitHub advisories; the native Go port runs 8 to 12 times faster than TS 6 |
| `vitest` | active `vitest-dev/vitest`; 10 historical published advisories (5 critical, 5 moderate, 2025 to Oct 2026, before v5.1.2); picked for TypeScript projects |
| `node:test` | Node.js core, stability 2 since v20.0.0; picked for plain JavaScript projects with no Vitest setup |
| `fast-check` | active `dubzzz/fast-check`; 0 published GitHub advisories; v5 has been stable since 2026-12-16, is ESM only, needs Node.js 22.12.0 or later, and uses `property` for sync and async predicates, with `asyncProperty` kept only as a deprecated name; the npm `legacy` tag holds 4.11.1, the latest v4 release |
| `valibot` | active `open-circle/valibot`; two advisories (low and high), both fixed upstream |
| `effect` | active `Effect-TS/effect` with 2026 releases; three advisories (low, moderate, high) |
| `rolldown` | active `rolldown/rolldown`; 0 published GitHub advisories; chosen over `tsdown` and `esbuild`, both pre-1.0 |
| Node.js security | 26.15.1 (2026-12-17) fixes critical CVE-2026-143945 in `JSON.parse()` on the 26 line; 2026-12-09 patch releases for 24 and 22; read https://nodejs.org/en/blog/vulnerability before deploying an older patch |

## Sources

Language and runtime:

- https://ecma-international.org/publications-and-standards/standards/ecma-262/
- https://raw.githubusercontent.com/tc39/proposals/main/finished-proposals.md
- https://raw.githubusercontent.com/tc39/proposal-arraybuffer-base64/main/README.md
- https://raw.githubusercontent.com/tc39/proposal-change-array-by-copy/main/README.md
- https://raw.githubusercontent.com/tc39/proposal-array-grouping/main/README.md
- https://raw.githubusercontent.com/tc39/proposal-set-methods/main/README.md
- https://raw.githubusercontent.com/tc39/proposal-iterator-helpers/main/README.md
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now
- https://nodejs.org/en/blog/release/v26.0.0
- https://nodejs.org/en/blog/release/v24.0.0
- https://nodejs.org/en/blog/release/v22.0.0
- https://nodejs.org/en/blog/vulnerability
- https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability
- https://endoflife.date/api/v1/products/nodejs/
- https://raw.githubusercontent.com/nodejs/Release/main/schedule.json
- https://raw.githubusercontent.com/nodejs/Release/main/README.md
- https://raw.githubusercontent.com/nodejs/node/main/doc/changelogs/CHANGELOG_V26.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/deprecations.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/esm.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/modules.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/packages.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/globals.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/stream.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/cli.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/util.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/sqlite.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/typescript.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/test.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/assert.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/permissions.md
- https://nodejs.org/learn/getting-started/security-best-practices
- https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/worker_threads.md
- https://raw.githubusercontent.com/nodejs/node/v26.15.0/doc/api/child_process.md

TypeScript:

- https://registry.npmjs.org/typescript/latest
- https://github.com/microsoft/TypeScript/releases
- https://github.com/microsoft/TypeScript/releases/tag/v7.1.2
- https://github.com/microsoft/TypeScript/releases/tag/v7.0.2
- https://github.com/microsoft/typescript-go/releases/tag/typescript%2Fv7.0.2
- https://raw.githubusercontent.com/microsoft/typescript-go/typescript/v7.0.2/internal/tsoptions/enummaps.go
- https://raw.githubusercontent.com/microsoft/typescript-go/main/internal/execute/tsc.go
- https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/
- https://www.typescriptlang.org/tsconfig/target.html
- https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
- https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/
- https://devblogs.microsoft.com/typescript/announcing-typescript-5-9/
- https://www.typescriptlang.org/docs/handbook/type-checking-javascript-files.html
- https://www.typescriptlang.org/docs/handbook/tsconfig-json.html

Packages and tools:

- https://registry.npmjs.org/pnpm/latest
- https://github.com/pnpm/pnpm/releases/tag/v12.30.1
- https://pnpm.io/settings
- https://pnpm.io/settings/build
- https://pnpm.io/settings/dependency-resolution
- https://pnpm.io/cli/audit
- https://registry.npmjs.org/@biomejs/biome/latest
- https://github.com/biomejs/biome/releases
- https://biomejs.dev/installation/quick-start/
- https://biomejs.dev/reference/cli/
- https://biomejs.dev/linter/domains/
- https://biomejs.dev/linter/rules/no-floating-promises/javascript/
- https://registry.npmjs.org/oxlint/latest
- https://registry.npmjs.org/oxfmt/latest
- https://registry.npmjs.org/oxlint-tsgolint/latest
- https://registry.npmjs.org/typescript-eslint/latest
- https://github.com/oxc-project/oxc/releases
- https://github.com/oxc-project/tsgolint/releases
- https://raw.githubusercontent.com/oxc-project/tsgolint/v7.1.2000/README.md
- https://oxc.rs/docs/guide/usage/linter.html
- https://oxc.rs/docs/guide/usage/linter/type-aware
- https://oxc.rs/docs/guide/usage/formatter
- https://oxc.rs/blog/2026-07-22-type-aware-linting-stable
- https://registry.npmjs.org/vitest/latest
- https://github.com/vitest-dev/vitest/releases/tag/v5.1.2
- https://registry.npmjs.org/effect/latest
- https://registry.npmjs.org/valibot/latest
- https://github.com/open-circle/valibot/releases
- https://valibot.dev/guides/introduction/
- https://registry.npmjs.org/zod/latest
- https://registry.npmjs.org/arktype/latest
- https://registry.npmjs.org/fast-check/latest
- https://github.com/dubzzz/fast-check/releases/tag/v5.0.1
- https://registry.npmjs.org/rolldown/latest
- https://github.com/rolldown/rolldown/releases
- https://registry.npmjs.org/tsdown/latest
- https://registry.npmjs.org/tsup/latest
- https://registry.npmjs.org/esbuild/latest
- https://registry.npmjs.org/prettier/latest
- https://registry.npmjs.org/undici/latest
- https://oxc.rs/docs/guide/usage/linter/rules/eslint/no-console.html
- https://oxc.rs/docs/guide/usage/linter/rules/eslint/no-eval.html
- https://oxc.rs/docs/guide/usage/linter/rules/typescript/no-implied-eval.html
- https://vitest.dev/guide/cli
- https://vitest.dev/guide/testing-types
- https://fast-check.dev/docs/core-blocks/properties/

Security advisories:

- https://github.com/microsoft/TypeScript/security/advisories
- https://github.com/biomejs/biome/security/advisories
- https://github.com/oxc-project/oxc/security/advisories
- https://github.com/oxc-project/tsgolint/security/advisories
- https://github.com/vitest-dev/vitest/security/advisories
- https://github.com/Effect-TS/effect/security/advisories
- https://github.com/open-circle/valibot/security/advisories
- https://github.com/dubzzz/fast-check/security/advisories
- https://github.com/rolldown/rolldown/security/advisories
- https://github.com/pnpm/pnpm/security/advisories
