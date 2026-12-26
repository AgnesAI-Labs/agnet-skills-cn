---
name: "build-game-camera-controls"
name_zh: "游戏相机控制"
description: "Implement or tune Three.js game cameras. Use for isometric framing, follow behavior, orbit/zoom limits, occlusion, lock-on, camera shake, touch camera controls, and camera regression tests."
description_zh: "实现或调校 Three.js 游戏相机。适用于等距构图、跟随行为、环绕/缩放限制、遮挡处理、锁定、相机震动、触屏相机操控以及相机回归测试。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "build"
  - "game"
  - "camera"
  - "controls"
  - "development"
examples:
  - "Use build game camera controls for this task"
  - "Help me apply build game camera controls to my current project"
examples_zh:
  - "使用构建游戏相机 Controls处理此任务"
  - "帮助我将构建游戏相机 Controls应用到当前项目中"
---

# Build Game Camera Controls

Keep gameplay readable before making the camera cinematic. Define one authoritative target, camera bounds, zoom range, collision/occlusion policy, and reduced-motion behavior.

## Implement

- Smooth position and look-at targets independently; never bind the camera directly to jittery render state.
- Preserve player, immediate threat, objective, and interaction cues in frame at the intended distance.
- Clamp orbit, pitch, and zoom; prevent walls or props from hiding the player without making geometry invisible globally.
- Treat lock-on, scripted moments, and shake as temporary modifiers layered over the base camera.
- On touch, separate camera gesture zones from movement/action controls and provide reset framing.

## Verify

Test corners, tall props, tunnels, multiple enemies, lock-on switching, pause, reduced motion, portrait, and landscape. Confirm no camera behavior breaks targeting, UI, or performance.
