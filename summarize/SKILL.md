---
name: summarize
name_ar: "التلخيص"
name_zh: "内容摘要转写"
description_ar: "لخّص أو فرّغ عناوين URL وفيديوهات YouTube والفيديوهات والبودكاست والمقالات والنصوص المفرّغة وملفات PDF والملفات المحلية."
description: Summarize or transcribe URLs, YouTube/videos, podcasts, articles, transcripts, PDFs, and local files.
description_zh: "用快速 CLI 摘要或转写 URL、YouTube/视频、播客、文章、转写稿、PDF 与本地文件。需要快速提炼内容要点时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Summarize this YouTube video"
  - "Summarize this PDF report"
examples_zh:
  - "总结一下这个 YouTube 视频"
  - "把这份 PDF 报告摘要一下"
examples_ar:
  - "لخّص فيديو YouTube هذا"
  - "لخّص تقرير PDF هذا"
author: OpenClaw
version: 1.0.0
tags:
  - summarize
  - development
  - openclaw
license: MIT
---

# Summarize

Fast CLI to summarize URLs, local files, and YouTube links.

## When to use (trigger phrases)

Use this skill immediately when the user asks any of:

- "use summarize.sh"
- "what's this link/video about?"
- "summarize this URL/article"
- "transcribe this YouTube/video" (best-effort transcript extraction; no `yt-dlp` needed)

## Quick start

```bash
summarize "https://example.com"
summarize "/path/to/file.pdf"
summarize "https://youtu.be/dQw4w9WgXcQ" --youtube auto
```

## YouTube: summary vs transcript

Best-effort transcript (URLs only):

```bash
summarize "https://youtu.be/dQw4w9WgXcQ" --youtube auto --extract
```

For a long transcript, deliver the extracted text as a file or in labeled sections. Do not substitute a summary for a requested transcript.

## Model + keys

Set the API key for your chosen provider:

- OpenAI: `OPENAI_API_KEY`
- Anthropic: `ANTHROPIC_API_KEY`
- xAI: `XAI_API_KEY`
- Google: `GEMINI_API_KEY` (aliases: `GOOGLE_GENERATIVE_AI_API_KEY`, `GOOGLE_API_KEY`)

Default model is `auto`; config may choose the provider/model.

## Useful flags

- `--length short|medium|long|xl|xxl|<chars>`
- `--max-output-tokens <count>`
- `--extract` (print extracted content, no LLM summary)
- `--json` (machine readable)
- `--firecrawl auto|off|always` (fallback extraction)
- `--youtube auto` (Apify fallback if `APIFY_API_TOKEN` set)

## Config

Optional config file: `~/.summarize/config.json`

```json
{ "model": "openai/gpt-5.2" }
```

Optional services:

- `FIRECRAWL_API_KEY` for blocked sites
- `APIFY_API_TOKEN` for YouTube fallback
