---
name: tmux
name_ar: "التحكم في جلسات tmux"
name_zh: "tmux 会话控制"
description_ar: "التحكم في جلسات وألواح tmux لواجهات CLI التفاعلية: السرد، والتقاط الإخراج، وإرسال المفاتيح، ولصق النص، ومراقبة المطالبات."
description: "Control tmux sessions/panes for interactive CLIs: list, capture output, send keys, paste text, monitor prompts."
description_zh: "控制已有的交互式 tmux 会话/窗格：列出会话、捕获输出、发送按键、粘贴文本与监听提示符；一次性命令用普通 shell，新的后台任务用后台执行。要操作交互式终端会话时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Send a command to the running tmux pane"
  - "Capture the output of that session"
examples_zh:
  - "往运行中的 tmux 窗格发个命令"
  - "把那个会话的输出抓下来"
examples_ar:
  - "أرسل أمرًا إلى لوح tmux قيد التشغيل"
  - "التقط إخراج تلك الجلسة"
author: OpenClaw
version: 1.0.0
tags:
  - tmux
  - development
  - openclaw
license: MIT
---

# tmux

Use for existing interactive tmux sessions. For one-shot commands, use normal shell. For new non-interactive background jobs, use background execution.

## Basics

```bash
tmux ls
tmux list-windows -t shared
tmux list-panes -t shared:0
tmux capture-pane -t shared:0.0 -p
tmux capture-pane -t shared:0.0 -p -S -
```

Target format: `session:window.pane`, e.g. `shared:0.0`.

## Send input

Literal text, then Enter:

```bash
tmux send-keys -t shared:0.0 -l -- "Please continue"
tmux send-keys -t shared:0.0 Enter
```

Special keys:

```bash
tmux send-keys -t shared:0.0 C-c
tmux send-keys -t shared:0.0 C-d
tmux send-keys -t shared:0.0 Escape
```

Use `-l --` for arbitrary text. Split text and Enter to avoid paste/newline surprises.

## Interactive sessions

Create a session only for an interactive terminal workflow, not a non-interactive background command.

```bash
tmux new-session -d -s worker
tmux rename-session -t old new
tmux kill-session -t worker
```

## Prompt checks

```bash
tmux capture-pane -t worker-3 -p | tail -20
tmux capture-pane -t worker-3 -p | rg "proceed|permission|Yes|No|❯"
```

Approve/select only when the prompt is understood:

```bash
tmux send-keys -t worker-3 -l -- "y"
tmux send-keys -t worker-3 Enter
```

## Helpers

- `scripts/find-sessions.sh`: discover sessions.
- `scripts/wait-for-text.sh`: wait until captured pane contents contain text on the default tmux server. For a custom socket, use `tmux -S <socket-path> capture-pane` on that server.

`wait-for-text.sh` searches echoed input and scrollback as well as process output. For command completion, use a unique marker whose full text is split across arguments in the command sent to tmux:

```bash
nonce="$(od -An -N8 -tx1 /dev/urandom | tr -d ' \n')"
marker="OPENCLAW_DONE_${nonce}"
tmux send-keys -t shared:0.0 -l -- "sleep 4; printf '%s%s\n' 'OPENCLAW_DONE_' '$nonce'"
tmux send-keys -t shared:0.0 Enter
scripts/wait-for-text.sh -t shared:0.0 -p "$marker" -F -T 30
```

The echoed command never contains the complete marker, and the nonce prevents an older completion line from matching.

## Notes

- `capture-pane -p` prints to stdout for scripts.
- `-S -` captures full scrollback.
- tmux sessions persist across SSH disconnects.
