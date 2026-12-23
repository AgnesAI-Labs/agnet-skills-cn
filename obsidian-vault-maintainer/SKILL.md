---
name: obsidian-vault-maintainer
name_ar: "صيانة خزائن Obsidian"
name_zh: "Obsidian 库维护"
description_ar: "حافظ على خزنة wiki ذاكرة صديقة لـ Obsidian مع wikilinks وfrontmatter ووعي بـ Obsidian CLI الرسمي."
description: Maintain an Obsidian-friendly memory wiki vault with wikilinks, frontmatter, and official Obsidian CLI awareness.
description_zh: "维护对 Obsidian 友好的记忆 wiki 库：wikilink、frontmatter 与官方 CLI 感知，先跑 wiki status 确认库模式与 CLI 可用性。要让 wiki 和 Obsidian 无缝协作时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
examples:
  - "Keep our wiki Obsidian-friendly"
  - "Fix the wikilinks and frontmatter"
examples_zh:
  - "让我们的 wiki 兼容 Obsidian"
  - "修一下 wikilink 和 frontmatter"
examples_ar:
  - "أبقِ الويكي لدينا صديقًا لـ Obsidian"
  - "أصلح wikilinks وfrontmatter"
author: OpenClaw
version: 1.0.0
tags:
  - obsidian
  - vault
  - maintainer
  - productivity
  - openclaw
license: MIT
---

Use this skill when the memory-wiki vault render mode is `obsidian` or the user wants the wiki to play nicely with Obsidian.

- Start from `openclaw wiki status` to confirm the vault mode and whether the official Obsidian CLI is available.
- Use `openclaw wiki obsidian status` before shelling out, then prefer the dedicated helpers like `openclaw wiki obsidian search`, `openclaw wiki obsidian open`, `openclaw wiki obsidian command`, and `openclaw wiki obsidian daily`.
- Prefer `[[Wikilinks]]`, stable filenames, and frontmatter that works with Obsidian dashboards and Dataview-style queries.
- Keep generated sections repeatable so Obsidian users can safely add handwritten notes around them.
- If the official Obsidian CLI is enabled, check that it works before depending on it. Do not assume the app is installed, running, or configured.
- Pair renames with link repair.
