# Svelte performance

Grounded on 2026-12-12.

Profile before changing code. For a deployed site use PageSpeed Insights or WebPageTest; locally use the browser devtools (Lighthouse, Network, and Performance panels in Chrome, Edge, Firefox, or Safari). Always measure the production build in `preview` mode, since `dev` behaves differently. To find which packages dominate the bundle, add `rollup-plugin-visualizer`, or build once with `build: { minify: false }` in the Vite config, inspect the output, and revert the setting before deploying.

| Change | When it pays off | How to measure it |
|---|---|---|
| Move sequential backend fetches out of universal `load` into server `load` (and combine dependent queries into one database join) | Users far from the backend or pages with chained API calls in universal `load` | Waterfall chains in the Network panel and Server-Timing / OpenTelemetry traces |
| Give every `{#each}` a stable key from the data | Lists with inserts, removals, or reorderings | DOM node churn in the Performance panel; transitions stop replaying on the wrong rows |
| Replace `{#key}` remounts with `$derived` recomputation | A key change currently destroys a subtree just to refresh computed values | Mount and unmount counts drop; the values update without the remount flash |
| Return slow non-essential data as promises from server `load`, with skeleton UI | Comments, recommendations, or secondary panels that can stream after first paint | Time to first paint in Lighthouse; the page renders before the slow promise resolves |
| Serve images through `@sveltejs/enhanced-img`, compress sources, and lazy-load below-fold video with `preload="none"` | Pages where Lighthouse flags image or media bytes as the largest cost | PageSpeed image audits and transferred bytes in the Network panel |
| Preload critical fonts with a `preload` filter in the `handle` hook and subset font files | Pages where text stays invisible while fonts load | Webfont download timing in the Network panel and layout-shift scores |
| Load conditional code with dynamic `import(...)` instead of static imports | Heavy editors, charts, or admin panels needed on only some routes | Per-route JavaScript bytes from the visualizer and the Network panel |
| Deploy the frontend in the same data center as its backend, or to the edge, over HTTP/2 or newer | Users far from the server or backends with chatty `load` chains | Round-trip latency in the Network panel; Core Web Vitals in PageSpeed Insights |
| Subscribe to a store once instead of calling `get(store)` inside hot paths | Legacy store reads inside loops or reactive paths, since `get(store)` subscribes and immediately unsubscribes on every call | Repeated subscribe/unsubscribe overhead in the Performance panel |

## Sources

- Diagnosing, assets, code size, and navigation guidance: <https://svelte.dev/docs/kit/performance>
- `#key` cost and keyed each blocks: <https://svelte.dev/docs/svelte/best-practices>
- Streaming promises from server `load`: <https://svelte.dev/docs/kit/load>
- Font preloading through the `handle` hook: <https://svelte.dev/docs/kit/hooks>
- Image optimization: <https://svelte.dev/docs/kit/images>
- `get(store)` subscribe/unsubscribe behavior: <https://svelte.dev/docs/svelte/svelte-store>
