---
name: openai-whisper-api
name_ar: "OpenAI Whisper API"
name_zh: "Whisper API 转写"
description_ar: "OpenAI Audio Transcriptions API عبر curl؛ gpt-4o-transcribe، mini، diarize، أو whisper-1."
description: OpenAI Audio Transcriptions API via curl; gpt-4o-transcribe, mini, diarize, or whisper-1.
description_zh: "通过 curl 调 OpenAI Audio Transcriptions API 转写音频：支持 gpt-4o-transcribe、mini、diarize 与 whisper-1，可用 OPENAI_BASE_URL 指向兼容端点。想用 API 转写时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Transcribe this audio via the API"
  - "Add speaker diarization to the transcription"
examples_zh:
  - "用 API 把这段音频转成文字"
  - "转写时区分一下说话人"
examples_ar:
  - "انسخ هذا الصوت عبر API"
  - "أضف تمييز المتحدثين إلى عملية النسخ"
author: OpenClaw
version: 1.0.0
tags:
  - openai
  - whisper
  - api
  - development
  - openclaw
license: MIT
---

# OpenAI transcriptions API

Transcribe audio through `/v1/audio/transcriptions`. For a trusted compatible endpoint, set `OPENAI_BASE_URL` including its API prefix (usually `/v1`). The script sends the recording and bearer credential there.

## Quick start

```bash
{baseDir}/scripts/transcribe.sh /path/to/audio.m4a
```

Defaults:

- Model: `gpt-4o-transcribe`
- Output: replaces the input filename extension with `.txt` (e.g. `audio.m4a` → `audio.txt`). Use `--out` to select another path.

## Useful flags

```bash
{baseDir}/scripts/transcribe.sh /path/to/audio.ogg --model gpt-4o-transcribe --out /tmp/transcript.txt
{baseDir}/scripts/transcribe.sh /path/to/audio.ogg --model gpt-4o-mini-transcribe
{baseDir}/scripts/transcribe.sh /path/to/audio.ogg --model gpt-4o-transcribe-diarize --json
{baseDir}/scripts/transcribe.sh /path/to/audio.ogg --model whisper-1
{baseDir}/scripts/transcribe.sh /path/to/audio.m4a --language en
{baseDir}/scripts/transcribe.sh /path/to/audio.m4a --prompt "Speaker names: Peter, Daniel"
{baseDir}/scripts/transcribe.sh /path/to/audio.m4a --json --out /tmp/transcript.json
```

Notes:

- Supported upload formats include `mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `wav`, `webm`.
- 25 MB upload limit on the hosted API.
- Use diarize for speaker labels; script sends `chunking_strategy=auto` and rejects `--prompt`.

## API key

Set `OPENAI_API_KEY`, or configure it in the active OpenClaw config file (`$OPENCLAW_CONFIG_PATH`, default `~/.openclaw/openclaw.json`). Optionally set `OPENAI_BASE_URL`:

```json5
{
  skills: {
    "openai-whisper-api": {
      apiKey: "OPENAI_KEY_HERE",
    },
  },
}
```
