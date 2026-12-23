---
name: react-flow-node-ts
name_ar: "عقد React Flow بـ TypeScript"
name_zh: "React Flow 节点"
description_ar: "أنشئ مكونات عقد React Flow مع أنواع TypeScript، ومقابض، وتكامل Zustand. استخدمها عند بناء عقد مخصصة لقماش React Flow، أو إنشاء محرري سير عمل مرئيين، أو تنفيذ مكونات واجهة قائمة على العقد."
description: Create React Flow node components with TypeScript types, handles, and Zustand integration. Use when building custom nodes for React Flow canvas, creating visual workflow editors, or implementing node-based UI components.
description_zh: "创建带 TypeScript 类型、handles 与 Zustand 集成的 React Flow 节点组件：画布自定义节点、可视化工作流编辑器与节点式 UI。做 React Flow 节点时使用。"
category: creative
category_name: "Design & Creative"
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
examples:
  - "Build a custom node for our workflow editor"
  - "Wire the node state into Zustand"
examples_zh:
  - "给工作流编辑器做一个自定义节点"
  - "把节点状态接进 Zustand"
examples_ar:
  - "ابنِ عقدة مخصصة لمحرر سير العمل لدينا"
  - "اربط حالة العقدة بـ Zustand"
author: Microsoft
version: 1.0.0
tags:
  - react
  - flow
  - node
  - ts
  - creative
license: MIT
---

# React Flow Node

Create React Flow node components following established patterns with proper TypeScript types and store integration.

## Quick Start

Copy templates from [assets/](assets/) and replace placeholders:
- `{{NodeName}}` → PascalCase component name (e.g., `VideoNode`)
- `{{nodeType}}` → kebab-case type identifier (e.g., `video-node`)
- `{{NodeData}}` → Data interface name (e.g., `VideoNodeData`)

## Templates

- [assets/template.tsx](assets/template.tsx) - Node component
- [assets/types.template.ts](assets/types.template.ts) - TypeScript definitions

## Node Component Pattern

```tsx
export const MyNode = memo(function MyNode({
  id,
  data,
  selected,
  width,
  height,
}: MyNodeProps) {
  const updateNode = useAppStore((state) => state.updateNode);
  const canvasMode = useAppStore((state) => state.canvasMode);
  
  return (
    <>
      <NodeResizer isVisible={selected && canvasMode === 'editing'} />
      <div className="node-container">
        <Handle type="target" position={Position.Top} />
        {/* Node content */}
        <Handle type="source" position={Position.Bottom} />
      </div>
    </>
  );
});
```

## Type Definition Pattern

```typescript
export interface MyNodeData extends Record<string, unknown> {
  title: string;
  description?: string;
}

export type MyNode = Node<MyNodeData, 'my-node'>;
```

## Integration Steps

1. Add type to `src/frontend/src/types/index.ts`
2. Create component in `src/frontend/src/components/nodes/`
3. Export from `src/frontend/src/components/nodes/index.ts`
4. Add defaults in `src/frontend/src/store/app-store.ts`
5. Register in canvas `nodeTypes`
6. Add to AddBlockMenu and ConnectMenu
