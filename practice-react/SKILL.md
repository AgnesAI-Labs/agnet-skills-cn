---
name: "practice-react"
name_zh: "《React》开发实践"
description: "Use when writing, reviewing, or refactoring React 19 components, hooks, effects, Actions, transitions, or refs, or when upgrading code that still uses forwardRef, Context.Provider, ReactDOM.render, or manual memoization. Not for Next.js routing, caching, or server functions, which practice-nextjs owns."
description_zh: "适用于编写、审查或重构 React 19 组件、hooks、effects、Actions、transitions 或 refs，或升级仍使用 forwardRef、Context.Provider、ReactDOM.render 或手写 memo 化的代码。不适用于 Next.js 路由、缓存或服务端函数（由 practice-nextjs 负责）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "react"
  - "development"
examples:
  - "Use practice react for this task"
  - "Help me apply practice react to my current project"
examples_zh:
  - "使用《React》开发实践处理此任务"
  - "帮助我将《React》开发实践应用到当前项目中"
---

# React practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes how you write React 19: the compiler owns memoization, `ref` is a prop, context is a component, and effects synchronize only with systems outside React.

## Before you write

Read `package.json`, the lockfile, and the Vite or framework config before the first edit. The project's pinned React version wins. Language tooling (TypeScript, formatter, test runner) follows the project's language setup; see practice-typescript.

