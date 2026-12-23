---
name: blucli
name_ar: "BluOS CLI (blu)"
name_zh: "BluOS 播放控制"
description_ar: "BluOS CLI (blu) للاكتشاف والتشغيل والتجميع ومستوى الصوت."
description: BluOS CLI (blu) for discovery, playback, grouping, and volume.
description_zh: "通过 BluOS CLI（blu）控制 Bluesound/NAD 播放器：设备发现、播放、分组与音量。需要用命令行操控 BluOS 音箱时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Play this album on the BluOS speaker"
  - "Group the two players together"
examples_zh:
  - "在 BluOS 音箱上播放这张专辑"
  - "把两台播放器组成一个分组"
examples_ar:
  - "شغّل هذا الألبوم على مكبّر BluOS"
  - "اجمع المشغّلين معًا"
author: OpenClaw
version: 1.0.0
tags:
  - blucli
  - development
  - openclaw
license: MIT
---

# blucli (blu)

Use `blu` to control Bluesound/NAD players.

Quick start

- `blu devices` (pick target)
- `blu --device <id> status`
- `blu --device <id> play` (or `pause` or `stop`)
- `blu --device <id> volume set 15`

Target selection (in priority order)

- `--device <id|name|alias>`
- `BLU_DEVICE`
- config default (if set)

Common tasks

- Grouping: `blu group status|add|remove`
- TuneIn search/play: `blu tunein search "query"`, `blu tunein play "query"`

Prefer `--json` for scripts. Confirm the target device before changing playback.
