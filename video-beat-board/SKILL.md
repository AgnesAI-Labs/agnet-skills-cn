---
name: video-beat-board
description: >-
  Use whenever the user asks "will this voice-over fit in 30 seconds?", "is my
  reel script too long?", "what should I cut?", or wants a video script turned
  into a timed shot list. Do not eyeball it - beat_board.py times every beat at
  150 wpm speech and 180 wpm reading, refuses a script that does not fit and
  says exactly how many words to cut.
author: alirezarezvani
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/video/skills/video-beat-board
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
tags:
  - video
  - beat
  - board
examples:
  - Use video beat board for this task
  - Help me apply video beat board to my current project
name_zh: 视频节拍分镜
description_zh: 按语速与阅读速度精确测算视频旁白时长，将脚本拆分为定时分镜表，超时则提示需删减的精确字数。
examples_zh:
  - 使用视频节拍分镜处理此任务
  - 帮我将视频节拍分镜应用到当前项目
---

# Video Beat Board

> **Portability:** one stdlib script. Input is JSON you can write by hand.

Scripts for short video fail on arithmetic, not ideas: 60 words of narration
do not fit in 15 seconds, and a headline that leaves after one second was never
read. Write the beats; let the tool do the clock.

## Workflow

1. Get a READY brief from `video-director` (`brief_gate.py`). It carries
   `duration_s`, `aspect`, `lane` and `vo_word_budget`.
2. Write `beats.json`: one object per beat.

   ```json
   [{"vo": "Your release notes are a wall of text.", "on_screen": "Release notes nobody reads",
     "visual": "dense changelog scrolling", "kind": "motion"},
    {"vo": "Teams save over an hour per release.", "stat": {"to": 68, "suffix": " min"},
     "on_screen": "saved per release", "kind": "motion"},
    {"vo": "Version two turns them into a brief.", "visual": "engineer at a desk at night, laptop glow",
     "kind": "upgrade"}]
   ```

   `kind: "upgrade"` marks a candidate for generated footage; `visual` becomes
   its plate prompt. Data beats take `stat`, `chart` (`{"kind":"bar","data":[[label,value]]}`)
   or `csv`.
3. Time it:

   ```bash
   python3 ${CLAUDE_PLUGIN_ROOT}/skills/video-beat-board/scripts/beat_board.py \
     --brief film/brief.json --beats film/beats.json --out film/scene.json
   ```

   - **FITS (exit 0):** `scene.json` is a greybox animatic; hand it to `video-animatic`.
   - **DOES-NOT-FIT (exit 4):** cut the number of words it names, or drop a beat.
     Do not raise the length unless the user agrees: the length came from the brief.
4. A stretch above 1.6x is a warning that the film will drag: add a beat or shorten the brief.

## Rules of thumb the tool encodes

| Rule | Value | Why |
|---|---|---|
| Narration pace | 150 wpm (2.5 words/s) | Clear read with breathing room |
| On-screen reading | 0.5 s + words ÷ 3 per s | Top of the 160-180 wpm subtitle guidance |
| Shortest shot | 1.5 s | Below that a beat registers as a flash |
| Stat or chart beat | +1.6 s | The number has to land after it animates |

## Forcing questions

1. **What is the one line the viewer must remember?** Recommended: make it the on-screen text of the strongest beat.
2. **Which beat can go?** Recommended: the one that restates the previous beat.
3. **Which single shot would gain most from real footage?** Recommended: one emotional or physical moment; keep data and text as motion graphics.

See [beat_timing.md](references/beat_timing.md) for the sources behind the numbers.
