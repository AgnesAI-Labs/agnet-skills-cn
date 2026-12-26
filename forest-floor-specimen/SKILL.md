---
name: "forest-floor-specimen"
name_zh: "林地地表标本"
description: "Model an animated 3D botanical study with fern fronds, folded pinnae, a moss cushion and grounded stones for a light editorial Journey section."
description_zh: "为轻量编辑风格的 Journey 章节建模一个动态 3D 植物学小品，包含蕨类叶片、折叠的羽片、苔藓团和落地的石块。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "forest"
  - "floor"
  - "specimen"
  - "development"
examples:
  - "Use forest floor specimen for this task"
  - "Help me apply forest floor specimen to my current project"
examples_zh:
  - "使用森林地板标本处理此任务"
  - "帮助我将森林地板标本应用到当前项目中"
---

# Forest Floor Specimen

Give the specimen a closed, irregular soil core. Sink stones partially into the surface and leave exposed soil between moss cushions. Place every stem from sampled terrain height. Model a rising rachis, grow paired pinnae along its length, then add tapered leaflets. Reduce the spread toward the tip and vary the heights and rotations of neighboring fronds.

For a pinna, triangulate a narrow folded ribbon with a raised midrib. Give the upper and lower sides a slight color difference. Duplicate repeated leaflets using instancing or merge them by material. Drive wind with local stem height or a base-to-tip weight so the base remains pinned while the tip moves. Share a coherent gust per plant and add a smaller phase difference between fronds.

Use an orthographic camera for the editorial plate. Fit both width and height including the bend at maximum wind. Leave room for registration marks and a caption. Let scroll turn the group gently so thickness and overlap are visible. If an accordion switches studies, couple the mesh change, name and accessible expanded state.

Inspect from the side and below. Check the fern silhouette at phone scale, restore a still pose under reduced motion, and wake the renderer only while the specimen is visible or its selected stage has changed.

Open [the interactive study](demo/index.html) to inspect the technique.
