---
name: goplaces
name_ar: "goplaces"
name_zh: "Google Places 查询"
description_ar: "استعلم Google Places للبحث النصي أو تفاصيل المكان أو الحل أو المراجعات أو JSON قابل للبرمجة عبر goplaces."
description: Query Google Places for text search, place details, resolve, reviews, or scriptable JSON via goplaces.
description_zh: "通过 goplaces CLI 查询新版 Google Places API：文本搜索、地点详情、地址解析、评论，脚本用 --json 输出。需要查询地点信息时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Find coffee shops near this address"
  - "Get the details and reviews for this place"
examples_zh:
  - "查一下这个地址附近的咖啡店"
  - "拿一下这个地点的详情和评论"
examples_ar:
  - "ابحث عن مقاهٍ قريبة من هذا العنوان"
  - "احصل على تفاصيل هذا المكان ومراجعاته"
author: OpenClaw
version: 1.0.0
tags:
  - goplaces
  - development
  - openclaw
license: MIT
---

# goplaces

Modern Google Places API (New) CLI. Human output by default, `--json` for scripts.

Install

- Homebrew: `brew install steipete/tap/goplaces`

Config

- `GOOGLE_PLACES_API_KEY` required.
- Optional: `GOOGLE_PLACES_BASE_URL` for testing/proxying.

Common commands

- Search: `goplaces search "coffee" --open-now --min-rating 4 --limit 5`
- Bias: `goplaces search "pizza" --lat 40.8 --lng -73.9 --radius-m 3000`
- Pagination: `goplaces search "pizza" --page-token "NEXT_PAGE_TOKEN"`
- Resolve: `goplaces resolve "Soho, London" --limit 5`
- Details: `goplaces details <place_id> --reviews`
- JSON: `goplaces search "sushi" --json`

Notes

- `--no-color` or `NO_COLOR` disables ANSI color.
- Price levels: 0..4 (free -> very expensive).
- Type filter sends only the first `--type` value (API accepts one).
