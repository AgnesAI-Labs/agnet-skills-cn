---
name: "developer-pricing"
name_zh: "开发者工具定价"
description: "Use when designing developer-tool usage-based pricing, free-tier limits, open-core commercial boundaries, spending-cap predictability, or upgrade triggers. Not for pricing-page layout copy: use offer-page-brief."
description_zh: "适用于设计开发者工具按量计费、免费层限制、开源核心商业化边界、消费上限可预测性或升级触发点。不适用于定价页排版文案（用 offer-page-brief）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "developer"
  - "pricing"
  - "development"
examples:
  - "Use developer pricing for this task"
  - "Help me apply developer pricing to my current project"
examples_zh:
  - "使用开发者工具定价处理此任务"
  - "帮助我将开发者工具定价应用到当前项目中"
---

# Developer pricing

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Design predictable, transparent pricing models and free tiers for developer tools. Developers evaluate unit economics directly, resent surprise bills and artificial gates, and adopt tools they can run on real projects before paying. Every recommendation here stays read-only in chat, touches no billing or repository state, and invents no competitor figures or savings percentages.

## What you need

- `product` (required): what the tool does, its unit cost drivers (compute, storage, bandwidth, support), and delivery model (managed SaaS, self-hosted, or open core).
- `audience` (required): primary adopter and buyer segment (solo/hobbyist, startup team, or enterprise).
- `alternatives` (optional): confirmed competitor pricing or build-it-yourself baseline supplied by the user.

## Select the model and usage metric

Pick the commercial structure that fits the adoption motion:

| Model | Best fit | Caution |
|---|---|---|
| Permanent free tier | Self-serve developer tools and APIs | Needs clear growth limits instead of timers |
| Freemium | Hobbyist-to-team tools with clear pro features | Never cripple core developer workflows |
| Open core | Infrastructure and self-hosted platforms | Keep the open-source edition genuinely usable |
| Time-limited trial | High-touch enterprise evaluations only | Hurts self-serve developer evaluation |

For self-serve developer tools, prefer a permanent free tier over a 14-day or 30-day expiring trial. Select metered dimensions with direct, obvious cost correlation:

| Metric | Works well for | Breaks down when |
|---|---|---|
| API requests | Discrete request/response APIs | Streaming or persistent sockets |
| Compute time | Variable build or worker workloads | Idle provisioned instances still incur cost |
| Storage | Databases and artifact products | Short-lived caches or ephemeral state |
| Bandwidth | CDNs and asset delivery | Retry-heavy or failure-loop protocols |
| Monthly active users | User-facing auth and app tools | Machine-to-machine APIs |
| Seats | Shared team workflows | Solo developers or viral-growth apps |

Reject proprietary "compute units", compound multi-factor formulas, hidden multipliers (charging for retries, health checks, or cold-start warming), and metrics that punish viral growth on low-revenue free users.

## Design free-tier limits and open-core boundaries

Set free limits in the zone that lets a developer evaluate thoroughly, ship a real side project, and run small production workloads without payment. Base upgrades on project growth (requests, storage, team seats, retention), never inactivity timeouts or arbitrary multi-dimensional caps.

Keep table-stakes developer capabilities free: core APIs and SDKs, standard authentication, basic logs and monitoring, CI/CD integration, custom domains, and dev/test environments. Gate team collaboration (multi-seat roles, audit logs), higher throughput and dedicated infrastructure, and enterprise governance (SSO/SAML, SLAs, compliance certifications, priority support).

Free-tier users resent hidden penalties, so never throttle free performance secretly, never gate core evaluation behind a credit card, and never move existing free features behind a paywall without grandfathering active users. For open-core products, publish an explicit boundary between the permissive open-source core (self-hosted, community support) and commercial tiers (managed cloud, enterprise security, SLAs), avoiding sudden relicensing or commercializing community-contributed features.

## Guarantee cost predictability and non-intrusive upgrades

Give developers clear ways to forecast and cap spend before committing:

- Real-time visibility: current-period usage per resource, projected month-end spend, and a usage API alongside dashboard views.
- Threshold alerts: configurable warnings (such as 70%, 85%, 95%, and daily spike alerts) before hitting a quota or budget cap.
- Spending caps: hard stop (best for dev/sandbox), soft stop with alert and approval (best for production), or bounded burst allowance for temporary spikes.
- Itemized invoices: list unit quantities, unit rates, base platform fees, and applied credits rather than opaque lump-sum totals.

Design upgrade triggers around natural growth or maturity events (approaching quota, inviting an additional teammate, requiring a production SLA). Warn ahead of limits, explain why the trigger fired, offer non-punitive options (wait for reset, upgrade, or temporary launch burst), never block an in-flight workflow abruptly, and respect dismissed prompts.

Specify the pricing-breakdown requirements clearly (per-unit rates, typical workload cost example, concise tier comparison table, and FAQ answers on overages, spending caps, commercial use on free tier, and credit-card requirements), leaving final page layout and marketing copy to a dedicated page brief.

## What you hand back

A pricing model specification in chat containing: chosen commercial model and primary usage metrics (with rejected metric traps), free-tier limits and feature/open-core boundary, cost predictability controls (visibility, alerts, cap behavior, itemized invoice structure), contextual upgrade triggers, tier-table and FAQ requirements, and any missing unit-cost or competitor inputs needed to finalize rates.
