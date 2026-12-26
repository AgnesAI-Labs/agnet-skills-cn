---
name: "archviz"
name_zh: "建筑可视化"
description: "Architectural visualization in Blender for interiors/exteriors with real-world scale, camera composition, PBR materials, and still/animation delivery via MCP."
description_zh: "在 Blender 中进行室内/室外建筑可视化，包含真实世界尺度、镜头构图、PBR 材质，以及静帧/动画交付，经由 MCP 操作。"
author: "https://github.com/arjun988"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "archviz"
  - "development"
examples:
  - "Use archviz for this task"
  - "Help me apply archviz to my current project"
examples_zh:
  - "使用Archviz处理此任务"
  - "帮助我将Archviz应用到当前项目中"
---

# Archviz

Real-world scale architecture. Clean cameras. Believable materials. Delivery stills.

## When to Use

- Interior/exterior architectural presentations
- Real-estate style stills and simple walkthroughs
- Material/lighting lookdev for spaces

## Workflow

```
CAD/scale check → Greybox → Final modeling → Materials
  → Cameras → Lighting (HDRI + practicals) → Render → Comp
```

## Scale & Modeling

- Millimeter–meter accuracy where specs exist
- Straight verticals; controlled bevels on visible edges
- Separate glass, frames, furniture collections

## Cameras

- Verticals corrected (shift) for exteriors when needed
- 24–35mm interiors common; avoid extreme wide unless intentional
- Use `camera-cinematography`

## Lighting

- HDRI for exteriors / window light
- Practical lamps as mesh lights
- Soft GI; avoid game-style single harsh key unless styled

## Delivery

- High-res stills; optional depth/mist for comp
- `compositing` for exposure polish
- Keep layered EXR for revisions

## Constraints

### MUST DO
- Verify real-world scale early
- Lock cameras before heavy grade
- Keep glass/IOR plausible

### MUST NOT DO
- Game lowpoly shortcuts on hero archviz plates
- Over-saturate materials

## Reference Guide

| Topic | Reference | Load When |
|-------|-----------|----------|
| Archviz Camera | `references/archviz-camera.md` | When needed |
| Archviz Lighting | `references/archviz-lighting.md` | When needed |
