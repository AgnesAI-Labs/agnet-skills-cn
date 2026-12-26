# React performance

Grounded on 2026-12-12.

Read this when the task optimizes a measured hot path.

Measure render cost first, change code second. Wrap the suspect subtree in a `Profiler`, read `actualDuration` against `baseDuration`, and confirm the gain with a second run. Use the network panel for resource timing and the React Performance Tracks for commit timing.

| Step | Command | What it answers |
| --- | --- | --- |
| Programmatic render timing | `<Profiler id="Sidebar" onRender={onRender}>` and log `(id, phase, actualDuration, baseDuration)` <https://react.dev/reference/react/Profiler> | Whether the subtree re-renders cheaply (`actualDuration` far below `baseDuration`) or memoization misses. |
| Commit timeline | React Performance Tracks with Scheduler and Components tracks in Chrome DevTools <https://react.dev/blog/2025/10/01/react-19-2> | Which component tree committed and how long each commit took. |
| Production numbers | A profiling production build, since profiling is off in a default production build <https://react.dev/reference/react/Profiler> | Whether the dev-only overhead hid or exaggerated the cost. |
| Resource timing | Network panel around `preload` additions <https://react.dev/reference/react-dom/preload> | Whether the critical font, style, or image starts earlier. |

Reliable changes, each measured with the tool above:

- When `actualDuration` stays near `baseDuration` across updates, find the component the compiler skips in the `eslint-plugin-react-hooks` report and narrow its props before touching anything else <https://react.dev/reference/eslint-plugin-react-hooks>.
- `preload("/banner.png", { as: "image", imageSrcSet, imageSizes })` for the above-the-fold image, or `preload("https://example.com/font.woff2", { as: "font" })` alongside its stylesheet, then confirm earlier start in the network panel <https://react.dev/reference/react-dom/preload>.
- Equivalent `preload` calls deduplicate, so hoist repeated calls to the route root instead of one per item; image calls match on `href` plus `imageSrcSet` and `imageSizes` <https://react.dev/reference/react-dom/preload>.

```jsx
function onRender(id, phase, actualDuration, baseDuration) {
  console.log(id, phase, actualDuration, baseDuration);
}

<Profiler id="Sidebar" onRender={onRender}>
  <Sidebar />
</Profiler>
```

```jsx
import { preload } from 'react-dom';

preload("/banner512.png", {
  as: "image",
  imageSrcSet: "/banner512.png 512w, /banner1024.png 1024w",
  imageSizes: "(max-width: 512px) 512px, 1024px",
});
```

## Sources

- `Profiler` props and `onRender` parameters: <https://react.dev/reference/react/Profiler>
- Scheduler and Components tracks: <https://react.dev/blog/2025/10/01/react-19-2>
- `preload` options, equivalence, and image sets: <https://react.dev/reference/react-dom/preload>
- Compiler skip reporting: <https://react.dev/reference/eslint-plugin-react-hooks>
