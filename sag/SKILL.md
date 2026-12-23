---
name: sag
name_ar: "SAG"
name_zh: "ElevenLabs 语音"
description_ar: "تحويل النص إلى كلام من ElevenLabs بتجربة استخدام say بأسلوب ماك."
description: ElevenLabs text-to-speech with mac-style say UX.
description_zh: "sag CLI 提供 ElevenLabs 文字转语音并在本地播放，交互体验类 mac say；需要 ELEVENLABS_API_KEY。要让模型开口说话时使用。"
category: creative
category_name: "Design & Creative"
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
examples:
  - "Read this message out loud"
  - "Say the reminder with a calm voice"
examples_zh:
  - "把这条消息念出来"
  - "用平静的声音播报提醒"
examples_ar:
  - "اقرأ هذه الرسالة بصوت عالٍ"
  - "قل التذكير بصوت هادئ"
author: OpenClaw
version: 1.0.0
tags:
  - sag
  - creative
  - openclaw
license: MIT
---

# sag

Use `sag` for ElevenLabs TTS with local playback.

API key (required)

- `ELEVENLABS_API_KEY` (preferred)
- `SAG_API_KEY` also supported by the CLI
- Key file via `--api-key-file`, `ELEVENLABS_API_KEY_FILE`, or `SAG_API_KEY_FILE`

Quick start

- `sag "Hello there"`
- `sag speak -v "Roger" "Hello"`
- `sag voices`
- `sag prompting` (model-specific tips)

Model notes

- Default: `eleven_v3` (expressive)
- Stable: `eleven_multilingual_v2`
- Fast: `eleven_flash_v2_5`

Pronunciation + delivery rules

- First fix: respell (e.g. "key-note"), add hyphens, adjust casing.
- Numbers/units/URLs: `--normalize auto` (or `off` if it harms names).
- Language bias: `--lang en|de|fr|...` to guide normalization.
- v3: SSML `<break>` not supported; use `[pause]`, `[short pause]`, `[long pause]`.
- v2/v2.5: SSML `<break time="1.5s" />` supported; `<phoneme>` not exposed in `sag`.

v3 audio tags (put at the entrance of a line)

- `[whispers]`, `[shouts]`, `[sings]`
- `[laughs]`, `[starts laughing]`, `[sighs]`, `[exhales]`
- `[sarcastic]`, `[curious]`, `[excited]`, `[crying]`, `[mischievously]`
- Example: `sag "[whispers] keep this quiet. [short pause] ok?"`

Voice defaults

- `ELEVENLABS_VOICE_ID` or `SAG_VOICE_ID`

Confirm voice + speaker before long output.

## Chat voice responses

When the user asks for a "voice" reply (e.g., "crazy scientist voice", "explain in voice"), generate audio and send it:

```bash
dir=$(mktemp -d) || exit 1
sag -v Clawd -o "$dir/reply.mp3" "Your message here" && test -s "$dir/reply.mp3"
```

Only after generation succeeds, attach that request’s file to the reply.

```text
MEDIA:<actual generated path>
```

Voice character tips:

- Crazy scientist: Use `[excited]` tags, dramatic pauses `[short pause]`, vary intensity
- Calm: Use `[whispers]` or slower pacing
- Dramatic: Use `[sings]` or `[shouts]` sparingly

Default voice for Clawd: `lj2rcrvANS3gaWWnczSX` (or just `-v Clawd`)