Grounded on 2026-12-22 against React 19.3.1 and React Compiler 1.0.0.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Client-only app build | Vite 8 with `@vitejs/plugin-react` 6 | Create React App | CRA is deprecated for new apps (React blog, 2025-02-14); the React docs point from-scratch client-only apps at Vite. |
| Memoization | React Compiler 1.0 | manual `useMemo`, `useCallback`, `memo` | It memoizes from data flow, including values after an early return. |
| Lint for React hooks | ESLint 10 with `eslint-plugin-react-hooks` 7.1 | `oxlint` for the react-hooks rules | Oxlint does not yet cover all 17 rules in the ESLint plugin's recommended preset: its docs mark `config` and `gating` not implemented. Oxc issue 29823 closed 2026-12-07; Oxlint 1.98.0 (2026-12-14) is the first release with its fixes, Oxc PRs 29832 and 30954. Oxlint's `rules-of-hooks` is also in the Pedantic category, so it is off under a default correctness setup. Keep ESLint until oxlint covers all 17 rules. Next.js apps follow this pick (practice-nextjs). |
| Routing | React Router 8 framework mode | a hand-rolled route switch, TanStack Router | Adds type-safe `href`, typed route modules, loaders, and actions. Requires Node >=22.22 and React >=19.2.7; `@react-router/dev` takes Vite ^7 or ^8; ESM only. Scaffold with `npx create-react-router@latest`. |
| Server state | `@tanstack/react-query` 5 | `useEffect` plus `fetch` | Caches by `queryKey` and invalidates after a mutation. |
| Error boundary outside Next | `react-error-boundary` 6 | class boundary boilerplate | Gives `fallback`, `fallbackRender`, `resetErrorBoundary`, and `useErrorBoundary`. In a Next.js app use `catchError` (practice-nextjs). |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `forwardRef(function Input(props, ref) ...)` | `function Input({ ref, ...props })` | 19.0 |
| `<ThemeContext.Provider value={theme}>` | `<ThemeContext value={theme}>` | 19.0 |
| `<input ref="name" />` string ref | `<input ref={(node) => { nameRef.current = node; }} />` | 19.0 |
| `element.ref` | `element.props.ref` | 19.0 |
| Ref callback returns a value other than a cleanup function | Return only a cleanup function; any other return is a TypeScript error | 19.0 types |
| `ReactDOM.findDOMNode(this)` | A DOM ref | 19.0 |
| `Heading.propTypes = {...}` | A typed props interface | 19.0 |
| `Heading.defaultProps = {...}` | A default parameter | 19.0 |
| `useContext` after an early return | `use(ThemeContext)`, which can be called after a return | 19.0 |
| `useRef()` | `useRef(null)`; every ref is mutable in 19 types | 19.0 types |
| `MutableRefObject<T>` | `RefObject<T>`; `MutableRefObject` is deprecated | 19.0 types |
| `useReducer<React.Reducer<State, Action>>(reducer)` | `useReducer(reducer)` with typed parameters | 19.0 types |
| Global `JSX` namespace augmentation | `declare module 'react' { namespace JSX { ... } }`; JSX types live on `React.JSX` | 19.0 types |
| Wrapper `div` added only to hold a ref | `<Fragment ref={ref}>`; its instance has `focus`, `blur`, `addEventListener`, `observeUsing`, and `scrollIntoView` | 19.3 |
| Omit a dependency to silence the linter | `useEffectEvent` for a callback an effect fires that reads latest props or state; declare it beside its effect; never list it as a dependency | 19.2 |
| `isVisible && <Page />` when state must survive | `<Activity mode={isVisible ? 'visible' : 'hidden'}>`; hidden mode unmounts effects and defers updates | 19.2 |
| `typeof window !== 'undefined'` or a `mounted` flag | `use(browser())` from `react-dom`; it suspends only on the server | 19.3 |
| Hand-written pending and error state for a mutation | `<form action={submit}>`, `useActionState`, `useOptimistic` | 19.0 |
| `useFormState` from `react-dom` | `useActionState` from `react` | 19.0 |
| Setting state synchronously in an effect | Set it in the handler or derive it in render; the `set-state-in-effect` lint reports the old form | Compiler lint, undated |
| Manual `useMemo` on every value | React Compiler; keep existing manual memo unless tested, since removing it can change compiled output | Compiler 1.0, 2025-10-07 |
| `babel` inline option on `@vitejs/plugin-react` | `babel({ presets: [reactCompilerPreset()] })`, where `babel` comes from `@rolldown/plugin-babel` and `reactCompilerPreset` from `@vitejs/plugin-react`; the compiler runs first in the Babel pipeline (unconfirmed on 2026-12-12); `react({ compiler: true })` uses an experimental Oxc transform | plugin-react 6 |
| Assuming the compiler stops the whole app at a skipped component | The compiler skips only the components and hooks it cannot analyze and keeps compiling the rest; `eslint-plugin-react-hooks` reports the skips without the compiler installed | Compiler 1.0 |
| `<ViewTransition>` around an update made outside a transition | Update inside `startTransition`; updates outside a transition are urgent and do not animate | undated |
| One animation for opposite navigation directions | `addTransitionType('next')` inside the transition chooses an animation by cause | undated |
| A promise created inside render and passed to `use` | A promise from a cache, a framework, or a Suspense-aware library; a promise created in render warns | undated |
| Assuming a Suspense fallback waits for suspended siblings | React 19 commits the fallback at once, then pre-warms the suspended siblings | 19.0 |
| `ReactDOM.render(<App />, root)` | `createRoot(root).render(<App />)` | 19.0 |
| `ReactDOM.hydrate(<App />, root)` | `hydrateRoot(root, <App />)` | 19.0 |
| `ReactDOM.unmountComponentAtNode(root)` | `root.unmount()` | 19.0 |
| UMD build loaded from a script tag | An ESM import from a CDN | 19.0 |
| `react-test-renderer` or shallow rendering | `@testing-library/react` rendering the real tree | 19.0 |
| `act` from `react-dom/test-utils` | `act` from `react` | 19.0 |
| `fireEvent` for typing and clicks | `userEvent.setup()` then `await user.click(...)`; every `user-event` 14 call is awaited | undated |
| `import '@testing-library/jest-dom'` in a Vitest setup | `import '@testing-library/jest-dom/vitest'` in a `setupFiles` entry | jest-dom 8.0 with Vitest 5 |
| Component tests in the default Vitest environment | Set `test.environment: 'jsdom'`; Vitest defaults to `node` | Vitest config default (undated) |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the `package.json` scripts first. Run them only with the user's consent or in a credential-free sandbox: a script runs with your process access, and `timeout` bounds only duration.

Run the project scripts when they exist. Run the type check and unit tests from practice-typescript. Run these under a timeout:

```sh
timeout 120 pnpm exec eslint .
timeout 300 pnpm exec vite build
```

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds Transitions, async Actions, an external store, timer or subscription updates, or layout effects |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | refreshing this skill or checking where a fact came from |
