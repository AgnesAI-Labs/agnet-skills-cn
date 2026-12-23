---
name: autoreview
name_ar: "المراجعة التلقائية"
name_zh: "自动代码评审"
description_ar: "مراجعة كود منظمة عبر تثبيت مهارات الوكلاء المشترك OpenClaw."
description: Structured code review through the shared OpenClaw agent-skills installation.
description_zh: "通过共享的 OpenClaw agent-skills 安装执行结构化代码评审，读取已安装的标准 autoreview 技能后按其流程执行。需要自动评审代码时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Run an autoreview on this branch"
  - "Review my latest commit automatically"
examples_zh:
  - "对这个分支跑一次自动评审"
  - "自动评审一下我最新的提交"
examples_ar:
  - "شغّل مراجعة تلقائية على هذا الفرع"
  - "راجع أحدث التزام لي تلقائيًا"
author: OpenClaw
version: 1.0.0
tags:
  - autoreview
  - development
  - openclaw
license: MIT
---

# Auto Review

Use the canonical [autoreview skill](https://github.com/openclaw/agent-skills/tree/main/skills/autoreview).
Read the complete installed `~/.agents/skills/autoreview/SKILL.md` and the references
it requires before reviewing. If installed at another operator-selected location,
use that installation. This repository entrypoint contains no review implementation.

If the skill is missing, reuse or clone `https://github.com/openclaw/agent-skills`
and run `python3 scripts/install-skills autoreview` from that checkout. On Windows,
use `python`; `--mode copy` is available when symlinks are unavailable.

Run the shared `scripts/autoreview` helper with Python from the repository being
reviewed, preserving its working directory. Follow this repository's review
requirements in addition to the canonical skill.

Keep shared fixes and instructions upstream in `openclaw/agent-skills`. Update
the shared checkout once for all symlinked consumers; reinstall copy-mode skills
after updating their source. Do not add repository-local helpers or test copies.
