---
name: openai-whisper
name_ar: "OpenAI Whisper"
name_zh: "Whisper 本地转写"
description_ar: "نسخ الكلام إلى نص محليًا باستخدام Whisper CLI (دون مفتاح API)."
description: Local speech-to-text with the Whisper CLI (no API key).
description_zh: "用 Whisper CLI 在本地做语音转文字：无需 API key，可选模型与输出格式。想离线转写音频时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Transcribe this recording locally"
  - "Use the medium model for better accuracy"
examples_zh:
  - "在本地把这段录音转成文字"
  - "换 medium 模型提高点准确率"
examples_ar:
  - "انسخ هذا التسجيل محليًا"
  - "استخدم النموذج medium لدقة أفضل"
author: OpenClaw
version: 1.0.0
tags:
  - openai
  - whisper
  - development
  - openclaw
license: MIT
---

# Whisper (CLI)

Use `whisper` to transcribe audio locally.

Quick start

- `whisper /path/audio.mp3 --model medium --output_format txt --output_dir .`
- `whisper /path/audio.m4a --model medium --task translate --output_format srt`

Notes

- Models download to `~/.cache/whisper` on first run.
- `--model` defaults to `turbo` on this install.
- Use smaller models for speed, larger for accuracy.
