---
name: "scroll-mesh-survey"
name_zh: "滚动网格测绘"
description: "Scrub a narrow topology scan across a visible 3D object and its companion editorial figures. Use when a scroll gesture should disclose surface structure in both directions."
description_zh: "在可见的 3D 物体及其配套编辑图示上回放一条窄幅拓扑扫描。适用于希望通过滚动手势在正反两个方向都揭示表面结构时。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "scroll"
  - "mesh"
  - "survey"
  - "development"
examples:
  - "Use scroll mesh survey for this task"
  - "Help me apply scroll mesh survey to my current project"
examples_zh:
  - "使用滚动网格调查处理此任务"
  - "帮助我将滚动网格调查应用到当前项目中"
---

# Scroll Mesh Survey

Keep a legible solid silhouette at rest. Put a line mesh made from the same geometry under the same transformed parent as the shaded surface. For an already-visible object, alpha-blend just the lines at the wavefront. Reuse the geometry across passes and share any deformation uniforms so swaying tips stay registered.

Drive the front with section position. A practical progress value is `clamp((viewportHeight - sectionTop) / (viewportHeight + sectionHeight), 0, 1)`. Work in one coordinate system for both meshes. Project the vertex onto a normalized scan axis, then compare its coordinate with a front interpolated between the measured extremes. A radial version compares distance to an off-center origin. Use a soft band around that distance and let the line intensity settle after scrolling stops.

For an image-only companion figure, reveal the registered contour drawing through the same moving band. For editable prices and text, keep the original text node accessible and place any outline copy in an aria-hidden overlay. Reserve the bright response for the edges of the object.

Test by scrolling halfway, reversing, dwelling, and resizing. The outline should retrace the same surface without a flash, an opaque wipe, or rays crossing empty space. Reduced motion leaves the complete solid visible.

Open [the interactive study](demo/index.html) to inspect the technique.
