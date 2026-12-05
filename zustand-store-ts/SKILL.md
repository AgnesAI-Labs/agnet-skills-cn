---
name: zustand-store-ts
name_zh: "Zustand Store"
description: Create Zustand stores with TypeScript, subscribeWithSelector middleware, and proper state/action separation. Use when building React state management, creating global stores, or implementing reactive state patterns with Zustand.
description_zh: "用 TypeScript 创建 Zustand store：subscribeWithSelector 中间件与规范的状态/动作分离，面向全局状态与响应式状态模式。做 React 状态管理时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Create a typed store for our cart"
  - "Wire subscribeWithSelector into this store"
examples_zh:
  - "给购物车建一个类型化的 store"
  - "给这个 store 接上 subscribeWithSelector"
author: Microsoft
version: 1.0.0
tags:
  - zustand
  - store
  - ts
  - development
  - microsoft
source_url: "https://github.com/microsoft/skills/tree/47eb3888eb42aef074fcb617931bf6e5934e45d9/.github/plugins/azure-sdk-typescript/skills/zustand-store-ts"
license: MIT
---

# Zustand Store

Create Zustand stores following established patterns with proper TypeScript types and middleware.

## Quick Start

Copy the template from [assets/template.ts](assets/template.ts) and replace placeholders:
- `{{StoreName}}` → PascalCase store name (e.g., `Project`)
- `{{description}}` → Brief description for JSDoc

## Always Use subscribeWithSelector

```typescript
import { create } from 'zustand';
import { subscribeWithSelector } from 'zustand/middleware';

export const useMyStore = create<MyStore>()(
  subscribeWithSelector((set, get) => ({
    // state and actions
  }))
);
```

## Separate State and Actions

```typescript
export interface MyState {
  items: Item[];
  isLoading: boolean;
}

export interface MyActions {
  addItem: (item: Item) => void;
  loadItems: () => Promise<void>;
}

export type MyStore = MyState & MyActions;
```

## Use Individual Selectors

```typescript
// Good - only re-renders when `items` changes
const items = useMyStore((state) => state.items);

// Avoid - re-renders on any state change
const { items, isLoading } = useMyStore();
```

## Subscribe Outside React

```typescript
useMyStore.subscribe(
  (state) => state.selectedId,
  (selectedId) => console.log('Selected:', selectedId)
);
```

## Integration Steps

1. Create store in `src/frontend/src/store/`
2. Export from `src/frontend/src/store/index.ts`
3. Add tests in `src/frontend/src/store/*.test.ts`
