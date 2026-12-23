---
name: context-map
name_ar: "خريطة السياق"
name_zh: "任务上下文地图"
description_ar: "ولّد خريطة لكل الملفات ذات الصلة بمهمة قبل إجراء التغييرات"
description: Generate a map of all files relevant to a task before making changes
description_zh: "动手改代码之前，先分析代码库并生成与该任务相关的所有文件的上下文地图。需要先弄清改动波及面时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
examples:
  - "Map the files relevant to this task"
  - "Show me what this change would touch"
examples_zh:
  - "列出和这个任务相关的文件"
  - "看看这次改动会波及哪些地方"
examples_ar:
  - "ارسم خريطة الملفات ذات الصلة بهذه المهمة"
  - "أظهر لي ما الذي سيلمسه هذا التغيير"
author: GitHub
version: 1.0.0
tags:
  - context
  - map
  - productivity
  - github
license: MIT
---

# Context Map

Before implementing any changes, analyze the codebase and create a context map.

## Task

{{task_description}}

## Instructions

1. Search the codebase for files related to this task
2. Identify direct dependencies (imports/exports)
3. Find related tests
4. Look for similar patterns in existing code

## Output Format

```markdown
## Context Map

### Files to Modify
| File | Purpose | Changes Needed |
|------|---------|----------------|
| path/to/file | description | what changes |

### Dependencies (may need updates)
| File | Relationship |
|------|--------------|
| path/to/dep | imports X from modified file |

### Test Files
| Test | Coverage |
|------|----------|
| path/to/test | tests affected functionality |

### Reference Patterns
| File | Pattern |
|------|---------|
| path/to/similar | example to follow |

### Risk Assessment
- [ ] Breaking changes to public API
- [ ] Database migrations needed
- [ ] Configuration changes required
```

Do not proceed with implementation until this map is reviewed.
