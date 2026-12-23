---
name: ar-resume
name_ar: "ar-resume"
description: >-
  Use for /ar-resume, or to continue a paused autoresearch experiment from its
  branch and results history.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - ar
  - resume
examples:
  - Use ar resume for this task
  - Help me apply ar resume to my current project
name_zh: "恢复自动研究实验"
description_ar: "يُستخدم للأمر /ar-resume، أو لاستئناف تجربة بحث آلي متوقفة من فرعها وسجل نتائجها."
description_zh: >-
  通过 /ar-resume 从分支和结果历史中恢复已暂停或中断的自动研究实验，读取全部历史并汇总当前状态，再选择继续循环或单轮执行。
examples_zh:
  - "上次自动研究实验中断了，帮我恢复并看看现在的进度"
  - "列出所有自动研究实验的状态，我要继续跑昨天暂停的那个"
examples_ar:
  - "استخدم ar-resume لهذه المهمة"
  - "ساعدني في تطبيق ar-resume على مشروعي الحالي"
---

# /ar-resume — Resume Experiment

Resume a paused or context-limited experiment. Reads all history and continues where you left off.

## Usage

```
/ar-resume                                  # List experiments, let user pick
/ar-resume engineering/api-speed            # Resume specific experiment
```

## What It Does

### Step 1: List experiments if needed

If no experiment specified:

```bash
python {skill_path}/scripts/setup_experiment.py --list
```

Show status for each (active/paused/done based on results.tsv age). Let user pick.

### Step 2: Load full context

```bash
# Checkout the experiment branch
git checkout autoresearch/{domain}/{name}

# Read config
cat .autoresearch/{domain}/{name}/config.cfg

# Read strategy
cat .autoresearch/{domain}/{name}/program.md

# Read full results history
cat .autoresearch/{domain}/{name}/results.tsv

# Read recent git log for the branch
git log --oneline -20
```

### Step 3: Report current state

Summarize for the user:

```
Resuming: engineering/api-speed
  Target: src/api/search.py
  Metric: p50_ms (lower is better)
  Experiments: 23 total — 8 kept, 12 discarded, 3 crashed
  Best: 185ms (-42% from baseline of 320ms)
  Last experiment: "added response caching" → KEEP (185ms)

  Recent patterns:
  - Caching changes: 3 kept, 1 discarded (consistently helpful)
  - Algorithm changes: 2 discarded, 1 crashed (high risk, low reward so far)
  - I/O optimization: 2 kept (promising direction)
```

### Step 4: Ask next action

```
How would you like to continue?
  1. Single iteration (/ar-run)  — I'll make one change and evaluate
  2. Start a loop (/ar-loop)     — Autonomous with scheduled interval
  3. Just show me the results    — I'll review and decide
```

If the user picks loop, hand off to `/ar-loop` with the experiment pre-selected.
If single, hand off to `/ar-run`.
