---
name: songsee
name_ar: "أداة songsee"
name_zh: "音频频谱可视化"
description_ar: "ولّد مخططات طيفية وتصوّرات للوحات الميزات من الصوت باستخدام songsee CLI."
description: Generate spectrograms and feature-panel visualizations from audio with the songsee CLI.
description_zh: "用 songsee CLI 从音频生成频谱图与特征面板可视化。要分析音频的频谱特征时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Generate a spectrogram of this track"
  - "Show the feature panel for this audio"
examples_zh:
  - "给这首歌生成频谱图"
  - "看一下这段音频的特征面板"
examples_ar:
  - "ولّد مخططًا طيفيًا لهذا المقطع"
  - "اعرض لوحة الميزات لهذا الصوت"
author: OpenClaw
version: 1.0.0
tags:
  - songsee
  - development
  - openclaw
license: MIT
---

# songsee

Generate spectrograms + feature panels from audio.

Quick start

- Spectrogram: `songsee track.mp3`
- Multi-panel: `songsee track.mp3 --viz spectrogram,mel,chroma,hpss,selfsim,loudness,tempogram,mfcc,flux`
- Time slice: `songsee track.mp3 --start 12.5 --duration 8 -o slice.jpg`
- Stdin: `cat track.mp3 | songsee - --format png -o out.png`

Common flags

- `--viz` list (repeatable or comma-separated)
- `--style` palette (classic, magma, inferno, viridis, gray)
- `--width` / `--height` output size
- `--window` / `--hop` FFT settings
- `--min-freq` / `--max-freq` frequency range
- `--start` / `--duration` time slice
- `--format` jpg|png

Notes

- WAV/MP3 decode native; other formats use ffmpeg if available.
- Multiple `--viz` renders a grid.
