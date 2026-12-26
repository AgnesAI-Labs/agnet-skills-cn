---
name: "vcp-intraday-entry"
name_zh: "VCP Intraday 条目"
description: "Check a frozen daily VCP trade plan against completed US regular-session 5-minute bars and same-slot relative volume. Use for breakout alerts, paper review, or historical next-bar execution modeling; never submit orders."
description_zh: "根据已完成的美国常规交易时段 5 分钟柱线和同一时段相对交易量检查冻结的每日 VCP 交易计划。用于突破警报、论文审查或历史下一柱执行建模；从不提交订单。"
author: "tradermonty"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "vcp"
  - "intraday"
  - "entry"
  - "development"
examples:
  - "Use vcp intraday entry for this task"
  - "Help me apply vcp intraday entry to my current project"
examples_zh:
  - "使用VCP Intraday 条目处理此任务"
  - "帮助我将VCP Intraday 条目应用到当前项目中"
---

# VCP Intraday Entry

## Overview

Use `vcp-screener` to select candidates, `breakout-trade-planner` for structural levels and independent risk review, and this skill to assess one symbol-session snapshot. Treat the result as optional monitoring or paper review, not a default entry rule or an order-routing component. Require independent strategy evidence before recommending standard adoption; never submit orders.

## When to Use

- Check if an already-planned US breakout has closed above its pivot on sufficient same-slot volume.
- Explain why a candidate remains unconfirmed, is invalidated, or cannot be assessed.
- Replay the next-bar open as a historical execution proxy, without treating it as a live sale price or an actual fill.

## Prerequisites

- Python 3.11+ with `requirements.txt` installed. It pins `pandas-market-calendars==5.2.2`, which backs the vendored shared XNYS calendar (`scripts/_market_calendar.py`). If that package is missing, the CLI exits 2 with an install hint.
- A daily pivot, stop and price cap frozen between the previous regular close and today's regular open. Copy the raw `pivot_price`, not a buffered `signal_entry`; map `stop_loss_price` and `worst_entry` from the planner after reviewing their source timestamps. Do not import order templates.
- One normalized as-of snapshot from the same provider and price/share basis; see [input contract](references/input-contract.md). No API credentials, network, scheduler, broker, or automated position sizing are used by this skill.

## Workflow

1. Choose the mode before evaluating. Use `signal` for an offline snapshot and `replay` for historical next-open modeling. For `live`, use a trusted feed's offset-aware `as_of` (snapshot time) and `received_at` (receipt time); let the CLI check them against its wall clock. Verify finalized regular-session bars and never forward-fill missing data. Refresh after each eligible five-minute bar finalizes rather than reusing a schedule that can miss the next-bar expiry.
2. Run the check from this skill's directory:

   ```bash
   python3 -m pip install -r requirements.txt
   python3 scripts/check_vcp_intraday_entry.py --input snapshot.json
   python3 scripts/check_vcp_intraday_entry.py --input historical.json --mode replay --slippage-bps 20
   ```

3. Use the first qualifying regular-session bar only: previous close at/below pivot (first bar: its open), close strictly above, close in the upper 40% of range, same-slot volume at least 1.5× median of the preceding 20 full regular sessions. A stop touch before or in the signal bar takes precedence. Skip end-of-session signals without a next bar. Do not renew an expired signal by selecting a later bar from the same session.
4. For optional live monitoring use `--mode live --planner plan.json --screener scan.json --state-dir local-alert-state`. Require an actionable pre-breakout plan for the exact symbol and session, created before the open and matched to the original screener output. Carry forward only the frozen levels and timestamp, never an order template. Reuse one persistent claim directory across polls. Only `ALERT_READY` is a candidate for notification, not a delivery or trade approval; recheck the executable quote against the cap and obtain independent risk clearance. Never route offline `CONFIRMED` or `REPLAY_ELIGIBLE` as live alerts. Do not place, modify, or cancel orders.

5. If researching missing reference data, compare `--reference-policy strict` to `--reference-policy same_slot` in replay only; the CLI rejects `same_slot` in signal and live modes. Do not enable the relaxed comparison in live monitoring.

## Output Format

Read JSON from stdout; offline modes can also write a new file with `--output`. Report the status and reason and, where returned, the source, as-of, frozen levels, signal time and RVOL. Distinguish `WAIT`, `DATA_INSUFFICIENT`, `INVALIDATED`, `SKIP`, and `EXPIRED` from offline `CONFIRMED` and `REPLAY_ELIGIBLE`. In live mode report `STALE` and `DUPLICATE` as suppressed, not alerts. Malformed input returns exit 2 and `INVALID_INPUT` on stderr. A successful process exit is not a trade approval.

## Resources

- [Input contract and safeguards](references/input-contract.md)
- [Live mode and reference-policy audit](references/live-monitor.md)
- [Evidence, limitations and reviewer checklist](references/review-notes.md)
- `scripts/check_vcp_intraday_entry.py` — standalone CLI
