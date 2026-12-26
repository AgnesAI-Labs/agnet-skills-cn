---
name: "blender-clothing"
name_zh: "《Blender》服装变形检查"
description: "Make Blender clothing follow a character through poses and body morphs. Use for a shirt, pants or layered outfit, transfer skin weights, hide covered faces and check body clipping or poke-through."
description_zh: "让 Blender 服装在姿势变化和身体形变中跟随角色。适用于衬衫、裤子或分层服装、转移蒙皮权重、隐藏被遮住的面，以及检查身体穿模或透出。"
author: "blender-agent-skills"
version: "2.1.2"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "blender"
  - "clothing"
  - "creative"
examples:
  - "Use blender clothing for this task"
  - "Help me apply blender clothing to my current project"
examples_zh:
  - "使用Blender 服装处理此任务"
  - "帮助我将Blender 服装应用到当前项目中"
---

# Clothing and deformation checks

Start with the unposed body and check the bind, scene scale and intended layer order. A shell extracted from the body suits a fitted garment. A coat, skirt or oversized sleeve needs a different silhouette, gravity folds and room to move. For loose garments use sewn panels or draping, then retopologize the result.

## Build a fitted garment

```bash
python skills/blender-core/scripts/run_in_blender.py --blend skinned.blend --tool garment -- --body Body --group Torso --name Shirt --offset 0.008 --thickness 0.003 --morphs --save dressed.blend
```

- Select `--group` with body weights above 0.5 or use a world-height band such as `--zmin 0.45 --zmax 1.05`. All vertices of a copied face must be in the region. Use the group for sleeves or when a height band would include unrelated fingers or legs. Choose a new garment name.
- `--offset` moves the shell along surface normals. `--thickness` adds outward Solidify. At metric scale 1, use millimeters of clearance for fitted fabric and increase gradually for outer layers. Inspect armholes, shoulder seams, crotch and collar. Moving every vertex farther out can cause self-intersection in concavities.
- Body UVs carry over. Check distortion, grain direction and new material assignment. With an armature the tool transfers groups by nearest face interpolation, keeps deform weights, limits influences and normalizes. Check `armature`, `vertex_groups` and actual paired motion.
- `--drape 40` settles a pinned top band over the body using classic cloth, then applies the result. Inspect the very first frame for intersections. Use `blender-simulation` for animated cloth or different pinning.
- `--morphs` transfers body keys using Surface Deform at rest. Drive matching body and garment values together. Keeping a live Surface Deform after the Armature can double the deformation.
- `--hide-body` adds an inverted Mask modifier and `Hidden_<name>` group while preserving one boundary ring. Inspect cuff and collar gaps, and verify how the exporter handles the mask before hiding skin permanently.

## Verify in motion

Use a working copy with an appropriate animation or the stress action from `blender-character-rigging`. Match the actual rig and garment names.

```bash
python skills/blender-core/scripts/run_in_blender.py --blend stress.blend --tool garment --require-pass -- --body Body --check Shirt --frames 1,10,20,30,40,50
```

`--check` alone measures the current pose. `--frames 1-50:5` checks a range, includes the final frame and restores the original time. Inspect `failed_count`, `failures` and `worst`. A sample with zero covered vertices is inconclusive and fails. Rays sample evaluated skin normals within 0.1 local units. A closer inward hit or less than 0.0005 outward clearance is flagged. This approximation can miss large gaps, grazing intersections and edges between vertices.

| Observation | Revision |
|---|---|
| Pokes through even at rest | Inspect flipped normals and local shell offset. Correct the pattern before smoothing weights. |
| Only fails when bending | Compare deformation weights with the body on both sides of the joint. Check modifiers and bind transforms. |
| Fails only on a body shape | Check the matching garment key, value and active driver. |
| Layers slide against one another | Use a shared deformation reference. Check adjacent layers as well as skin. |

Review the worst and neighboring frames, plus the silhouette from behind. Use `blender-asset-qa` for mesh quality. For a Roblox layered accessory, preserve the official cage topology, vertex order and UVs as described in `blender-export-pipelines/references/roblox.md`.
