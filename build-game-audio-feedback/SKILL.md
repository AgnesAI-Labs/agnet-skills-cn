---
name: "build-game-audio-feedback"
name_zh: "游戏音频反馈"
description: "Design or implement responsive audio feedback for a Three.js or web game. Use for action sounds, combat layers, music states, spatial audio, mix priorities, mute controls, accessibility, mobile audio unlock, and audio performance."
description_zh: "为 Three.js 或 Web 游戏设计或实现响应式音频反馈。适用于动作音效、战斗分层音轨、音乐状态、空间音频、混音优先级、静音控制、无障碍、移动端音频解锁以及音频性能。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "build"
  - "game"
  - "audio"
  - "feedback"
  - "creative"
examples:
  - "Use build game audio feedback for this task"
  - "Help me apply build game audio feedback to my current project"
examples_zh:
  - "使用构建游戏音频反馈处理此任务"
  - "帮助我将构建游戏音频反馈应用到当前项目中"
---

# Build Game Audio Feedback

Use audio to confirm player intent and combat state, not to add constant noise.

## Map feedback

Assign distinct cues for input accepted, windup, contact, block, miss, damage, interrupt, pickup, warning, death, and objective completion. Define priority so critical feedback remains audible during crowded encounters.

## Build for browsers

Unlock audio from a user gesture, respect mute/volume settings, release completed nodes, cap simultaneous voices, and provide subtitles or visual equivalents for meaningful cues. Change music by state with controlled transitions rather than restarts.

## Verify

Test first interaction, rapid actions, pause, tab/background return, mobile, muted state, and reduced motion/accessibility. Check memory and console health after a representative session.
