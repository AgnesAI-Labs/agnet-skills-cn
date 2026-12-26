---
name: "ebay-review-checker"
name_zh: "《eBay》评论真实性检查"
description: "eBay review and feedback authenticity analyzer. Detect fake reviews, suspicious seller feedback patterns, and buyer manipulation. Includes time clustering detection, content similarity analysis, and eBay-specific red flag identification. No API key required."
description_zh: "eBay 评论与反馈真实性分析工具：检测假评论、可疑卖家反馈模式与买家操纵，包含时间聚集检测、内容相似度分析与 eBay 专属红旗识别。无需 API key。"
author: "nexscope-ai"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "ebay"
  - "review"
  - "checker"
  - "development"
examples:
  - "Use ebay review checker for this task"
  - "Help me apply ebay review checker to my current project"
examples_zh:
  - "使用《eBay》评论真实性检查处理此任务"
  - "帮助我将《eBay》评论真实性检查应用到当前项目中"
---

# eBay Review Checker 🔍

Review and feedback authenticity analyzer for eBay — detect fake reviews, suspicious patterns, and feedback manipulation.

## Installation

```bash
npx skills add nexscope-ai/eCommerce-Skills --skill ebay-review-checker -g
```

## Features

- **Seller Feedback Analysis** — Analyze seller feedback authenticity
- **Buyer Feedback Patterns** — Detect suspicious buyer behavior
- **eBay-specific Red Flags** — Platform-specific warning signs
- **Progressive Analysis** — More data = deeper insights

## eBay-Specific Detection

| Signal | Description |
|--------|-------------|
| Feedback timing | Clustered feedback in short periods |
| Generic comments | "A+++" or "Great seller" patterns |
| Account age | New accounts leaving multiple feedbacks |
| Transaction patterns | Unusual buying/selling patterns |

## Risk Levels

| Score | Level | Description |
|-------|-------|-------------|
| 70-100 | ✅ Low Risk | Feedback appears authentic |
| 50-69 | ⚠️ Medium Risk | Some concerns found |
| 30-49 | 🔴 High Risk | Multiple red flags |
| 0-29 | 💀 Critical | Likely manipulated feedback |

## Usage

### Paste Feedback

```
Check this seller feedback:

Positive - Great seller, fast shipping! A+++
Positive - Excellent transaction, thank you!
Positive - Perfect! Would buy again.
Negative - Item never arrived.
```

### JSON Input

```bash
python3 scripts/analyzer.py '[
  {"content": "A+++ seller!", "rating": "positive", "date": "2024-01-15"},
  {"content": "Fast shipping", "rating": "positive", "date": "2024-01-15"}
]'
```

## Output Example

```
📊 eBay Feedback Authenticity Report

Seller: example_seller
Feedback Count: 50
Analysis Level: L3

━━━━━━━━━━━━━━━━━━━━━━━━

Authenticity Score: 72/100 ✅

Low Risk - Feedback appears authentic.

━━━━━━━━━━━━━━━━━━━━━━━━

Detection Results

✅ Time Clustering: Normal
⚠️ Generic Comments: 15% (slightly high)
✅ Account Diversity: Good
```

---

**Part of [Nexscope AI](https://www.nexscope.ai/?co-from=skill) — AI tools for e-commerce sellers.**
