---
name: support-ops
name_ar: "عمليات الدعم"
description: >-
  Use for any customer support operations question - SLA attainment and breaches
  (first response, resolution, business hours, weekends, tickets about to
  breach), how many agents to schedule per hour for a phone, chat or email queue
  and where the roster is short (Erlang C, service level, handle time,
  shrinkage, occupancy, backlog), or which ticket topics to deflect with
  help-center articles, automate with macros or fix as product bugs. Works from
  a helpdesk ticket export with stdlib scripts.
author: alirezarezvani
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - support
  - ops
examples:
  - Use support ops for this task
  - Help me apply support ops to my current project
name_zh: "客服运营分析"
description_ar: "استخدمه لأي سؤال عن عمليات دعم العملاء — تحقيق اتفاقيات مستوى الخدمة والانتهاكات (الرد الأول، الحل، ساعات العمل، عطلات نهاية الأسبوع، التذاكر التي أوشكت على الانتهاك)، أو كم موظفًا يجب جدولتهم في الساعة لطابور هاتف أو دردشة أو بريد إلكتروني وأين تضعف الجدولة (Erlang C، مستوى الخدمة، زمن المعالجة، التقلّص، الإشغال، التراكم)، أو أي موضوعات تذاكر تُصرَف بمقالات مركز المساعدة أو تُؤتمت بماكرو أو تُصلح كأخطاء منتج. يعمل من تصدير تذاكر مكتب الدعم بسكربتات المكتبة القياسية."
description_zh: >-
  基于客服工单导出数据用标准库脚本计算 SLA 达成率与违约风险，用 Erlang C 测算电话、聊天、邮件排队所需人力，并区分可用帮助文章分流或需产品修复的工单主题。
examples_zh:
  - "分析这份工单导出，看看哪些高优先级工单即将超出 SLA"
  - "根据每小时来电量和平均处理时长，计算下周日班需要排多少客服"
examples_ar:
  - "استخدم عمليات الدعم لهذه المهمة"
  - "ساعدني في تطبيق عمليات الدعم على مشروعي الحالي"
---

# Support Ops

> **Portability:** 3 stdlib Python scripts over CSV/JSON you export from any helpdesk. No helpdesk API, no credentials.

Support teams usually argue from anecdotes: "we're swamped", "the SLA is
fine", "we need an FAQ". The ticket export settles each one. This skill
measures SLA attainment on the clock the contract actually uses, sizes the
team with queueing math instead of tickets-per-agent rules of thumb, and
separates topics an article can deflect from topics only a product fix will.

## Workflow

```bash
# 1 - Are we keeping the promise? What breaches next?
python scripts/sla_check.py --tickets tickets.csv --policy sla_policy.json
# 2 - How many people, when?
python scripts/staffing_plan.py --mode live --intervals volumes.csv --aht 420 --concurrency 2
python scripts/staffing_plan.py --mode async --arrivals 30 --aht 600 --backlog 120
# 3 - Which contact reasons should stop reaching agents?
python scripts/deflection_finder.py --tickets tickets.csv
```

**Step 1** computes first-response and resolution attainment per priority on
business or calendar hours (holidays included), p50/p90, open tickets already
breached or due within `--risk-hours`, backlog age and reopen rate. Open
tickets past target count as misses.

**Step 2** uses Erlang C for phone and chat (service level, ASA, occupancy cap,
shrinkage, chat concurrency) and workload plus backlog drain for email. With a
`staffed` column it shows the gap per interval.

**Step 3** ranks the Pareto head of contact reasons and routes each one:
DEFLECT when one answer resolves most tickets and few reopen, AUTOMATE when
agents adapt a common answer, FIX_ROOT_CAUSE when tickets reopen or describe a
defect, REVIEW otherwise.

## Hard rules

- **Ask which clock the SLA runs on** (business or calendar, timezone, holidays) before reporting attainment. Never assume.
- **Open breaches count.** Never report attainment on closed tickets only.
- **Run `sla_check.py`, don't count hours by hand.** Business-hours arithmetic across evenings and weekends is where manual counts go wrong. Name each breached and at-risk ticket with the time left, and say when a clock started later than the ticket (after hours, weekend).
- **Staff to the interval, not the day.** A daily average hides the 11:00 peak.
- **Headcount and hiring order belong to capacity-planner** (business-operations). This skill schedules the agents you have, interval by interval.
- **Never write an article for a defect.** FIX_ROOT_CAUSE goes to engineering with ticket count and hours.
- **Deflection savings are an upper bound** until contact rate for the topic is measured after launch.
- **State every default** (attainment target, service level, shrinkage, occupancy cap, concurrency, Pareto cut).

## Report

Answer in the reply, not only in a file, and never edit the user's input files.
Show the working a reviewer would check: the load in Erlangs (arrivals x AHT /
3600), the agent count one below the answer and the service level it misses
with, scheduled = on line / (1 - shrinkage), and for each breached or at-risk
ticket the time used, the time left and when its clock started (a ticket that
arrives after hours or on a weekend starts at the next opening).

## Scripts

| Script | Role | Exit codes |
|---|---|---|
| `scripts/sla_check.py` | Attainment, p50/p90, breached and at-risk open tickets, backlog age, reopens | 0 ok · 2 at risk / below target · 3 bad input · 4 open breaches |
| `scripts/staffing_plan.py` | Agents on line and scheduled per interval, roster gap | 0 ok · 2 roster short · 3 bad input |
| `scripts/deflection_finder.py` | Pareto of contact reasons with DEFLECT / AUTOMATE / FIX_ROOT_CAUSE / REVIEW | 0 none · 2 candidates · 3 bad input |

All support `--help`, `--sample` and `--output json` (`--format` is an alias).

## References and assets

- [`references/sla_design_and_measurement.md`](references/sla_design_and_measurement.md): metrics, clocks, setting targets (5 sources)
- [`references/staffing_and_erlang_c.md`](references/staffing_and_erlang_c.md): the model, its gaps, defaults (5 sources)
- [`references/deflection_and_kcs.md`](references/deflection_and_kcs.md): deflect vs automate vs fix, KCS, honest savings claims (5 sources)
- [`assets/sla_policy.example.json`](assets/sla_policy.example.json), [`assets/tickets.example.csv`](assets/tickets.example.csv), [`assets/intervals.example.csv`](assets/intervals.example.csv)
