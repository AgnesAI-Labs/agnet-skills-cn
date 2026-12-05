---
name: apple-notes
name_zh: "Apple 备忘录"
description: Create, view, edit, delete, search, move, or export Apple Notes via the memo CLI on macOS.
description_zh: "在 macOS 上通过 memo CLI 创建、查看、编辑、删除、搜索、移动和导出 Apple 备忘录，支持导出 HTML/Markdown。需要用终端管理 Apple Notes 时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
examples:
  - "Create a new note with today's meeting notes"
  - "Export my project notes to Markdown"
examples_zh:
  - "新建一条今天的会议备忘录"
  - "把我的项目笔记导出成 Markdown"
author: OpenClaw
version: 1.0.0
tags:
  - apple
  - notes
  - productivity
  - openclaw
source_url: "https://github.com/openclaw/openclaw/tree/1ffe80364b43173ea063d06a6c01a797251c15f9/skills/apple-notes"
license: MIT
---

# Apple Notes CLI

Use `memo notes` to manage Apple Notes directly from the terminal. Create, view, edit, delete, search, move notes between folders, and export to HTML/Markdown.

Setup

- Install (Homebrew): `brew tap antoniorodr/memo && brew install antoniorodr/memo/memo`
- Manual (pip): `pip install .` (after cloning the repo)
- macOS-only; if prompted, grant Automation access to Notes.app.

View Notes

- List all notes: `memo notes`
- Filter by folder: `memo notes -f "Folder Name"`
- Search notes (fuzzy): `memo notes -s "query"`

Create Notes

- Add a new note: `memo notes -a`
  - Opens an interactive editor to compose the note.
- Quick add with title: `memo notes -a "Note Title"`

Edit Notes

- Edit existing note: `memo notes -e`
  - Interactive selection of note to edit.

Delete Notes

- Delete a note: `memo notes -d`
  - Interactive selection of note to delete.

Move Notes

- Move note to folder: `memo notes -m`
  - Interactive selection of note and destination folder.

Export Notes

- Export to HTML/Markdown: `memo notes -ex`
  - Exports selected note; uses Mistune for markdown processing.

Limitations

- Cannot edit notes containing images or attachments.
- Interactive prompts may require terminal access.

Notes

- macOS-only.
- Requires Apple Notes.app to be accessible.
- For automation, grant permissions in System Settings > Privacy & Security > Automation.
