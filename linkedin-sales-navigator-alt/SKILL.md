---
name: linkedin-sales-navigator-alt
description: >-
  Build targeted prospect lists by analyzing LinkedIn profiles, extracting job
  titles, companies, locations, and recent activity. Identifies decision-makers,
  tracks job changes for warm outreach, and enriches contact data. Use when
  users need to find prospects, build lead lists, or track decision-maker
  movements.
author: OneWave-AI
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/OneWave-AI/claude-skills/tree/57e9c62bc97c0e941c79811f2a460bcb109bfa72/linkedin-sales-navigator-alt
category: business
category_name: Business Operations
category_name_zh: 商业运营
tags:
  - linkedin
  - sales
  - navigator
  - alt
examples:
  - Use linkedin sales navigator alt for this task
  - Help me apply linkedin sales navigator alt to my current project
name_zh: 领英潜客挖掘器
description_zh: 分析领英档案提取职位与公司信息，识别决策人、追踪跳槽动态并补全精准潜客名单。
examples_zh:
  - 使用领英潜客挖掘器完成此任务
  - 帮我将领英潜客挖掘器应用到当前项目中
---

# LinkedIn Sales Navigator Alternative

Find and qualify prospects on LinkedIn without expensive subscriptions, using only publicly available information.

## Contents

- `references/output-template.md` — full prospect-list Markdown structure and section layout
- `references/campaigns.md` — segmented campaign playbooks (new-in-role, account-based, event follow-up)
- `references/tools-and-export.md` — contact-finding methods, tool stack, CSV/CRM export formats
- `references/examples.md` — trigger phrases, example request, best practices

## Compliance

Work only with publicly available information and respect LinkedIn's Terms of Service. Encourage official LinkedIn tools where appropriate. Aggregate public data for legitimate business development only.

## Workflow

1. **Define the Ideal Customer Profile (ICP).** Capture industry/sector, company size (employees, revenue), geography, tech stack, and funding stage.

2. **Identify decision-maker personas.** Map the primary buyer, influencers, the economic buyer (budget holder), and the technical buyer (evaluation team).

3. **Build the search strategy.** Set job-title patterns, company criteria, location filters, seniority level, and description keywords. Choose a list-building approach: account-based, role-based, industry-based, event-based (job changes, funding rounds), or geography-based.

4. **Collect and enrich data (public info only).** Compile name, title, company, size, location, industry, public activity, and shared connections. Verify company details, find contact information, add personalization context, and score lead quality. See `references/tools-and-export.md` for discovery and verification methods.

5. **Prioritize and segment.** Tag hot leads (recent job changes), warm leads (shared connections), and cold leads (no prior contact). Group by account for campaigns.

6. **Deliver the prospect list.** Format the output per `references/output-template.md`, attach relevant campaign playbooks from `references/campaigns.md`, and provide export-ready data per `references/tools-and-export.md`.

Deliver a targeted, researched set of qualified prospects with personalization context — not just a list of names. See `references/examples.md` for trigger phrases and best practices.
