# Vue update and load performance

Grounded on 2026-12-12.

Load when the task optimizes a measured hot path.

Measure before changing anything. During local work, use the Chrome DevTools Performance panel; setting `app.config.performance = true` adds Vue component init, compile, render, and patch markers to that timeline in development builds, and the Vue DevTools extension adds its own profiling view <https://vuejs.org/api/application> <https://vuejs.org/guide/best-practices/performance>. For production page loads, use PageSpeed Insights or WebPageTest and track LCP and INP <https://vuejs.org/guide/best-practices/performance>.

| Change | How to measure it |
|---|---|
| Keep props stable: compute derived flags in the parent so each child gets a prop that rarely changes, instead of passing raw ids every child must interpret <https://vuejs.org/guide/best-practices/performance> | Count child updates in the timeline while interacting; the number should drop to the affected rows only |
| Mark runtime-static subtrees with `v-once` so Vue skips them on later updates <https://vuejs.org/guide/best-practices/performance> | Re-render the page and check the skipped subtree costs nothing in the patch phase |
| Wrap large conditional subtrees or `v-for` blocks in `v-memo` with an explicit dependency array <https://vuejs.org/guide/best-practices/performance> | Toggle unrelated state and confirm the memoized block does not re-render |
| Stop returning a fresh object from `computed` on every run; compare against the old value and return it when nothing changed, so downstream effects stay quiet <https://vuejs.org/guide/best-practices/performance> | Watch the effect count on the computed in DevTools; unchanged inputs should trigger nothing |
| Hold large immutable structures in `shallowRef` or `shallowReactive` and replace the root to publish updates <https://vuejs.org/guide/best-practices/performance> | Time one render of the large list before and after; property access no longer pays per-access proxy tracking |
| Virtualize long lists with `vue-virtual-scroller`, `vue-virtual-scroll-grid`, or `vueuc/VVirtualList` instead of rendering every row <https://vuejs.org/guide/best-practices/performance> | Count DOM nodes for a 10k-row list; only the visible window should exist |
| Split routes and heavy components into async chunks and lazy-load route components; ship a build step so templates precompile and the 14kb compiler stays out of the bundle <https://vuejs.org/guide/best-practices/performance> | Compare bundle sizes and LCP before and after the split |
| Track only what a hot watcher needs with `watch` on explicit sources instead of an effect that tracks every value it reads <https://vuejs.org/guide/essentials/watchers> | Count effect runs per interaction; narrowing the sources cuts spurious re-runs |
| Leave watcher timing at the default `flush: 'pre'`; `flush: 'sync'` forces a synchronous re-run on every change and invites update cycles <https://vuejs.org/api/reactivity-core> | Timeline shows batched updates; no `Maximum recursive updates` warning, see `common-failures.md` |

## Sources

- https://vuejs.org/guide/best-practices/performance
- https://vuejs.org/api/application
- https://vuejs.org/guide/essentials/watchers
- https://vuejs.org/api/reactivity-core
