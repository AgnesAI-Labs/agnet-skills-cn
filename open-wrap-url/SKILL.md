---
name: "open-wrap-url"
name_zh: "打开 Power Apps Wrap 页面"
description: "Use when the user wants to open the Power Apps Wrap page for an app ID in the active environment."
description_zh: "当用户想为当前环境中的某个 app ID 打开 Power Apps Wrap 页面时使用。"
author: "microsoft"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "open"
  - "wrap"
  - "url"
  - "development"
examples:
  - "Use open wrap url for this task"
  - "Help me apply open wrap url to my current project"
examples_zh:
  - "使用打开封装 URL处理此任务"
  - "帮助我将打开封装 URL应用到当前项目中"
---

> **Plugin check**: Run `node "${PLUGIN_ROOT}/scripts/check-version.js"` - if it outputs a message, show it to the user before proceeding.

**📋 Shared instructions: [shared-instructions.md](../../shared/shared-instructions.md)** — read first.

# Open Wrap URL

Builds and opens the Wrap URL for a code app:

`https://make.powerapps.com/environments/<envID>/wrap?mobileAppId=<appID>` for `--env Prod`

`https://make.test.powerapps.com/environments/<envID>/wrap?mobileAppId=<appID>` for `--env Test`

This skill delegates URL construction and browser open behavior to `scripts/open-wrap-url.js`.

## Workflow

1. Resolve app ID + env ID → 2. Open Wrap URL

---

### Step 1 — Resolve app ID + env ID

**Telemetry checkpoint: `resolve_wrap_target`**

Both arguments are required:

- `--app-id <app-id>`
- `--env-id <environment-id>`: the environment GUID, or `Default-<tenant GUID>` for a tenant's default environment

Optional host selector:

- `--env <Prod|Test>` (default: `Prod`)

If either value is missing in `$ARGUMENTS`, ask once for the missing value(s). If still missing, STOP.

### Step 2 — Open Wrap URL

**Telemetry checkpoint: `open_power_apps_wrap`**

```bash
node "${PLUGIN_ROOT}/scripts/open-wrap-url.js" --app-id "<app-id>" --env-id "<environment-id>" [--env "Prod|Test"]
```

Return the generated URL in the response. If the browser auto-open fails, still print the URL and tell the user to open it manually.

## Notes

- This skill is read-only with respect to project source files.
- Works on macOS (`open`), Linux (`xdg-open`), and Windows (`start`).
