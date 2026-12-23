---
name: universal-scraping-architect
name_ar: "معماري كشط البيانات الشامل"
description: >-
  Build a scraper or extractor for sites, PDFs or paginated APIs and validate
  the fields (Firecrawl or local Python). Load whenever the user wants data
  pulled from pages, files or an API, or a scraper broke.
author: alirezarezvani
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - universal
  - scraping
  - architect
examples:
  - Use universal scraping architect for this task
  - Help me apply universal scraping architect to my current project
name_zh: "通用数据抓取架构"
description_ar: "ابنِ كاشطاً أو مستخرجاً للمواقع أو ملفات PDF أو واجهات API ذات صفحات وتحقق من الحقول (باستخدام Firecrawl أو Python المحلي). يُحمَّل كلما أراد المستخدم استخراج بيانات من صفحات أو ملفات أو API، أو تعطّل الكاشط."
description_zh: >-
  为网站、PDF 或分页 API 设计稳健的数据抽取流水线，支持 Firecrawl API、本地 Python 和混合三种模式，并包含字段校验、路由选择和 token 预算控制。
examples_zh:
  - "帮我设计一个抓取电商商品页价格和库存的流水线，带字段校验"
  - "这个 PDF 报表解析脚本坏了，帮我改成更稳健的本地抽取流程"
examples_ar:
  - "استخدم معماري كشط البيانات الشامل لهذه المهمة"
  - "ساعدني في تطبيق معماري كشط البيانات الشامل على مشروعي الحالي"
---

# Universal Scraping Architect

Design complete, robust data-extraction pipelines with intelligent routing, validation, and token-budget tracking — not brittle one-off scripts.

**Dependency Notice:** BYOK (Bring Your Own Key) pattern for Firecrawl; API keys must only be loaded via environment variables. Per-script dependencies:

| Script | Dependencies | Exact CLI |
|---|---|---|
| `scripts/validate_extraction.py` | stdlib only | `python3 scripts/validate_extraction.py output.json --json` |
| `scripts/firecrawl_example.py` | `firecrawl`, `requests` (template; `--sample` runs offline) | `python3 scripts/firecrawl_example.py --sample` |
| `scripts/local_bs4_example.py` | `beautifulsoup4`, `pandas` (template; `--sample` runs offline) | `python3 scripts/local_bs4_example.py --sample` |

## Before Starting
**Check for context first:**
If `project-context.md` exists, read it before asking questions. Determine the target data format, scale of extraction, and deployment environment before writing any code.

## How This Skill Works

This skill supports 3 extraction modes based on intelligent routing:

### Mode 1: API-Driven (Firecrawl)
Use when the source is a public URL, heavily dynamic (JS/SPA), requires search-first discovery, or involves bulk crawling across a domain.
### Mode 2: Local Python (Traditional)
Use when extracting from local files (PDF, Excel, CSV), the data is private/sensitive, or the target is a simple static HTML page where Firecrawl is overkill.
### Mode 3: Hybrid Pipeline
Use when Firecrawl handles URL discovery/web extraction, but local Python (Pandas) is required to clean, normalize, and structure the output before saving.

## The Extraction Pipeline

When executing a scraping task, always follow this sequence:
1. **Route the Approach:** Explicitly state whether Firecrawl or Local Python is being used and why.
2. **Track Budgets:** Estimate Firecrawl API quotas or LLM token context limits before executing large jobs. 
3. **Extract Safely:** Implement checkpointing for multi-page jobs. Handle pagination and dynamic layouts gracefully. Start from the editable runner templates — `scripts/firecrawl_example.py` (Mode 1) or `scripts/local_bs4_example.py` (Mode 2); run each with `--sample` first to see the expected summary shape without network access.
4. **Validate & Clean:** Run `python3 scripts/validate_extraction.py extracted_output.json --json` on every extraction result before delivering it. It exits 0 only on `{"status": "ok"}`; `warning` (empty output) or `error` (malformed JSON) exit 1 — fix and re-extract, never ship unvalidated data. Beyond this structural gate, also check required fields and duplicates against the pipeline spec before delivering.
5. **Format:** Default to CSV for tabular data, JSON for nested structures, and Markdown for clean text.

## Proactive Triggers

Surface these issues WITHOUT being asked when you notice them in context:
- **Hardcoded API Keys** → Flag immediately and rewrite to use `os.getenv('FIRECRAWL_API_KEY')`.
- **Private Data Leakage** → If the user asks to send local, sensitive files to an external API, flag the privacy risk and suggest Mode 2 (Local Python).
- **Missing Pagination** → If the target implies hundreds of records but no pagination logic is requested, flag it and add checkpointing.

## Output Artifacts

| When you ask for... | You get... |
|---------------------|------------|
| "Scrape this site" | A fully validated Python extraction script with routing logic and error handling. |
| "Get data from this table" | A clean CSV/JSON dataset with a summary log of row counts and empty values. |
| "Crawl these docs" | A Markdown deliverable chunked for LLM token limits. |

## Anti-Patterns
- **Brittle Selectors:** Never use highly nested CSS selectors (e.g., `div > span > ul > li:nth-child(3)`). Use data attributes or robust structural anchors.
- **Ignoring Etiquette:** Never scrape without checking `robots.txt` or implementing sensible rate limits.
- **No Validation:** Never blindly write scraped data to a file without checking if the array is empty or missing critical keys.

## Related Skills
- **data-cleaning**: Use when the scraped data requires complex statistical normalization or deduplication.
- **browser-automation**: Use for highly interactive scraping requiring user emulation (clicks, logins) where Firecrawl is insufficient.

## More in this skill

Load these only when the task needs them.

- [references/firecrawl-technical-guide.md](references/firecrawl-technical-guide.md) — Firecrawl Technical Guide
- [references/local-extraction-patterns.md](references/local-extraction-patterns.md) — Local Extraction Patterns (BeautifulSoup + pandas)
- [references/scraping-ethics-security.md](references/scraping-ethics-security.md) — Scraping Ethics, Robots.txt, and Security
