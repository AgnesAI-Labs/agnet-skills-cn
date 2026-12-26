---
name: "practice-svelte"
name_zh: "《Svelte》开发实践"
description: "Use when writing, reviewing, or refactoring Svelte 5 or SvelteKit 3 code, including runes, load functions, form actions, adapters, and Vite config. Not for React or Vue components."
description_zh: "适用于编写、审查或重构 Svelte 5 或 SvelteKit 3 代码，包括 runes、load 函数、form actions、适配器与 Vite 配置。不适用于 React 或 Vue 组件。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "svelte"
  - "development"
examples:
  - "Use practice svelte for this task"
  - "Help me apply practice svelte to my current project"
examples_zh:
  - "使用《Svelte》开发实践处理此任务"
  - "帮助我将《Svelte》开发实践应用到当前项目中"
---

# Svelte practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Applies Svelte `5` runes mode, SvelteKit `3` APIs and project layout, and `.svelte` toolchain overrides on top of the project's TypeScript setup.

## Before you write

Language tooling (package manager, test runner, validation, and non-`.svelte` rules) follows the project's TypeScript setup. Read `package.json` for `svelte`, `@sveltejs/kit`, `vite`, and `typescript` versions, `vite.config.js` for `sveltekit(...)` options, `tsconfig.json` for `extends: "$app/tsconfig"`, `src/env.ts` and `src/params.ts` for declared variables and matchers, `hooks.server.ts` and `src/app.d.ts` for `handleError` and `App.Error`, and `eslint.config.js` with `.prettierrc` for local conventions. The project's pinned version and existing tools win over every row here; never raise a pin or migrate unless asked. On SvelteKit `2` or Svelte `4`, keep that project's forms; run `npx sv migrate sveltekit-3` or `npx sv migrate svelte-5` only when the task asks for the upgrade.

Grounded on 2026-12-22 against `svelte` `5.63.0` and `@sveltejs/kit` `3.6.0`.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter (`.svelte`) | Prettier `3` with `prettier-plugin-svelte` `4` | `biome` | Overrides TypeScript practice for `.svelte` files: plugin `4` is the only line formatting Svelte `5` syntax, while `biome` reports false positives on `.svelte` files |
| Linter (`.svelte`) | ESLint `10` with `eslint-plugin-svelte` `3` | `oxlint` and `biome` | Overrides TypeScript practice for `.svelte` files: adds Svelte and a11y rules plus type-aware checks via `typescript-eslint` on TypeScript `6`, while `biome` leaves Svelte rules off and reports false positives on `.svelte` files |
| Type checker | `svelte-check` `4.8` (via `sv check` or `svelte-check`) | `tsc --noEmit` | Overrides TypeScript practice: checks `.svelte` markup, CSS, and TypeScript in one pass |
| TypeScript pin | `typescript` `6.0.3` | `typescript` `7.1.2` | Overrides TypeScript practice: `svelte-check` `4.8` switches to its TypeScript `7` mode automatically when the project's `typescript` is `7.1+` (or with `--tsgo` beside TypeScript `6`); that mode needs `@sveltejs/ts-content-mapper`, is experimental and does not implicitly type SvelteKit route files (exports need explicit annotations from `./$types`) |
| Route errors | `error` and `fail` with `App.Error` in `src/app.d.ts` | `throw new Error` inside `load` | Kit renders the nearest `+error` boundary and types `App.Error` once |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| Implicit `let count = 0`; `export let value` | `let count = $state(0)`; `let { value = 0 } = $props()` (inline fallback values are not proxied; use `$bindable()` only for sparse two-way inputs) | Svelte `5.0` |
| `$: doubled = count * 2`, or writing derived state in `$effect` | `let doubled = $derived(count * 2)` or `$derived.by(() => ...)` for branches or locals (no side effects; returned objects and arrays are not deeply proxied) | Svelte `5.0` |
| `$:` statement blocks | `$effect(() => ...)` only for external sync (never guard with `if (browser)`; effects do not run on the server) | Svelte `5.0` |
| `$state(bigList)` for reassign-only data | `$state.raw(bigList)` (skips deep proxies; updates on reassignment only) | Svelte `5.0` |
| `<slot />`, `$$slots`, `<svelte:fragment>` | `{#snippet row(item)}` with `{@render row(x)}` and `children` prop; type with `Snippet` or `Snippet<[Item]>` from `svelte` (stateless top-level snippets can be exported from `<script module>`) | Svelte `5.0` |
| `on:click={fn}` | `onclick={fn}` | Svelte `5.0` |
| `<svelte:component this={C} />` | `<C />` | Svelte `5.0` |
| `<svelte:self />` | Import the component file and render `<Self />` | Svelte `5.0` |
| `class:active={on}` | `class={{ active: on }}` or `class={[...]}` | Svelte `5.16`; directive deprecated in `5.62` |
| `use:action` for DOM sync | `{@attach}` (with types and helpers in `svelte/attachments`) | Svelte `5.29`; actions deprecated in `5.62` |
| `compilerOptions.experimental.async` or `experimental.remoteFunctions` enabled for new code | Keep both off for new code (`async` defaults on only in Svelte `6`); where already enabled, use `<svelte:boundary>` (`pending`, `failed`, `onerror`) and `$effect.pending()`, and keep `await` out of bindings, transitions, animations, and attachments (compile error) | Svelte `5.36` / SvelteKit `3.0` |
| `setContext` with string keys | `createContext<T>()` returning `[get, set, has]` | Svelte `5.40` (`has` in `5.57`) |
| `{@const total = ...}` | `{const total = ...}` declaration tag | Svelte `5.56` |
| `{@debug value}` | `$inspect(value)` or `$inspect.trace()` | Svelte `5.60` |
| Invalid modifiers on `transition:`, `in:`, or `out:` | Valid transition modifiers only (compile error otherwise) | Svelte `5.60` |
| `kit` options in `svelte.config.js`; generated `$lib` alias | Pass options to `sveltekit({ adapter: adapter() })` in `vite.config.js` (top-level `csrf.trustedOrigins`, `paths.origin`, `tracing: { server: true }` with `src/instrumentation.server.js`; Vercel `edge` runtime is removed); import `#lib/format.js` with an explicit extension under `package.json` `imports` | SvelteKit `3.0` |
| `$app/stores` (`$page`), `base`, `assets`, `resolveRoute` | Read `page.url.pathname` from `$app/state` during render only (never inside `load`); build asset paths with `asset('logo.svg')` (no leading slash) and route IDs with `resolve('/blog/[slug]', { slug })` (only route IDs keep a leading slash; pathnames drop it) | SvelteKit `3.0` |
| `$env/*` modules | Declare in `src/env.ts` with `defineEnvVars` from `@sveltejs/kit/env`; import `$app/env/private` or `$app/env/public` | SvelteKit `3.0` |
| `error(404, { message: '...' })` | `error(404, 'Not found', { code })` (string message second, extra data third); `handleError` now receives every error | SvelteKit `3.0` |
| `invalidateAll()`, `pushState()`, `replaceState()` | `refreshAll()`; `goto(path, { shallow: true, state })` | SvelteKit `3.0` |
| `json()` and `text()` in `+server.js` | `Response.json(data)` | SvelteKit `3.0` |
| Matcher files under `src/params/`; server-only marker limited to `src/lib/server` | Register matchers in `src/params.ts` with `defineParams` from `@sveltejs/kit/params`; any `server` directory outside `src/routes` and `static` (or `server` filename segment) is server-only | SvelteKit `3.0` |

