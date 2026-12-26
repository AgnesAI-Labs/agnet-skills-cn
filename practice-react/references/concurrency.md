# React concurrency

Grounded on 2026-12-12.

Read this when the task adds Transitions, async Actions, an external store, timer or subscription updates, or layout effects.

React renders concurrently: urgent updates such as typing commit at once, Transitions and deferred values render in the background and can be interrupted, and Suspense reveals fallbacks while data loads. External stores sit outside this model, so reads need a subscribed snapshot, and Effects are the only place that synchronizes with systems outside React <https://react.dev/reference/react/useTransition> <https://react.dev/reference/react/useSyncExternalStore> <https://react.dev/learn/synchronizing-with-effects>.

| Hazard | Unsafe form | Safe form and detector |
| --- | --- | --- |
| State set after `await` lands outside the Transition | `startTransition(async () => { await save(); setTab(x); })` with the setter after the await <https://react.dev/reference/react/startTransition> | Wrap post-await setters in a second `startTransition(() => setTab(x))`; track with the `isPending` flag from `useTransition` <https://react.dev/reference/react/useTransition> |
| Urgent input blocked by a slow update | Typing handler that sets a filter and recomputes a large list synchronously <https://react.dev/reference/react/startTransition> | Mark the list update as a Transition so typing interrupts it; confirm the Scheduler track shows the render at Transition priority <https://react.dev/blog/2025/10/01/react-19-2> |
| Tearing from a mutable external store | Reading `store.data` directly in render with no subscription <https://react.dev/reference/react/useSyncExternalStore> | `useSyncExternalStore(store.subscribe, store.getSnapshot, store.getServerSnapshot)` with an immutable snapshot per change; missing server snapshots throw on the server |
| `setTimeout` or subscription callback treated as a Transition | State updates scheduled from a timer or socket callback expecting Transition semantics <https://react.dev/reference/react/startTransition> | Call `startTransition` inside the callback itself, since only updates during the action call are marked |
| Layout work blocking first paint | Measuring and setting state in `useLayoutEffect` for non-layout state <https://react.dev/reference/react/useLayoutEffect> | Prefer `useEffect` and reserve `useLayoutEffect` for measuring layout before paint; confirm the tooltip positions with no flicker in manual testing <https://react.dev/reference/react/useLayoutEffect> |

```jsx
import { startTransition, useState } from 'react';

function Tabs() {
  const [tab, setTab] = useState("home");

  function selectTab(nextTab) {
    startTransition(() => {
      setTab(nextTab);
    });
  }

  return (
    <div>
      <button onClick={() => selectTab("home")}>Home</button>
      <button onClick={() => selectTab("settings")}>Settings</button>
      <p>{tab}</p>
    </div>
  );
}
```

```jsx
import { useSyncExternalStore } from 'react';

function TodosApp({ store }) {
  const todos = useSyncExternalStore(store.subscribe, store.getSnapshot);
  return <p>{todos.length} todos</p>;
}
```

## Sources

- Transition semantics, post-await rule, and timer caveat: <https://react.dev/reference/react/startTransition>
- Pending state and Action pattern: <https://react.dev/reference/react/useTransition>
- External store snapshots and server snapshots: <https://react.dev/reference/react/useSyncExternalStore>
- Effects versus events: <https://react.dev/learn/synchronizing-with-effects>
- `useLayoutEffect` paint blocking: <https://react.dev/reference/react/useLayoutEffect>
- Scheduler and Components tracks: <https://react.dev/blog/2025/10/01/react-19-2>
