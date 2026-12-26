---
name: "isometric-style"
name_zh: "等距视角风格"
description: "Isometric and strategy-game art direction for Blender including diorama framing, true-iso camera setup, readable silhouettes, and tile asset rules."
description_zh: "为 Blender 提供等距视角与策略游戏美术指导，包含微缩场景（diorama）构图、正交等距相机设置、清晰可读的轮廓与地砖资产规则。"
author: "https://github.com/arjun988"
version: "1.0.0"
license: MIT
category: lifestyle
category_name: "Life Services"
category_name_zh: "生活服务"
tags:
  - "isometric"
  - "style"
  - "lifestyle"
examples:
  - "Use isometric style for this task"
  - "Help me apply isometric style to my current project"
examples_zh:
  - "使用等距风格处理此任务"
  - "帮助我将等距风格应用到当前项目中"
---

# Isometric Style

Readable dioramas. True iso framing. Tile-aware assets.

## When to Use

- Strategy / sim / city-builder assets
- Isometric diorama renders
- Orthographic hero presentations

## Camera Setup

```
Camera type: Orthographic
Rotation: typically 54.736° / 30° patterns (true iso) OR project-specific dimetric
Scale: frame subject with padding for UI
CAM_Iso_[Shot]
```

Match project’s exact iso angles — do not invent per asset.

## Asset Rules

1. **Readable from iso angle first** — Not perspective hero camera
2. **Tile footprint** — Document cell size (e.g. 1×1, 2×2)
3. **Height clarity** — Vertical read without confusion
4. **Edge contrast** — Separate from ground plane
5. **LOD for dense maps** — Far tiles cheaper

## Modeling

- Avoid detail only visible from ground FPS view
- Strong top/side planes
- Anchor pivot to tile corner or center per kit standard

## Presentation

- Soft key + cool fill common for dioramas
- Slight AO / ground shadow for lift
- Optional `compositing` grade for portfolio

## Constraints

### MUST DO
- Lock camera angle for the set
- Document tile size and pivot rule
- Check readability at game ortho scale

### MUST NOT DO
- Detail undersides invisible in iso
- Mix perspective cameras into iso kits without reason

## Reference Guide

| Topic | Reference | Load When |
|-------|-----------|----------|
| Iso Camera | `references/iso-camera.md` | When needed |
| Tile Footprints | `references/tile-footprints.md` | When needed |
