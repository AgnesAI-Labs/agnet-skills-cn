---
name: spotify-player
name_ar: "مشغّل Spotify"
name_zh: "Spotify 终端控制"
description_ar: "تشغيل والبحث في Spotify من الطرفية عبر spogo (المفضّل) أو spotify_player."
description: Terminal Spotify playback/search via spogo (preferred) or spotify_player.
description_zh: "在终端控制 Spotify 播放与搜索：优先用 spogo，必要时回退 spotify_player，需 Premium 账号。要用命令行操控 Spotify 时使用。"
category: lifestyle
category_name: Life Services
category_name_zh: 生活服务
category_name_ar: "خدمات الحياة"
examples:
  - "Play my focus playlist"
  - "Search for this artist and play it"
examples_zh:
  - "播放我的专注歌单"
  - "搜这位歌手的歌并播放"
examples_ar:
  - "شغّل قائمة التشغيل الخاصة بالتركيز"
  - "ابحث عن هذا الفنان وشغّله"
author: OpenClaw
version: 1.0.0
tags:
  - spotify
  - player
  - lifestyle
  - openclaw
license: MIT
---

# spogo / spotify_player

Use `spogo` **(preferred)** for Spotify playback/search. Fall back to `spotify_player` if needed.

Requirements

- Spotify Premium account.
- Either `spogo` or `spotify_player` installed.

spogo setup

- Import cookies: `spogo auth import --browser chrome`

Common CLI commands

- Search: `spogo search track "query"`
- Playback: `spogo play` (or `pause`, `next`, `prev`)
- Devices: `spogo device list`, `spogo device set "<name|id>"`
- Status: `spogo status`

spotify_player commands (fallback)

- Search: `spotify_player search "query"`
- Playback: `spotify_player playback play` (or `pause`, `next`, `previous`)
- Connect device: `spotify_player connect`
- Like track: `spotify_player like`

Notes

- Config folder: `~/.config/spotify-player` (e.g., `app.toml`).
- For Spotify Connect integration, set a user `client_id` in config.
- TUI shortcuts are available via `?` in the app.
