---
name: "event-edge-miner"
name_zh: "事件优势挖掘器"
description: "Measure post-earnings drift against same-industry peers from historical release timestamps, first prints, prior consensus vintages and a checked equity panel. Use for E01–E03 earnings surprise research, muted or contrary reactions, busy reporting days, delayed execution and matched event studies. Offline research only."
description_zh: "基于历史财报发布时间戳、首次数据、历史一致预期版本和经过校验的股票面板，衡量业绩发布后相对同行业同行的漂移。适用于 E01–E03 业绩超预期研究、反应平淡或反向、财报密集发布日、延迟执行以及配对事件研究。仅限离线研究。"
author: "tradermonty"
version: "1.0.0"
license: MIT
category: lifestyle
category_name: "Life Services"
category_name_zh: "生活服务"
tags:
  - "event"
  - "edge"
  - "miner"
  - "lifestyle"
examples:
  - "Use event edge miner for this task"
  - "Help me apply event edge miner to my current project"
examples_zh:
  - "使用活动边缘矿工处理此任务"
  - "帮助我将活动边缘矿工应用到当前项目中"
---

# Event Edge Miner

Compare subsequent returns after earnings releases with the same initial surprise
direction but different closing reactions. Report the first close
relative to the prior close. This skill does not issue trades.

## Prerequisites

Use Python 3.11+ and the IANA timezone database. No credentials required.
Read [study design](references/methodology.md) and the fictional
[event file](assets/events.json). Prepare a dated research_panel 1.0 snapshot
with actual close_at timestamps in the calendar before checking it with
data-quality-checker. Record the approved check_hash independently.

## Workflow

Freeze the feed, dates, price basis, hypotheses and controls. Use the original
releases and contemporaneous consensus. If these are missing, stop and explain
the gap. Never infer surprises from price changes. Run from the skill directory
with actual paths and the approved hash.

```bash
python3 scripts/mine_events.py --manifest panel/manifest.json --report panel/check.json --check-hash "$CHECK_HASH" --events events.json
```

## Output

Read stdout JSON. Exit 0 means research diagnostics, 1 means insufficient
measurable outcomes, 2 means invalid inputs with details on stderr.
Report event exclusions, missing revenue, unclassified warm-up periods, date
counts and censored windows before interpreting any averages. Compare E01
against its industry peers, E02 against E01 with known revenue and E03 against
ordinary E01 dates. Inspect muted and contrary reactions separately. Compare
pre-market (before_open) and after-hours (after_close) groups at equal horizons
and costs. Keep non_session releases separate. Compare the one-session delay
and cost stresses. Keep exploratory findings and
independent validation separate. Answer in the user's language.
