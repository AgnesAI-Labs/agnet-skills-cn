---
name: "psx-horror-style"
name_zh: "PSX 恐怖风格"
description: "PS1/PSX-era horror art direction combining low-poly affine textures, limited color depth, fog, and psychological horror staging for Blender assets."
description_zh: "面向 Blender 资产的 PS1/PSX 时代恐怖美术指导，结合低多边形仿射贴图、有限色深、雾气与心理恐怖场景调度。"
author: "https://github.com/arjun988"
version: "1.0.0"
license: MIT
category: lifestyle
category_name: "Life Services"
category_name_zh: "生活服务"
tags:
  - "psx"
  - "horror"
  - "style"
  - "lifestyle"
examples:
  - "Use psx horror style for this task"
  - "Help me apply psx horror style to my current project"
examples_zh:
  - "使用PSX 恐怖风格处理此任务"
  - "帮助我将PSX 恐怖风格应用到当前项目中"
---

# PSX Horror Style

Crunchy low-poly horror. Affine textures. Fog. Limited palette. Tension over fidelity.

## When to Use

- PS1-era horror game looks
- Puppet Combo / retro survival horror vibes
- When `horror-style` needs explicit PSX constraints

## Core Tenets

1. **Low poly, high dread** — Few tris, strong shapes
2. **Texture crunch** — Low-res, nearest filtering feel
3. **Vertex / affine warping cues** — Subtle wobble optional
4. **Fog + darkness** — Hide draw distance sins
5. **Analog grit** — VHS/CRT via compositing sparingly

## Vs Related Styles

| Skill | Role |
|-------|------|
| `horror-style` | Broad psychological horror direction |
| `lowpoly-style` | General PS1/PS2 / Lethal Company |
| `psx-horror-style` | Horror + PSX crunch specifically |

## Modeling

- 100–800 tris for many props
- Characters chunky; faces minimal
- Interiors modular, repetitive, oppressive

## Materials / Textures

- 64–256px textures common
- Limited palette; indexed feel
- Flat shading or very low smooth
- Emissive screens as narrative props

## Lighting & Camera

- Single practical lights; deep shadows
- Low camera, narrow spaces
- Fog/mist mandatory for depth
- Optional handheld noise (`camera-cinematography`)

## Compositing Extras

- Slight blur / chromatic aberration
- Posterize / crush colors carefully
- Film grain / VHS overlay subtle

## Constraints

### MUST DO
- Keep poly and texture budgets intentionally low
- Prioritize fog, sound-design-friendly spaces
- Stage sparse narrative props

### MUST NOT DO
- Modern PBR microdetail as primary look
- Bright clean global illumination

## Reference Guide

| Topic | Reference | Load When |
|-------|-----------|----------|
| Psx Horror Budgets | `references/psx-horror-budgets.md` | When needed |
| Psx Horror Palette | `references/psx-horror-palette.md` | When needed |
