---
name: mcp-server-builder
name_ar: "منشئ خوادم MCP"
description: >-
  Use when exposing an API as an MCP server or scaffolding a new MCP server in
  Python or TypeScript, before hand-writing tool wrappers. Generates tools from
  OpenAPI with openapi_to_mcp.py and validates them with mcp_validator.py.
author: alirezarezvani
version: 1.0.0
license: MIT
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
tags:
  - mcp
  - server
  - builder
examples:
  - Use mcp server builder for this task
  - Help me apply mcp server builder to my current project
name_zh: "MCP 服务构建"
description_ar: "استخدمه عند كشف واجهة API كخادم MCP أو تجهيز هيكل خادم MCP جديد بـ Python أو TypeScript، قبل كتابة أغلفة الأدوات يدويًا. يولّد الأدوات من OpenAPI عبر openapi_to_mcp.py ويتحقق منها عبر mcp_validator.py."
description_zh: >-
  从 OpenAPI 接口生成 MCP 服务器脚手架和工具定义，支持 Python 与 TypeScript，并提供清单校验和版本兼容性检查，替代手写工具封装。
examples_zh:
  - "根据这份 OpenAPI 文档生成一个 TypeScript MCP 服务器脚手架"
  - "把公司内部的 REST API 暴露成 MCP 工具并校验工具定义"
examples_ar:
  - "استخدم منشئ خوادم MCP لهذه المهمة"
  - "ساعدني في تطبيق منشئ خوادم MCP على مشروعي الحالي"
---

# MCP Server Builder

**Tier:** POWERFUL · **Category:** Engineering · **Domain:** AI / API Integration

## Overview

Use this skill to design and ship production-ready MCP servers from API contracts instead of hand-written one-off tool wrappers. It focuses on fast scaffolding, schema quality, validation, and safe evolution.

The workflow supports both Python and TypeScript MCP implementations and treats OpenAPI as the source of truth.

## Core Capabilities

- Convert OpenAPI paths/operations into MCP tool definitions
- Generate starter server scaffolds (Python or TypeScript)
- Enforce naming, descriptions, and schema consistency
- Validate MCP tool manifests for common production failures
- Apply versioning and backward-compatibility checks
- Separate transport/runtime decisions from tool contract design

## When to Use

- You need to expose an internal/external REST API to an LLM agent
- You are replacing brittle browser automation with typed tools
- You want one MCP server shared across teams and assistants
- You need repeatable quality checks before publishing MCP tools
- You want to bootstrap an MCP server from existing OpenAPI specs

## Key Workflows

### 1. OpenAPI to MCP Scaffold

1. Start from a valid OpenAPI spec.
2. Generate tool manifest + starter server code.
3. Review naming and auth strategy.
4. Add endpoint-specific runtime logic.

```bash
python3 scripts/openapi_to_mcp.py \
  --input openapi.json \
  --server-name billing-mcp \
  --language python \
  --output-dir ./out \
  --format text
```

Supports stdin as well:

```bash
cat openapi.json | python3 scripts/openapi_to_mcp.py --server-name billing-mcp --language typescript
```

### 2. Validate MCP Tool Definitions

Run validator before integration tests:

```bash
python3 scripts/mcp_validator.py --input out/tool_manifest.json --strict --format text
```

Checks include duplicate names, invalid schema shape, missing descriptions, empty required fields, and naming hygiene.

### 3. Runtime Selection

- Choose **Python** for fast iteration and data-heavy backends.
- Choose **TypeScript** for unified JS stacks and tighter frontend/backend contract reuse.
- Keep tool contracts stable even if transport/runtime changes.

### 4. Harden for Production

Key items before publishing:

- Keep secrets in env vars, not tool schemas
- Prefer outbound host allowlists over open proxies
- Use additive-only changes; never rename tool names in-place

Full hardening guidance: [references/production-hardening-guide.md](references/production-hardening-guide.md).

## Script Interfaces

- `python3 scripts/openapi_to_mcp.py --help`
  - Reads OpenAPI from stdin or `--input`
  - Produces manifest + server scaffold
  - Emits JSON summary or text report
- `python3 scripts/mcp_validator.py --help`
  - Validates manifests and optional runtime config
  - Returns non-zero exit in strict mode when errors exist

## Reference Material

- [references/production-hardening-guide.md](references/production-hardening-guide.md) — auth & safety design, versioning strategy, common pitfalls, best practices, architecture decisions, contract quality gates, testing strategy, deployment practices, security controls
- [references/openapi-extraction-guide.md](references/openapi-extraction-guide.md)
- [references/python-server-template.md](references/python-server-template.md)
- [references/typescript-server-template.md](references/typescript-server-template.md)
- [references/validation-checklist.md](references/validation-checklist.md)
- [README.md](README.md)
