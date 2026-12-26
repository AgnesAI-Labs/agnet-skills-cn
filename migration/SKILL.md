---
name: "migration"
name_zh: "《ElevenLabs》语音迁移"
description: "Move a project's OpenAI speech code to ElevenLabs, in any language. Use when the user wants to migrate, switch, port or replace OpenAI text to speech (`audio.speech`, `/v1/audio/speech`, `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts`) or OpenAI transcription (`audio.transcriptions`, `/v1/audio/transcriptions`, `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, `gpt-4o-transcribe-diarize`), or asks what to do about OpenAI retiring those models in 2027. Finds every OpenAI speech call, converts the ones with a clear ElevenLabs match to the ElevenLabs SDK for the project's language (the HTTP API where there is none), leaves chat, embeddings and images on OpenAI, and reports what it left alone. Not for OpenAI chat, embeddings or image calls, for upgrading the openai package, or for changing voices or models in code that already uses ElevenLabs. Not for a voice app on OpenAI's Realtime API (use realtime), and not for adding ElevenLabs to a project that has no OpenAI speech code (use onboarding)."
description_zh: "将项目中的 OpenAI 语音代码迁移到 ElevenLabs，支持任意语言。适用于迁移、切换、移植或替换 OpenAI 文本转语音（`audio.speech`、`/v1/audio/speech`、`tts-1`、`tts-1-hd`、`gpt-4o-mini-tts`）或转写（`audio.transcriptions`、`/v1/audio/transcriptions`、`whisper-1`、`gpt-4o-transcribe`、`gpt-4o-mini-transcribe`、`gpt-4o-transcribe-diarize`），或询问如何应对 OpenAI 在 2027 年退役这些模型。它会找出所有 OpenAI 语音调用，把有明确 ElevenLabs 对应项的调用转换为项目语言的 ElevenLabs SDK（没有 SDK 时用 HTTP API），聊天、嵌入和图像调用仍留在 OpenAI，并报告未改动项。不适用于 OpenAI 聊天/嵌入/图像调用、升级 openai 包，或修改已使用 ElevenLabs 的代码中的音色与模型；不适用于基于 OpenAI Realtime API 的语音应用（改用 realtime），也不适用于给没有 OpenAI 语音代码的项目接入 ElevenLabs（改用 onboarding）。"
author: "elevenlabs"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "migration"
  - "development"
examples:
  - "Use migration for this task"
  - "Help me apply migration to my current project"
examples_zh:
  - "使用《ElevenLabs》语音迁移处理此任务"
  - "帮助我将《ElevenLabs》语音迁移应用到当前项目中"
---

# Migrate to ElevenLabs

This skill holds one guide for each provider a project can move from. A guide is a full procedure that moves the project's speech code from that provider to ElevenLabs: follow it from its first step to its last.

| The project uses | Guide |
| --- | --- |
| OpenAI text to speech or transcription | [openai/guide.md](openai/guide.md) |

Open the guide for the provider the project uses and do what it says. The pages a guide links sit in that guide's own folder, so read its links from there. If the project's speech code is on a provider that has no guide here, don't adapt another provider's guide: do the work with the other ElevenLabs skills, such as `text-to-speech` and `speech-to-text`.
