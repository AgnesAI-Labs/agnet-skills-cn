---
name: "practice-typescript"
name_zh: "《TypeScript》开发实践"
description: "Use when writing, reviewing, or refactoring TypeScript, JavaScript, or Node.js code, tightening strict flags and narrow types, checking JSDoc, or repairing tsc errors and broken inference. Not for frontend framework component files, which the framework skill owns."
description_zh: "适用于编写、审查或重构 TypeScript、JavaScript 或 Node.js 代码，收紧严格选项与窄类型、检查 JSDoc，或修复 tsc 报错与推断失效。不适用于前端框架组件文件（由对应框架技能负责）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "typescript"
  - "development"
examples:
  - "Use practice typescript for this task"
  - "Help me apply practice typescript to my current project"
examples_zh:
  - "使用《TypeScript》开发实践处理此任务"
  - "帮助我将《TypeScript》开发实践应用到当前项目中"
---

# TypeScript practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes what an agent writes for TypeScript and plain JavaScript on Node.js 26: the TypeScript 6 and 7 defaults and removals, the native compiler, and the Node.js 26 and ES2026 APIs.

## Before you write

Read the project's pins and config first: `package.json` (`engines`, `packageManager`, `type`, `exports`, `scripts`), the lockfile, `tsconfig.json` or `jsconfig.json`, `biome.json`, the oxlint config (`.oxlintrc.json` or `oxlint.config.ts`), and `vitest.config.ts` when present. The project's pinned versions and existing tools win. Never raise a pin unasked, never migrate a project to a pick unless asked, and never emit syntax newer than the project's compiler accepts. TypeScript ships no LTS line, so current stable is the maintained target for new work.

Grounded on 2026-12-22 against TypeScript 7.1.2 and Node.js 26.15.1.

For a new plain JavaScript project that type-checks with `checkJs`, start from this `tsconfig.json`:

```json
{
  "compilerOptions": {
    "allowJs": true,
    "checkJs": true,
    "noEmit": true,
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitReturns": true,
    "module": "nodenext",
    "moduleResolution": "nodenext",
    "target": "esnext",
    "types": ["node"]
  },
  "include": ["src", "test"]
}
```

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| `biome`, pinned exact with `-E` | `prettier` | one native formatter and checker with no plugin tree; `oxfmt` is still 0.x |
| `oxlint` with `oxlint-tsgolint` | `typescript-eslint` | type-aware rules run on the TS 7 program and run 12 to 18 times faster than ESLint on large repos; `typescript-eslint` 8.77.0 peers stop below TS 7; in a React project keep ESLint for the react-hooks rules (`eslint-plugin-react-hooks`), because `oxlint` covers 14 of the 17 rules in that plugin's recommended preset |
| `vitest` | `jest` | one runner covers unit tests and `expect-type` compile-time tests in a TypeScript project |
| `node:test` with `node:assert/strict` | `vitest`, `jest`, `mocha` | in a JavaScript project with no Vitest setup: built in, one child process per test file, no extra dependency |
| `fast-check` | hand-written edge cases | randomized properties from declared arbitraries find the input a fixed example misses |
| `pnpm` | `npm` | fast, disk-efficient installs with a committed lockfile |
| `effect` | `throw` for expected failures | the typed error channel puts failure in the signature, so an unhandled path fails compilation |
| `valibot` | `zod` | modular schemas with Standard Schema output; parse untrusted input at the boundary and never re-export the raw parsed shape |
| JSDoc result objects with an `ok` flag, `throw` only for faults | untyped `throw` for expected failures in plain JavaScript | `checkJs` makes callers narrow the flag; wrap a fault with `{ cause }` |
| built-in `Temporal` | `Date`, `moment`, `date-fns` | immutable and timezone-explicit; on by default in Node.js 26 |
| `rolldown` 1.5.1 | `webpack`, `rollup` | Rollup-compatible Rust bundler for new bundles; `tsdown` and `esbuild` are pre-1.0, and a project's own builder wins; skip bundling for pure Node.js |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `strict` left out or `false` | `strict` is `true` by default; still set it explicitly | 6.0 |
| `module` inferred as commonjs-era | `esnext` by default; set `nodenext` for Node code | 6.0 |
| `target` pinned to an older ES | default floats with the year: `es2025` in 6.0 and 7.0, `es2026` in 7.1 | 6.0 |
| `noUncheckedSideEffectImports` off | on by default; a bare side-effect import must resolve | 6.0 |
| `libReplacement` true | `false` by default | 6.0 |
| `rootDir` inferred from the common source root | `./` by default; set `"rootDir": "./src"` or emit nests under `dist/src` | 6.0 |
| `types` lists every `node_modules/@types` package | `[]` by default; list `"types": ["node"]` or `process` and `fs` go missing | 6.0 |
| `stableTypeOrdering` flag | always on, flag removed | 7.0 |
| `"target": "es5"` | `"target": "es2015"` or newer; a bundler covers legacy output | deprecated 6.0, removed 7.0 |
| `"downlevelIteration": true` | delete the flag | 7.0 |
| `"moduleResolution": "node10"` | `"nodenext"` for Node, `"bundler"` for bundled code | 7.0 |
| `"moduleResolution": "classic"` | `"bundler"` or `"nodenext"` | 7.0 |
| `"module": "amd"`, `"umd"`, `"systemjs"`, `"none"` | `"esnext"` or `"preserve"` | 7.0 |
| `"baseUrl": "./src"` | prefix inside `paths`, as in `"@app/*": ["./src/app/*"]` | 7.0 |
| `"esModuleInterop": false` | delete the flag; interop stays on | 7.0 |
| `"alwaysStrict": false` | rename the reserved identifiers; strict stays on | 7.0 |
| `module Foo { }` | `namespace Foo { }`; ambient `declare module "x"` stays valid | 7.0 |
| `import x from "./y.json" asserts { type: "json" }` | `with { type: "json" }` | deprecated 6.0, removed 7.0 |
| `/// <reference no-default-lib="true"/>` | `"noLib"` or `"libReplacement"` | 6.0 |
| `"outFile"` | an external bundler | 6.0 |
| `tsc foo.ts` beside `tsconfig.json` (`TS5112`) | bare `tsc`, or `tsc --ignoreConfig foo.ts` | 6.0 |
| `"ignoreDeprecations": "6.0"` | short bridge on 6.0 only; TS 7 accepts no such flag | 7.0 |
| `"target": "es2025"` in code that uses ES2026 APIs | `"target": "es2026"` on TypeScript 7.1 or later for the ES2026 APIs; `"target": "esnext"` on 7.0, or when the code also uses `Temporal` or `using` | 7.1 |
| `import * as ns` where side effects must wait for first use | `import defer * as ns from "./m.js"`; needs `"module"` of `preserve` or `esnext`, namespace imports only | 5.9 |
| long relative imports such as `../../utils.js` | `"imports": { "#/*": "./dist/*" }` and `import "#/utils.js"`; needs `nodenext` or `bundler` | 6.0 |
| `"lib": ["dom", "dom.iterable"]` | `"lib": ["dom"]`; DOM iteration moved into `lib.dom.d.ts` | 6.0 |
| `esnext` lib missing for `RegExp.escape`, `Temporal`, `Promise.try`, iterator helpers, `getOrInsert` | the `esnext` lib includes them | 6.0 |
| counting UTF-16 units in type-level template code | template literal inference splits by code point: `HeadTail<"\u{1F600}abc">` gives `["\u{1F600}", "abc"]` | 7.0 |
| reordering arguments to steer inference around a method that never uses `this` | no longer needed; such a method is not contextually sensitive | 6.0 |
| `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, `moduleDetection` left unset | set them: index reads include `undefined`, `{ a?: string }` rejects an explicit `undefined`, and `"moduleDetection": "force"` makes every file a module | `tsc --init` template, 5.9 |
| `verbatimModuleSyntax` left off with `isolatedModules` | set both: type-only imports must use `import type` | `tsc --init` template, 5.9 |
| `noImplicitReturns`, `noImplicitOverride`, `noFallthroughCasesInSwitch`, `noPropertyAccessFromIndexSignature` left unset | set them; each turns one silent slip into an error | `tsc --init` template, 5.9 |
| a value used as a type in JSDoc | `typeof value` | 7.0 |
| `@enum` in JavaScript | `@typedef` over `(typeof X)[keyof typeof X]` | 7.0 |
| closure-style function syntax in JSDoc | arrow or function type shorthands | 7.0 |
| postfix `!` in JavaScript files | plain `T`; the operator is gone | 7.0 |
| aliasing `this` or reassigning `prototype` for analysis | no special treatment; write the class or function form | 7.0 |
| `typescript` alone for everything, including editor plugins that need TS 6 | `typescript@npm:@typescript/typescript6` for `tsc6`, with `@typescript/native` aliased to TS 7 | 7.0 |
| running Vue, Svelte, Astro, MDX, or Angular template checkers on TS 7 | run them on TS 6 unless the checker documents TS 7.1 support; TS 7.0 has no programmatic API, and 7.1 adds a new API plus content mappers (`tsc --runExternalCode`), but `svelte-check` marks its 7.1 mode experimental and `vue-tsc` 3.4 still needs TS 5 or 6 | 7.0 and 7.1 |
| `err instanceof Error` | `Error.isError(err)` | Node.js 24.0.0 and ES2026 |
| `AbortController` or GC used to close a server, stream, child process, `fs.Dir`, or `node:sqlite` `Database` | `using` or `await using` | default in Node.js 24.0.0; `DEP0200` (`fs.Dir` GC close) at 24.9.0; `DEP0209` (`AbortSignal` disposal) at 26.8.2 |
| `new Date()` with manual UTC or offset math | `Temporal.Now.zonedDateTimeISO('UTC')`, `Temporal.PlainDate`, `Temporal.ZonedDateTime` | Node.js 26.0.0 |
| `if (!m.has(k)) m.set(k, v); return m.get(k)` | `m.getOrInsert(k, v)` or `m.getOrInsertComputed(k, fn)` | ES2026 and Node.js 26.0.0 |
| spreading iterables into a merged array | `Iterator.concat(a, b, c)` | ES2026 and Node.js 26.0.0 |
| `Buffer.from(s, 'base64')` in portable code | `Uint8Array.fromBase64(s)`, `bytes.toBase64()`, `Uint8Array.fromHex(s)`, `bytes.toHex()` | ES2026 |
| `reduce((a, b) => a + b, 0)` over floats | `Math.sumPrecise(values)` | ES2026 |
| manual loop that collects an async iterable | `await Array.fromAsync(asyncIterable, mapFn)` | ES2026 |
| `Duplex.toWeb(d, { type: 'bytes' })` | `Duplex.toWeb(d, { readableType: 'bytes' })` | DEP0201, Node.js 26.0.0 |
| `module.register()` (off-thread hooks) | `module.registerHooks()` (synchronous, in-thread) | DEP0205, Node.js 26.0.0 |
| `DatabaseSync` and `StatementSync` from `node:sqlite` | `Database` and `Statement` | DEP0210 and DEP0211, Node.js 26.11.0 |
| calling `digest()` twice on one `Hmac` | digest once; the instance is single-use | DEP0206, Node.js 26.2.0 |
| `node --experimental-transform-types` | default type stripping for erasable syntax; `--no-strip-types` disables it | transform flag removed in 26.0.0; stripping stable in 24.12.0 and 25.2.0 |
| extensionless CommonJS fallback in `"type": "module"` packages | explicit file extensions | removed in Node.js 26.0.0 |
| `.npmrc` for dependency resolution, catalogs, and lifecycle-script policy | `pnpm-workspace.yaml` for `minimumReleaseAge`, `allowBuilds`, and catalogs; `.npmrc` keeps auth, registry, TLS, and proxy | pnpm 12 |
| `workspaces` in `package.json` | the `packages` list in `pnpm-workspace.yaml` | pnpm 12 |
| `engines.node` unset or on an old line | `">=26.15.1 <27"` for new Node.js 26 projects | Node.js 26 LTS, 2026-10-28 |
| Node.js 26, 24, or 22 patch older than 26.15.1, 24.24.0, or 22.24.0 | 26.15.1 or later on the 26 line, which fixes the critical `JSON.parse()` memory corruption CVE-2026-143945 (`try`/`catch` does not help; 24 and 22 are not affected); 24.24.0 and 22.24.0 are the 2026-12-09 security releases, which fix `http2`, `tls`, `crypto`, `fs`, `net`, and `permission` CVEs | 2026-12-17 for 26, 2026-12-09 for 24 and 22 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the `package.json` scripts first. Run them only with the user's consent or in a credential-free sandbox: a script runs with your process access, and `timeout` bounds only duration.

Prefer the project scripts when they exist. Otherwise run each gate under `timeout`:

```bash
timeout 60 pnpm exec biome check <changed files>
timeout 300 pnpm exec oxlint --type-aware
timeout 300 pnpm exec tsc --noEmit
timeout 600 pnpm exec vitest run
```

For a JavaScript project with `jsconfig.json`, run `timeout 300 pnpm exec tsc -p jsconfig.json --noEmit`. For a `node:test` suite, run `timeout 120 node --test --test-forbid-only`; the flag (added in Node.js 26.14.0) fails the run when a committed `test.only()` would skip the rest of the suite.

- `oxlint --type-aware --type-check` reports TypeScript diagnostics only for files oxlint does not ignore, so `tsc --noEmit` stays the whole-project check.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/type-repair.md` | the task repairs one concrete `tsc` error or broken inference chain |
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | refreshing this skill or checking where a fact came from |
