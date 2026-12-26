# Svelte testing

Grounded on 2026-12-12.

| Tool | Exact command or setup | What it covers |
|---|---|---|
| Vitest for `.svelte.js` logic | `npm install -D vitest`, then set `resolve.conditions: ['browser']` while `VITEST` is set in `vite.config.js` | Unit tests for rune logic without a component |
| Runes inside test files | Name the file `.svelte.test.ts`; wrap effect code in `$effect.root(() => ...)` and flush with `flushSync()` | Assertions over `$state`, `$derived`, and `$effect` behavior |
| Component tests with jsdom | `npm install -D jsdom` with `test.environment: 'jsdom'` (or a per-file `// @vitest-environment jsdom` comment), then `const c = mount(Counter, { target: document.body, props: { initial: 0 } })`, click the button, call `flushSync()`, assert the result the props and the click require with `expect(document.body.querySelector('button').textContent).toBe('1')`, and end with `unmount(c)`; `mount`, `flushSync`, and `unmount` come from `svelte` | Rendered output and DOM interaction for one component |
| `@testing-library/svelte` with `@testing-library/user-event` | `render(Counter, { props: { initial: 0 } })`, `const button = screen.getByRole('button')`, `await user.click(button)`, then `expect(button.textContent).toBe('1')` | Behavior-driven component tests without asserting on markup structure |
| Storybook interaction tests | `npx sv add storybook`, then stories with a `play` function using `canvas` and `userEvent` plus `expect` from `storybook/test` | Component variations and user flows in a real browser via Vitest browser mode |
| Playwright end to end | `webServer: { command: 'npm run build && npm run preview', port: 4173 }` with specs under `tests/` | Full user journeys against the production build |

Test smells specific to this stack:

- Testing rendered markup to cover logic that lives in the component: extract the logic to a `.svelte.js` module and unit test it, keeping component tests for interaction.
- Ending a test at `mount` or `render` with no `expect`: it passes whenever the component compiles; act on the component, then assert a value worked out from its props and the action, never one copied from its output.
- Asserting exact `innerHTML` of a mounted component: the markup changes with every refactor; query by role or text instead.
- Forgetting `flushSync()` after a state change in a `mount` test: effects flush in a microtask, so assertions run before the DOM updates.
- Testing components with two-way bindings, context, or snippet props directly through `render`/`mount` options: create a small test wrapper component and interact with that instead.
- Relying on Vitest alone to catch client-importing-server leaks: SvelteKit disables server-only import detection when `process.env.TEST === 'true'`, so keep `svelte-check` and a production build in the check set.
- E2E specs against `dev` instead of `preview`: dev behavior differs, so green specs can hide production-only failures.

## Sources

- Unit, rune, component, Storybook, and Playwright setups: <https://svelte.dev/docs/svelte/testing>
- `mount`, `unmount`, and `flushSync` semantics: <https://svelte.dev/docs/svelte/svelte>
- Server-only import detection disabled under `process.env.TEST === 'true'`: <https://svelte.dev/docs/kit/server-only-modules>
- Vitest wiring through the Svelte CLI: <https://svelte.dev/docs/cli/vitest>
- Playwright wiring through the Svelte CLI: <https://svelte.dev/docs/cli/playwright>
