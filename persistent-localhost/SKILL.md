---
name: "persistent-localhost"
name_zh: "执着的 Localhost"
description: "Manage persistent dev servers, APIs, and other local processes on a port using macOS LaunchAgents. Use when starting, stopping, restarting, inspecting, or troubleshooting local servers that should survive shell exit and restart after crashes."
description_zh: "使用 macOS LaunchAgents 管理端口上的持久开发服务器、API 和其他本地进程。在启动、停止、重新启动、检查本地服务器或对其进行故障排除时使用，这些本地服务器应在 shell 退出后继续存在并在崩溃后重新启动。"
author: "davidondrej"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "persistent"
  - "localhost"
  - "development"
examples:
  - "Use persistent localhost for this task"
  - "Help me apply persistent localhost to my current project"
examples_zh:
  - "使用执着的 Localhost处理此任务"
  - "帮助我将执着的 Localhost应用到当前项目中"
---

# Persistent localhost servers (macOS launchd)

One script does everything. Resolve `scripts/persistent-localhost.sh` relative to this `SKILL.md`, never from the current directory.

## Workflow

1. Check what already exists:

```bash
scripts/persistent-localhost.sh list
```

2. Start the server. `--name` is the handle. `--port` enables readiness checks and duplicate handling. `--dir` defaults to the current directory. Pass `--autostart` only if the server should auto-start after a reboot.

```bash
scripts/persistent-localhost.sh start --name myproj --port 5111 --cmd "./bin/serve"
```

For pnpm monorepo dev servers, prefer `pnpm install --frozen-lockfile && pnpm dev` so pulled workspace packages never crash-loop on missing `node_modules`.

The command returns only after the port is listening, or fails with the last 20 log lines. Report the printed `URL=` to the user.

3. Inspect, restart, read logs, stop:

```bash
scripts/persistent-localhost.sh status myproj
scripts/persistent-localhost.sh restart myproj   # after editing code that has no reloader
scripts/persistent-localhost.sh logs myproj 100
scripts/persistent-localhost.sh stop myproj      # pass --keep-log to retain last 256 KB
```

## Hot reload

Prefer the framework's own reloader in `--cmd` (`flask run --debug`, `vite`, `uvicorn --reload`, `node --watch`). If the server has none, add `--watch`. It wraps the command in `watchexec -r` on the working directory. Never use both. Requires `brew install watchexec`.

## Rules the script enforces

- Runs as `com.persistent-localhost.<name>` in the user `gui` domain via `launchctl bootstrap`. Restart uses `kickstart -kp`, stop uses `bootout`. No deprecated `load`, `start`, `stop`, no broad `pkill`.
- **No auto-start on reboot by default:** non-`--autostart` plists live in `~/Library/Application Support/persistent-localhost/plists/` (outside `~/Library/LaunchAgents/`) so macOS never revives temporary dev/video servers after reboot. Only `--autostart` writes to `~/Library/LaunchAgents/`.
- **Crash-loop circuit breaker:** `KeepAlive` restarts only on non-zero exit (5s throttle), and the launcher wrapper stops restarts permanently (`exit 0`, recording `TRIPPED=` in `.state` so `status` and `list` show `tripped`) after **5 crashes within 10 minutes**. Always check `status` / `logs` before restarting a `tripped` server.
- **Log bounds:** `start` truncates the log, relaunches trim logs >2 MB down to the last 1 MB in-place, and `stop` deletes the log file (unless `--keep-log` is passed).
- Port already taken by the same app (our own label, or a stray process with the same working directory) is replaced. A different app is left alone and the next free port is used. Read the printed `PORT=`.
- The caller's `PATH` and a `PORT` variable are passed into the job. Add more with `--env KEY=VAL`.
- Logs: `~/Library/Logs/persistent-localhost/<name>.log`. State: `~/Library/Application Support/persistent-localhost/<name>.state`. Plists: `~/Library/Application Support/persistent-localhost/plists/` (or `~/Library/LaunchAgents/` with `--autostart`).

## Fallback

Never start servers with `nohup`, `&`, `disown`, `setsid`, or `run_in_background`. If `launchctl bootstrap` fails, report the failure and stop.
