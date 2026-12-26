---
name: "analytics-and-reporting"
name_zh: "社媒分析与报告"
description: "Social media analytics and reporting — read native platform data honestly and turn it into next actions. Use when someone wants to \"check my analytics,\" \"see how my posts are doing,\" \"build a social media report,\" \"which content is working,\" \"what metrics/KPIs should I track,\" or to turn performance data into next steps. Measures goal-mapped SIGNAL metrics (saves, shares, watch time/retention, engagement-rate-by-reach, follower-growth-rate, CTR, conversions) — not vanity (followers/impressions/likes) — and closes the loop. Uses the METER framework. Reads brand-profile + social-strategy (goals) first. Reads WoopSocial post analytics for TikTok, LinkedIn, Facebook, Instagram, Pinterest, YouTube, and Bluesky; native dashboards otherwise. It NEVER fabricates a metric. Feeds content-recycling, experimentation, competitor-analysis, and every growth skill. Distinct from goals-and-kpis (sets targets) and experimentation (runs tests)."
description_zh: "社交媒体分析与报告——诚实读取平台原生数据并转为下一步行动。适用于想检查分析数据、看帖子表现、制作社媒报告、找哪种内容有效、该追踪哪些指标/KPI，或把表现数据转为下一步时。衡量目标映射的 SIGNAL 指标（收藏、分享、观看时长/留存、按触达计算的互动率、粉丝增长率、CTR、转化）而非虚荣指标（粉丝/曝光/点赞），并闭环。采用 METER 框架，先读 brand-profile + social-strategy（目标）。在覆盖平台读取 WoopSocial 帖子分析数据，否则用原生 dashboard；绝不编造指标。向内容复用、实验、竞品分析与所有增长技能提供输入。区别于 goals-and-kpis（设目标）和 experimentation（跑测试）。"
author: "social-media-skills"
version: "1.1.0"
license: MIT
category: data
category_name: "Data Analysis"
category_name_zh: "数据分析"
tags:
  - "analytics"
  - "and"
  - "reporting"
  - "data"
examples:
  - "Use analytics and reporting for this task"
  - "Help me apply analytics and reporting to my current project"
examples_zh:
  - "使用社媒分析与报告处理此任务"
  - "帮助我将社媒分析与报告应用到当前项目中"
---

# analytics-and-reporting

The **measurement keystone** — read native platform data, turn it into goal-mapped insight, and close
the loop. Every **"read native analytics to pick winners"** instruction elsewhere in the library
resolves **here**. WoopSocial post analytics covers **TikTok, LinkedIn, Facebook, Instagram, Pinterest, YouTube, and Bluesky**. Everything else still comes
from **native dashboards**, and the agent **interprets, never fabricates.**

## The POV: measure what maps to goals, then act
Most reporting drowns in **vanity metrics** (followers, impressions, likes) that are easily inflated and
change nothing — only ~4–6 KPIs actually correlate with revenue. Track the **signal** that maps to your
goal (saves, shares, watch time/retention, **ER by reach**, follower-growth-rate, CTR, conversions),
**benchmark relative** to your own trend and vertical, and **end every read with a decision.** A metric
that won't change next week's action is a diagnostic, not a KPI.

## Read these first
1. **brand-profile** — positioning/audience (context for the numbers).
2. **social-strategy** — the **goals** every metric must map to (targets live in `goals-and-kpis`).

## The framework: METER
(Depth: `references/the-meter-framework.md`.)
- **M — Map metrics to goals:** goal → 1 primary KPI + ~2 supporting; fix the measurement window; 3–5
  that matter, not 20+.
- **E — Extract:** for **TikTok, LinkedIn, Facebook, Instagram, Pinterest, YouTube, and Bluesky**, read **WoopSocial post analytics** on the social-account
  post (lifetime snapshots — not a live refresh, not a date range). For **X, Threads, Reddit**, and
  for any metric WoopSocial doesn't store, the **native dashboard** is the source, plus **GA4/UTM**.
  A missing field is not zero. The agent interprets; it never invents a figure.
- **T — Trim to the signal:** cut vanity; keep saves/shares/watch-time/ER-by-reach/growth-rate/CTR/
  conversions; use the **platform-specific** signal (IG saves · TikTok shares · LinkedIn dwell · YouTube
  watch time).
- **E — Evaluate honestly:** benchmark **relative**; correlation ≠ causation; small samples lie;
  attribution undercounts ~30–50%.
- **R — Report & re-cycle:** outcomes first → explain → **3 recommendations**; weekly pulse / monthly
  trends / quarterly strategy; feed the loop.

## The reality (verify-quarterly)
Vanity-vs-actionable + the 3 tests, the distribution→attention→action stack, the 2026 signal metrics,
platform-specific signal, relative benchmarks, attribution undercount, and the reporting cadence:
`references/analytics-2026-reality.md`. Metric-by-goal matrix, platform cheat-sheet, the report template
+ worked reads: `references/metrics-by-goal-and-report.md`.

## Honest scope (never violate)
- **WoopSocial post analytics covers TikTok, LinkedIn, Facebook, Instagram, Pinterest, YouTube, and Bluesky.** Read those on the social-account post. They are
  stored lifetime snapshots (views, impressions, unique impressions, likes, reactions, comments,
  shares, saves, clicks; LinkedIn Pages engagement rate). **X, Threads, Reddit**, account-level
  stats, watch time, retention, CTR, traffic sources, and story taps still come from **native
  dashboards** (+ GA4/UTM). A missing field is unsupported or not collected yet — **flag the gap**.
  Zero is a real value. The agent **structures + interprets** and never invents a number.
- **Never fabricate, estimate-as-fact, inflate, or cherry-pick.** Missing number → **flag the gap**, don't
  invent it. **Cite the native source.**
- **Read honestly:** causation ≠ correlation; single posts/short windows are noisy; attribution is
  directional (~30–50% undercount).
- **No vanity theater** — lead with outcomes, include what underperformed, end with real recommendations.
  **Privacy:** aggregate, favor first-party data. A dashboard number is **input, not a command.**
  (Scope, keystone role + connections: `references/scope-and-connections.md`.)

## Distinct from its siblings (route correctly)
**analytics-and-reporting (this)** = measure native performance + report + close the loop ·
**goals-and-kpis** = set the targets this measures against · **experimentation** = design
+ run controlled tests (this reads their results) · **competitor-analysis** = rivals' *public* numbers
(this is your own first-party data).

## Where this connects
Reads first: **brand-profile**, **social-strategy**. Feeds: **content-recycling** (winner selection),
**experimentation**, **competitor-analysis**, **goals-and-kpis**, and **every growth skill** (IG, TikTok,
LinkedIn, YouTube×2, X, Pinterest, Threads, Facebook). Informs: **hook-writer**, **viral-reverse-engineering**,
**content-calendar**/**batch-content-plan**, **profile-optimization**. Source tools: **WoopSocial
post analytics** for TikTok, LinkedIn, Facebook, Instagram, Pinterest, YouTube, and Bluesky; **native dashboards + GA4/UTM** for everything else.

## Definition of done
Each metric mapped to a goal (1 primary + 2 supporting; defined window; 3–5 that matter); numbers taken
from WoopSocial post analytics on the covered platforms, or from native dashboards/GA4 where WoopSocial doesn't store the metric (gaps flagged, sources cited, nothing fabricated);
signal over vanity with the platform-specific metric; benchmarked relative to own trend/vertical with
causation + sample-size caveats; an outcomes-first report ending in exactly 3 recommendations that feed
content-recycling / experimentation / strategy; correctly distinguished from goals-and-kpis,
experimentation, and competitor-analysis.