- State and typing helpers: pass `$state.snapshot(value)` to `structuredClone` or external APIs that cannot read a proxy; use `$state.eager(value)` only for immediate feedback to a user action; use `$state` class fields instead of stores; use `createSubscriber` to observe external state; type page and layout props with `PageProps` and `LayoutProps` from `./$types`.
- Config files: `tsconfig.json` extends `$app/tsconfig` (keep `isolatedModules` and `verbatimModuleSyntax` on, with explicit `include` and `exclude`); service workers use `src/service-worker/tsconfig.json` extending `$app/tsconfig/service-worker`. Flat `eslint.config.js` needs `extraFileExtensions: ['.svelte']` and `projectService: true` for `.svelte` files (`npx sv add eslint prettier vitest playwright` wires configs).
- Minimum floors and packaging: `@sveltejs/kit` `3.6.0` requires Node `>= 22.17`, TypeScript `6` or `7.1+` (not `7.0`), Vite `>= 8.0.12`, Svelte `>= 5.57.1`, and `@sveltejs/vite-plugin-svelte` `7`. `@sveltejs/package` `4.0.1` runs on Node `^24.22.0 || >= 26.9.0`, brings its own TypeScript `7.1`, writes runtime files to `dist/src` and declarations to `dist/types` (update `package.json` entry points, and use the `svelte` export condition), and no longer runs preprocessors or reads `files.lib` or `alias`.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the `package.json` scripts first. Run them only with the user's consent or in a credential-free sandbox: a script runs with your process access, and `timeout` bounds only duration.

Run the project's own scripts first (and its language test command), each under a timeout. Without project scripts, run the `.svelte` checks directly:

```sh
timeout 120 pnpm exec prettier --check .
timeout 120 pnpm exec eslint .
timeout 180 pnpm exec svelte-check --tsconfig ./tsconfig.json
```

Pass `--fail-on-warnings` to `svelte-check` when warnings must fail the check, or `--diagnostic-sources js,svelte,css` and `--output machine` for CI output.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds async tasks, shared state, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | refreshing a tool version or checking where a fact came from |
