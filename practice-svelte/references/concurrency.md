# Svelte concurrency

Grounded on 2026-12-12.

Svelte 5 reactivity is a single-threaded signal graph: `$state` holds values, `$derived` recomputes lazily, and `$effect` reruns when its tracked dependencies change. Effects flush in a microtask after DOM updates, batched so one state change causes one run. SvelteKit runs every route's `load` functions concurrently, then renders; there are no threads or locks in this model, only ordering, tracking, and cancellation hazards.

| Unsafe form | Safe form | Detector |
|---|---|---|
| Awaiting slow calls one after another in deriveds, so the second waits for the first | Create the promises first, then await them, so independent work overlaps | The dev warning `await_waterfall` names the derived that waited unnecessarily |
| Reading state inside a helper that awaits, hiding the read from tracking | Pass the values into the helper as arguments instead of closing over them | The dev warning `await_reactivity_loss` names the state that lost tracking |
| Returning a bare `Promise.reject()` or a failing fetch from a server `load` | Attach a noop `catch` to promises that may reject before render starts; `load` `fetch` is handled by SvelteKit | An unhandled rejection crashes the server instead of streaming an error to the boundary |
| Calling `await parent()` before starting independent work in `load` | Start the independent fetch first, then await the parent, so the two overlap | Slow navigation waterfall visible in the network tab; the `load` docs call out this ordering |
| Calling `refreshAll()` on every keystroke to update one value | Depend on a narrow URL with `depends(url)` and rerun it with `invalidate(url)` | Every active `load` rerunning on each keystroke, visible as repeated requests in the network tab |
| Reading `getAbortSignal()` after an `await` inside an effect | Create the abort signal first, before any await, so it binds to the reaction | `get_abort_signal_after_await` fails the reaction instead of cancelling it |
| Measuring DOM layout in a plain `$effect` that runs after the update already applied | Read pre-update layout in `$effect.pre` and post-update work after `await tick()` | Stale measurements drive the next render; scroll and focus logic lands in the wrong place |
| Passing an `async` callback to `onMount` and returning a cleanup function | Keep the `onMount` callback synchronous and invoke async work inside it so the teardown function is returned directly | Teardown never runs on unmount because an `async` function returns a `Promise` instead of the cleanup function |
| Reading `params` or `url` inside a nested streamed promise after server `load` returns | Read `params` and `url` in the main body of `load` before returning the promise | Dev warning reports untracked dependency access; the `load` function fails to rerun when the param changes |

## Sources

- Waterfall and reactivity-loss warnings: <https://svelte.dev/docs/svelte/runtime-warnings>
- Streaming promise rejection handling, `await parent()` ordering, dependency tracking, `invalidate`, `depends`, and `refreshAll` semantics: <https://svelte.dev/docs/kit/load>
- Abort-signal errors: <https://svelte.dev/docs/svelte/runtime-errors>
- Dependency tracing with `$inspect.trace`: <https://svelte.dev/docs/svelte/$inspect>
- Lifecycle ordering with `$effect.pre` and `tick()`: <https://svelte.dev/docs/svelte/lifecycle-hooks>
