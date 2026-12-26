---
name: "animate-human-and-robot-hands"
name_zh: "人类与机械手动画"
description: "Rig and repair believable first-person human, gloved and mechanical hand performances. Use for grip contact, thumb opposition, excess finger length and wrist-to-cuff continuity."
description_zh: "绑定并修复可信的第一人称人手、手套手和机械手的表演。适用于处理握持接触、拇指对掌、手指过长，以及手腕与袖口的衔接。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "animate"
  - "human"
  - "and"
  - "robot"
  - "hands"
  - "creative"
examples:
  - "Use animate human and robot hands for this task"
  - "Help me apply animate human and robot hands to my current project"
examples_zh:
  - "使用动画人类的机器人 Hands处理此任务"
  - "帮助我将动画人类的机器人 Hands应用到当前项目中"
---

# Animate human and robot hands

Give each hand a job in every beat. For putting on glasses, the right thumb and index start on the right temple while the left hand supports the photograph. The grip travels with the frame until the lenses seat. The right hand releases and can then return to the photograph. Check that the background plate also follows this blocking.

## Fit the grip

- Check the undeformed hand at the prop's physical scale. The four fingers have three phalanges each. The thumb has two phalanges and a mobile metacarpal. Locate the thumb saddle at the side of the palm, below the knuckle line. Separate an overlong bone from stretched skin weights, an extended cuff or two silhouettes visible through motion blur.
- Pose the object first. Mark opposing contact points on the object and on the skin or glove pads. Curl from the base through the middle and distal joints, then oppose the thumb across the palm. Let the unused fingers relax in a staggered curl.
- Seat the dominant pad using the difference between target and deformed pad in the same coordinate system. For a hand group under a transformed parent, convert **both points** with the parent's world-to-local transform before subtracting. Use the second contact to correct finger flexion or wrist rotation. Translating the whole hand to fix the second contact would unseat the first.
- For a robot, keep rigid plates attached to their intended segment and give adjacent plates clearance through the bend. Seat the forearm collar on the wrist axis. Flex the gasket or cable over the joint while the metal keeps its thickness. For a glove, inspect the thumb web and palm heel where multiple skin weights meet.
- During ownership changes, keep a single transform driving the carried prop. On release, preserve its world transform as its parent changes. Begin the empty hand's return with the fingers opening before they close on the next object.

## Examine contact in motion

Inspect approach, first touch, loaded grip, fastest movement and release. Look from the film camera and temporarily from the side. A fingertip can project onto the hinge while sitting several millimetres behind it. Test the final pose after skinning and any cloth corrections. Step through the encoded shot for a sliding pad, a doubled index finger or an elbow that detaches when the hand leaves the frame.
