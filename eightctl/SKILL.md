---
name: eightctl
name_zh: "Eight Sleep 控制"
description: Control Eight Sleep pods (status, temperature, alarms, schedules).
description_zh: "通过 eightctl 控制 Eight Sleep 智能床垫 Pod：状态、温度、闹钟与作息计划，需要认证配置。想用命令行控制床垫时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Set the pod to 18 degrees for tonight"
  - "Check the current bed status"
examples_zh:
  - "把床垫今晚调到 18 度"
  - "看一下床现在的状态"
author: OpenClaw
version: 1.0.0
tags:
  - eightctl
  - development
  - openclaw
source_url: "https://github.com/openclaw/openclaw/tree/1ffe80364b43173ea063d06a6c01a797251c15f9/skills/eightctl"
license: MIT
---

# eightctl

Use `eightctl` for Eight Sleep pod control. Requires auth.

Auth

- Config: `~/.config/eightctl/config.yaml`
- Env: `EIGHTCTL_EMAIL`, `EIGHTCTL_PASSWORD`

Quick start

- `eightctl status`
- `eightctl on|off`
- `eightctl temp 20`

Common tasks

- Alarms: `eightctl alarm list|create|dismiss`
- Schedules: `eightctl schedule list|create|update`
- Audio: `eightctl audio state|play|pause`
- Base: `eightctl base info|angle`

Notes

- API is unofficial and rate-limited; avoid repeated logins.
