---
name: sonoscli
name_ar: "أداة sonoscli"
name_zh: "Sonos 音箱控制"
description_ar: "تحكّم في مكبرات صوت Sonos (اكتشاف/حالة/تشغيل/صوت/تجميع)."
description: Control Sonos speakers (discover/status/play/volume/group).
description_zh: "通过 sonos CLI 控制局域网内的 Sonos 音箱：发现、状态、播放、音量与分组。要控制 Sonos 音箱时使用。"
category: lifestyle
category_name: Life Services
category_name_zh: 生活服务
category_name_ar: "خدمات الحياة"
examples:
  - "Play this playlist on the kitchen speaker"
  - "Group the speakers for a party"
examples_zh:
  - "在厨房音箱上播放这个歌单"
  - "把音箱们组成一个派对分组"
examples_ar:
  - "شغّل قائمة التشغيل هذه على مكبر صوت المطبخ"
  - "جمّع المكبرات لحفلة"
author: OpenClaw
version: 1.0.0
tags:
  - sonoscli
  - lifestyle
  - openclaw
license: MIT
---

# Sonos CLI

Use `sonos` to control Sonos speakers on the local network.

## Quick start

- `sonos discover`
- `sonos status --name "Kitchen"`
- `sonos play --name "Kitchen"`
- `sonos volume set 15 --name "Kitchen"`

## Common tasks

- Grouping: `sonos group status`; other actions include `join`, `unjoin`, `party`, and `solo`
- Favorites: `sonos favorites list`; use `open` to play a favorite
- Queue: `sonos queue list`; use `play` or `clear` for the requested action
- Spotify search (via SMAPI): `sonos smapi search --service "Spotify" --category tracks "query"`

## Notes

- If SSDP fails, specify `--ip <speaker-ip>`.
- Spotify Web API search is optional and requires `SPOTIFY_CLIENT_ID/SECRET`.
- If there is an error, check the troubleshooting section and offer advice if there is a decent match.

## Troubleshooting

### `sonos discover` - `no route to host`

- On error `Error: write udp4 0.0.0.0:64326->239.255.255.250:1900: sendto: no route to host (Command exited with code 1)`
  - Note that the port number after `0.0.0.0:` is ephemeral and will change and the netmask may not match exactly either
  - The `sendto: no route to host` should stay consistent
- Advise the user that in `direct` (no Docker sandbox) mode on Mac OS that Settings -> Privacy & Security -> Local Network will need to be enabled for the top-level host parent process of the Gateway
  - `node` if running via `launchd`
  - `Terminal` if running the gateway directly in the terminal
  - `Visual Studio Code` if running via terminal in VS Code
- An alternative option is to use `sandbox` (docker container) with network access allowed for that sandbox

### `sonos discover` - `bind: operation not permitted`

- On error `Error: listen udp4 0.0.0.0:0: bind: operation not permitted`
- Advise the user that they may be running via a Codex or other sandbox that does not permit network access (this can be replicated by running `sonos discover` within a Codex CLI session with sandbox enabled and not approving the escalation request)
