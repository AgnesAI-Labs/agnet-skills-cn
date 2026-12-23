---
name: diagram-maker
name_ar: "صانع المخططات"
name_zh: "图表生成"
description_ar: "أنشئ مخططات SVG/HTML أو Excalidraw للمفاهيم والهندسة والتدفقات والسبورات."
description: Create SVG/HTML or Excalidraw diagrams for concepts, architecture, flows, and whiteboards.
description_zh: "为概念、架构、流程和白板创建 SVG/HTML 或 Excalidraw 图表：教学概念用 clean-svg，软件/云/基建拓扑用 architecture-svg。需要把想法画成图时使用。"
category: creative
category_name: "Design & Creative"
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
examples:
  - "Draw the system architecture as SVG"
  - "Make an Excalidraw diagram of this flow"
examples_zh:
  - "把系统架构画成 SVG 图"
  - "用 Excalidraw 画一下这个流程"
examples_ar:
  - "ارسم هندسة النظام بصيغة SVG"
  - "أنشئ مخطط Excalidraw لهذا التدفق"
author: OpenClaw
version: 1.0.0
tags:
  - diagram
  - maker
  - creative
  - openclaw
license: MIT
---

# Diagram Maker

Create diagrams as artifacts, not prose. Choose one output mode:

- `clean-svg`: educational concepts, physical systems, processes, lifecycle, simple data flow.
- `architecture-svg`: software/cloud/infra topology, services, databases, queues, trust zones.
- `excalidraw`: editable hand-drawn whiteboard, flowchart, sequence, architecture sketch.

Routing

- User wants editable/collaborative: choose Excalidraw.
- User wants polished standalone browser output: choose SVG/HTML.
- Software architecture with infra components: choose architecture SVG.
- Science, product, process, concept map, physical object: choose clean SVG.
- Unsure: ask one short question only if output format matters; otherwise choose clean SVG.

Workflow

1. Extract nodes, groups, labels, and directed relationships.
2. Pick layout first: left-to-right, top-down, hub-spoke, swimlanes, layered stack, sequence.
3. Keep labels short. Prefer 5-9 main elements over dense diagrams.
4. Generate the file at the requested path, or `./diagram.html` / `./diagram.excalidraw`.
5. Verify syntax by opening/parsing when feasible.

SVG/HTML rules

- Single standalone `.html` file with inline CSS and inline SVG.
- No external fonts, JS, images, gradients, glows, decorative blobs, or remote assets.
- Use semantic colors, not rainbow sequences: neutral, input, process, storage, external, risk.
- Draw connectors before nodes so arrows sit behind boxes.
- Every connector path has `fill="none"` and a marker arrow when directed.
- Leave 24px text padding inside boxes; do not let text touch borders.
- Legend only when symbols/colors are not obvious.

SVG template

Use `references/svg-template.md` as the wrapper and replace `<!-- SVG -->`.

Excalidraw rules

- Save `.excalidraw` JSON with `type`, `version`, `source`, `elements`, and `appState`.
- Use bound text for shape labels. Do not use a nonstandard `label` property.
- Keep bound text immediately after its container in the elements array.
- Minimum labeled shape: 120x60. Minimum body text: 16px.
- Use roughness `1`, `fontFamily: 1`, and simple fills.

For exact Excalidraw element snippets, read `references/excalidraw-patterns.md`.
