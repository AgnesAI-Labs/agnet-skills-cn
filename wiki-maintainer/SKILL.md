---
name: wiki-maintainer
name_ar: "مشرف الويكي"
name_zh: "记忆 wiki 维护"
description_ar: "يدير خزانة ويكي الذاكرة الخاصة بـ OpenClaw بصفحات قابلة للتكرار، وكتل مُدارة، وتحديثات مدعومة بالمصادر."
description: Maintain the OpenClaw memory wiki vault with repeatable pages, managed blocks, and source-backed updates.
description_zh: "维护 OpenClaw 记忆 wiki 库：可复现的页面、托管区块与带来源的更新；先查 wiki_status 确认库模式与 Obsidian CLI 可用性，共享记忆工具可用时优先 memory_search。在记忆库里干活时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Maintain our memory wiki vault"
  - "Update this page with sourced facts"
examples_zh:
  - "维护一下我们的记忆 wiki"
  - "给这页补上带来源的信息"
examples_ar:
  - "أدر خزانة ويكي الذاكرة الخاصة بنا"
  - "حدّث هذه الصفحة بحقائق موثقة بالمصادر"
author: OpenClaw
version: 1.0.0
tags:
  - wiki
  - maintainer
  - development
  - openclaw
license: MIT
---

Use this skill when working inside a memory-wiki vault.

- Prefer `wiki_status` first when you need to understand the vault mode, path, or Obsidian CLI availability.
- Prefer `memory_search` with `corpus=all` when the shared memory tools are available and you want one recall pass across durable memory plus the compiled wiki.
- Use `wiki_search` to discover candidate pages when you want wiki-specific ranking/provenance, then `wiki_get` to inspect the exact page before editing or citing it. Verify contact data before use; generated people facts need source-class provenance.
- Use `wiki_apply` for narrow synthesis filing and metadata updates when a tool-level mutation is enough.
- Run `wiki_lint` after meaningful wiki updates so contradictions, provenance gaps, and open questions get surfaced before you trust the vault.
- Use `openclaw wiki ingest`, `openclaw wiki compile`, and `openclaw wiki lint` as the default maintenance loop.
- In `bridge` mode, run `openclaw wiki bridge import` before relying on search results if you need the latest public memory artifacts pulled in.
- In `unsafe-local` mode, use `openclaw wiki unsafe-local import` only when the user explicitly opted into private local path access.
- Keep generated sections inside managed markers. Do not overwrite human note blocks.
- Treat raw sources, memory artifacts, and daily notes as evidence. Do not let wiki pages become the only source of truth for new claims.
- Keep page identity stable. Favor updating existing entities and concepts over spawning duplicates with slightly different names.
- When creating or refreshing indexes, preserve Obsidian-friendly wikilinks if the vault render mode is `obsidian`.
