---
name: "peer-message"
name_zh: "《peer-message》兼容别名"
description: "Deprecated compatibility alias for agent-message (replaces peer-message). Local Claude Code, Codex, and Antigravity messaging and coordination now live in agent-message; scripts in this package forward to agent-message when installed. The cross-machine network preview is retired (use Agent Use: https://useagent.app)."
description_zh: "agent-message 的已弃用兼容别名（替代 peer-message）。本机 Claude Code、Codex 与 Antigravity 的消息和协作已迁移到 agent-message；安装后本包脚本会转发至 agent-message。跨机器网络预览功能已退役（请使用 Agent Use: https://useagent.app）。"
author: "daymade"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "peer"
  - "message"
  - "development"
examples:
  - "Use peer message for this task"
  - "Help me apply peer message to my current project"
examples_zh:
  - "使用peer-message 兼容别名处理此任务"
  - "帮助我将peer-message 兼容别名应用到当前项目中"
---

# peer-message — Compatibility Alias for `agent-message`

`peer-message` has been superseded by **`agent-message`** (`v2.0.0`) for all local multi-agent messaging, reply/wait/inbox workflows, delivery verification, and shared-work coordination across Claude Code, Codex, and Antigravity (`agy`).

- **Install or migrate to the canonical skill**: `claude plugin install agent-message@daymade-skills`
- **Existing local state is preserved**: `agent-message` reads `AGENT_MESSAGE_STATE_DIR` → `PEER_MESSAGE_STATE_DIR` → `~/.local/state/peer-message` by default, so existing coordination databases, inboxes, and cursors continue working with zero data loss.
- **Executable forwarder shims**: `scripts/peer.py`, `scripts/work_start.py`, `scripts/antigravity_inbox_hook.py`, `scripts/install_antigravity_hook.py`, `scripts/native_guard.py`, `scripts/install_native_guard.py`, and `scripts/native-guard.sh` automatically forward to the installed `agent-message/scripts/*` counterpart (checking sibling `../agent-message`, `~/.agents/skills/agent-message`, and the highest semver entry under `~/.claude/plugins/cache/daymade-skills/agent-message/`).
- **Cross-machine `network` preview retired**: The former experimental cross-machine pairing preview has been retired. For cross-machine or cross-user zero-trust agent messaging, use **Agent Use** (`https://useagent.app`).

Keep this compatibility package only for legacy hook paths or scripts that still reference `peer-message/scripts/*`; for all new invocations, load `agent-message` directly.
