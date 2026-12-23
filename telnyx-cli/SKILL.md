---
name: "telnyx-cli"
name_ar: "Telnyx CLI"
description: >-
  Use the Telnyx CLI to manage phone numbers, send messages, make calls, and access all Telnyx APIs from the terminal. 946 commands auto-generated from the OpenAPI spec — every API endpoint is a CLI command.
author: "telnyx"
version: "1.0.0"
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - telnyx
  - cli
examples:
  - Use telnyx cli for this task
  - Help me apply telnyx cli to my current project
name_zh: "Telnyx 命令行工具"
description_ar: "استخدم Telnyx CLI لإدارة أرقام الهاتف، وإرسال الرسائل، وإجراء المكالمات، والوصول إلى جميع واجهات Telnyx API من الطرفية. 946 أمرًا مولّدًا تلقائيًا من مواصفة OpenAPI — كل نقطة نهاية API هي أمر CLI."
description_zh: "通过 Telnyx CLI 在终端管理电话号码、发送消息、发起通话并访问全部 Telnyx API；946 条命令由 OpenAPI 规范自动生成，每个 API 端点对应一条 CLI 命令。"
examples_zh:
  - "用 telnyx CLI 查一下账户下的号码列表"
  - "在终端用 telnyx 命令发一条测试短信并查看通话记录"
examples_ar:
  - "استخدم Telnyx CLI لهذه المهمة"
  - "ساعدني في تطبيق Telnyx CLI على مشروعي الحالي"
---

# Telnyx CLI

The Telnyx CLI provides command-line access to the entire Telnyx API. Every API endpoint maps to a CLI command — 946 commands covering messaging, voice, numbers, IoT, AI, and more.

## Installation

```bash
# Go install (Go 1.25+)
go install 'github.com/team-telnyx/telnyx-cli/cmd/telnyx@latest'
# The binary lands in $(go env GOPATH)/bin; add that to your PATH if needed.

# Or download a prebuilt binary from GitHub releases:
# https://github.com/team-telnyx/telnyx-cli/releases
```

## Authentication

```bash
export TELNYX_API_KEY="KEY..."
```

The CLI reads `TELNYX_API_KEY` from your environment. Set it once in your shell profile.

## Command Discovery

The CLI is fully self-documenting. Use `--help` at any level to explore:

```bash
# Top-level resource list
telnyx --help

# Commands for a specific resource
telnyx messages --help

# Full usage for a specific command
telnyx messages send --help
```

## Command Structure

Commands follow a consistent pattern:

```text
telnyx <resource> <action> [--flag value ...]
```

Resources match API paths. Actions are `list`, `create`, `get`, `update`, `delete`, and resource-specific verbs.

## Common Operations

### Send an SMS

```bash
telnyx messages send \
  --from +15551234567 \
  --to +15559876543 \
  --text "Hello from the CLI"
```

### List phone numbers

```bash
telnyx phone-numbers list --page-size 25
```

### Search for available numbers

```bash
telnyx available-phone-numbers list \
  --country-code US \
  --state CA \
  --features sms
```

### Order a phone number

```bash
telnyx number-orders create \
  --phone-numbers +15551234567
```

### Make an outbound call

```bash
telnyx calls dial \
  --connection-id 1234567890 \
  --from +15551234567 \
  --to +15559876543
```

### List SIM cards

```bash
telnyx sim-cards list --page-size 10
```

### Create an AI assistant

```bash
telnyx ai:assistants create \
  --name "Support Agent" \
  --instructions "Help customers with their orders"
```

### Check account balance

```bash
telnyx balance retrieve
```

## Output Formats

```bash
# Default: human-readable table
telnyx phone-numbers list

# JSON output for scripting
telnyx phone-numbers list --format json

# Pipe to jq for filtering
telnyx phone-numbers list --format json | jq '.data[].phone_number'
```

## When to Use CLI vs SDK

| Use case | Recommended |
|----------|-------------|
| Quick one-off operations | CLI |
| Shell scripts and automation | CLI |
| Application code | SDK (Python, JS, Go, Java, Ruby) |
| Interactive exploration | CLI |
| CI/CD pipelines | CLI or SDK |
| Complex business logic | SDK |
