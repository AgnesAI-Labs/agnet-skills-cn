---
name: mcporter
name_ar: "mcporter"
name_zh: "mcporter 工具"
description_ar: "اسرد وهيئ وصادق واستدعِ وافحص خوادم/أدوات MCP عبر mcporter على HTTP أو stdio."
description: List, configure, authenticate, call, and inspect MCP servers/tools with mcporter over HTTP or stdio.
description_zh: "用 mcporter 列出、配置、认证、调用与检查 MCP 服务器/工具，支持 HTTP 与 stdio。需要直接管理 MCP 服务器时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "List my MCP servers with mcporter"
  - "Call a tool over stdio"
examples_zh:
  - "用 mcporter 列出我的 MCP 服务器"
  - "走 stdio 调用一个工具"
examples_ar:
  - "اسرد خوادم MCP لدي عبر mcporter"
  - "استدعِ أداة عبر stdio"
author: OpenClaw
version: 1.0.0
tags:
  - mcporter
  - development
  - openclaw
license: MIT
---

# mcporter

Use `mcporter` to work with MCP servers directly.

Quick start

- `mcporter list`
- `mcporter list <server> --schema`
- `mcporter call <server.tool> key=value`

Call tools

- Selector: `mcporter call linear.list_issues team=ENG limit:5`
- Function syntax: `mcporter call "linear.create_issue(title: \"Bug\")"`
- Full URL: `mcporter call https://api.example.com/mcp.fetch url:https://example.com`
- Stdio: `mcporter call --stdio "bun run ./server.ts" scrape url=https://example.com`
- JSON payload: `mcporter call <server.tool> --args '{"limit":5}'`

Auth + config

- OAuth: `mcporter auth <server | url> [--reset]`
- Config: `mcporter config list|get|add|remove|import|login|logout`

Daemon

- `mcporter daemon start|status|stop|restart`

Codegen

- CLI: `mcporter generate-cli --server <name>` or `--command <url>`
- Inspect: `mcporter inspect-cli <path> [--json]`
- TS: `mcporter emit-ts <server> --mode client|types`

Notes

- Config default: `./config/mcporter.json` (override with `--config`).
- Prefer `--output json` for machine-readable results.
