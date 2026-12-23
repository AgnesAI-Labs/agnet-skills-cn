---
name: meme-maker
name_ar: "صانع الميمات"
name_zh: "梗图制作"
description_ar: "ابحث عن قوالب الميمات، واقترح التنسيقات، وأنشئ صور ميمات محلية أو مستضافة."
description: Search meme templates, suggest formats, and generate local or hosted image memes.
description_zh: "搜索梗图模板、推荐合适的格式，并生成保存到本地或托管成链接的梗图，模板注册表不捆绑版权图。想做梗图时使用。"
category: creative
category_name: "Design & Creative"
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
examples:
  - "Make a meme from this template"
  - "Suggest a meme format for this joke"
examples_zh:
  - "用这个模板做一张梗图"
  - "给这个段子推荐一个梗图格式"
examples_ar:
  - "اصنع ميمًا من هذا القالب"
  - "اقترح تنسيق ميم لهذه النكتة"
author: OpenClaw
version: 1.0.0
tags:
  - meme
  - maker
  - creative
  - openclaw
license: MIT
---

# Meme Maker

Create meme drafts from a curated template registry without bundling copyrighted template images.

Quick start

- Search: `{baseDir}/scripts/meme.mjs search "bad choice"`
- Suggest: `{baseDir}/scripts/meme.mjs suggest "slow python image scripts"`
- Local SVG: `{baseDir}/scripts/meme.mjs render drake --text "Repeated downloads" --text "Cached templates" --out /tmp/meme.svg`
- Local PNG: `{baseDir}/scripts/meme.mjs render drake --text "Maybe API" --text "Local render" --out /tmp/meme.png`
- Imgflip hosted: `{baseDir}/scripts/meme.mjs render drake --service imgflip --text "before" --text "after"`

Modes

- `local` is default. It downloads template images from their source URL with a browser-like user agent, caches them under the user cache dir, embeds the image in an SVG, and writes SVG. If `--out` ends in `.png`, it renders through an isolated headless browser using OpenClaw's Playwright support. PNG output requires Playwright's Chromium or an installed Google Chrome; SVG output needs no browser.
- `imgflip` calls Imgflip `caption_image` and prints the hosted URL. It requires `IMGFLIP_USER` and `IMGFLIP_PASS` unless supplied via `--username` and `--password`.

Commands

- `list [--json]`: list the built-in curated templates.
- `search <query> [--json]`: search template names, aliases, tags, and use cases.
- `suggest <topic> [--limit N] [--json]`: rank templates for the topic.
- `render <template> --text TEXT ... [--out PATH] [--service local|imgflip]`: generate a meme.
- `refresh [--limit N] [--json]`: fetch current Imgflip top templates for research; do not overwrite the curated registry automatically.

Template registry

- Read `{baseDir}/references/templates.json` for the curated 20-template registry.
- Each entry includes Imgflip metadata, Know Your Meme link, aliases, tags, fields, and local text placement boxes.
- Prefer `suggest` first when the user describes a joke but does not know the format.

Hygiene

- Do not ship template image files in the skill.
- Do not use shared or hardcoded Imgflip credentials.
- Keep Know Your Meme lookups out of the render hot path; use KYM links for explanation/provenance only.
- If PNG output fails because the browser is unavailable, use `--out meme.svg` (or another `.svg` path). Do not `npm install` packages into the skill directory or the OpenClaw tree to enable PNG.
