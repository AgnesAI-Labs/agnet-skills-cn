---
name: "design-motion-for-shot-transitions"
name_zh: "镜头转场动态设计"
description: "Design motion graphics and shot transitions driven by a prop, reflection, silhouette or gesture. Use for match cuts, directional blur and chromatic aberration in an edited film."
description_zh: "设计由道具、反光、剪影或手势驱动的动态图形和镜头转场。适用于剪辑影片中的匹配剪辑、方向模糊和色差效果。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "design"
  - "motion"
  - "for"
  - "shot"
  - "transitions"
  - "creative"
examples:
  - "Use design motion for shot transitions for this task"
  - "Help me apply design motion for shot transitions to my current project"
examples_zh:
  - "使用设计动效射击过渡处理此任务"
  - "帮助我将设计动效射击过渡应用到当前项目中"
---

# Design motion for shot transitions

Find a visible reason for the scene to change. Write a pair of cues, one per shot. A piano lid can reflect the carriage lights that fill the next frame. A quick push toward a meter can land on the contact point of a probe. Stage a different cue when the following shot changes in another cut.

## Shape the handoff

1. Mark the last clear outgoing pose, the moment of maximum speed or coverage, and the first clear incoming pose. Work in frames. At 24 fps, try a 6–12-frame handoff for a snap. Give a reflection or picture within a picture enough earlier screen time to register before the snap.
2. Track the visible surface. For a framed print, register four corners inside the bevel. For piano lacquer, mask the lid, project the incoming image into its plane, soften its contrast, and keep the rim and foreground hand in front. Let the reflected lights move in the same screen direction as the incoming carriage.
3. Expose the move over a short shutter interval. Sample several subframe camera transforms around the output frame and average in linear light. Keep samples inside the active shot unless the edit explicitly blends the two. For a faster 2D pass, accumulate radially warped samples around the registered target and give the edges enough overscan.
4. Drive color separation from zoom speed and distance from the optical axis. Keep the axis on the subject, taper the separation to zero as the camera settles, and inspect a high-contrast rim at export size. Color edges lingering on a stationary face usually mean the effect follows zoom amount instead of its rate.

## Inspect the seam

Make a short loop starting before the cue and ending after the landing. Step through the seam for flipped screen direction, duplicated frames, a ghost hand, exposed black edges or a one-frame jump in target scale. Watch the same loop with the effect disabled. If the unblurred geometry jumps, correct the registration or the move before tuning the shutter.
