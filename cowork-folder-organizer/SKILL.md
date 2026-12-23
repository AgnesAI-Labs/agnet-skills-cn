---
name: cowork-folder-organizer
name_ar: "منظم المجلدات"
description: >-
  Cowork-style cleanup of a messy folder or shared drive -- classifies every
  file, proposes a target structure, renames to a consistent convention,
  deduplicates, and writes an index. Use on Downloads, Desktop, client folders,
  or team shared drives.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - cowork
  - folder
  - organizer
examples:
  - Use cowork folder organizer for this task
  - Help me apply cowork folder organizer to my current project
name_zh: "文件夹智能整理"
description_ar: "تنظيف بأسلوب Cowork لمجلد فوضوي أو قرص مشترك — يصنّف كل ملف، ويقترح هيكلاً هدفاً، ويعيد التسمية وفق اصطلاح متسق، ويزيل التكرارات، ويكتب فهرساً. استخدمه على التنزيلات وسطح المكتب ومجلدات العملاء والأقراص المشتركة للفرق."
description_zh: >-
  整理杂乱文件夹或团队共享盘，对每个文件分类、提出目标目录结构、按统一规则重命名并去重，最后生成索引，所有移动可追溯、可撤销。
examples_zh:
  - "帮我把下载文件夹整理一下，按项目和时间重新分类并去重"
  - "整理这个客户文件夹，统一文件命名规范并生成一份目录索引"
examples_ar:
  - "استخدم منظم المجلدات لهذه المهمة"
  - "ساعدني في تطبيق منظم المجلدات على مشروعي الحالي"
---

# Cowork Folder Organizer

Turn a chaotic folder into an organized, navigable workspace the way Claude Cowork works through a directory: inventory everything first, propose before moving, then execute with a full undo trail. Never destroy information -- every move is logged and reversible.

## Input

Take a directory path. If none is provided, ask for one. Confirm scope before touching anything: subdirectories included or not, and whether any paths are off-limits.

## Workflow

1. **Inventory.** Walk the directory. For every file record name, extension, size, modified date, and a one-line content summary (read headers/first lines for documents, metadata for media). Do not open files larger than 50MB; classify by name and type only.
2. **Classify.** Group files into categories inferred from the actual contents -- not a generic template. Typical clusters: active project files, reference material, financial documents, contracts, media/assets, installers and archives, duplicates, junk (temp files, `~$` locks, empty files).
3. **Detect duplicates.** Match by checksum first, then by near-identical names with version suffixes (`final`, `final2`, `v3`, `(1)`). Identify the canonical copy (newest complete version) and mark the rest.
4. **Propose.** Present the target folder tree, the naming convention (default: `YYYY-MM-DD-descriptive-name.ext` for dated documents, `client-project-doctype` for client work), the duplicate resolution list, and the junk list. Wait for approval before moving anything.
5. **Execute.** Create the structure, move and rename files, quarantine duplicates and junk into `_review-before-deleting/` -- never delete outright. Log every operation as `old-path -> new-path` in `_organizer-log.md`.
6. **Index.** Write `INDEX.md` at the root: the new tree, what lives where, and a table of the 20 most recently active files so the owner can re-orient instantly.

## Rules

- Propose first, move second. Never reorganize without showing the plan.
- Never delete. Quarantine to `_review-before-deleting/` and let the human pull the trigger.
- Preserve anything that looks like the only copy of original work (contracts, signed PDFs, raw footage) in place if its location seems intentional.
- Keep names human-readable. No hash suffixes, no ALL_CAPS, no spaces-to-underscores churn on files that are already well named.
- If the folder is a shared drive, flag files other people may have links to before renaming them.
- Report at the end: files processed, moved, renamed, duplicates found, space reclaimable.

## Scheduled Mode

When run as a recurring Cowork scheduled task (e.g. weekly on Downloads), skip the approval step only for previously approved rules: apply the established convention to new files, quarantine new junk, and post a summary of what moved. Anything that does not match an existing rule goes to `_needs-decision/` and is listed in the summary.

## Quick Commands

- "Organize [path]" -- full workflow with proposal
- "Just show me the plan" -- phases 1-4 only, no changes
- "Dedupe only" -- duplicate detection and quarantine, no restructuring
- "Undo" -- reverse the last run from `_organizer-log.md`
