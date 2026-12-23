---
name: what-context-needed
name_ar: "السياق المطلوب"
name_zh: "先要上下文"
description_ar: "يسأل Copilot عن الملفات التي يحتاج رؤيتها قبل الإجابة عن سؤال."
description: Ask Copilot what files it needs to see before answering a question
description_zh: "回答问题之前先让 Copilot 列出它需要看哪些文件，避免在不完整上下文上瞎答。想让代理先声明所需上下文再回答时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "What files do you need before answering?"
  - "Ask for the context you need first"
examples_zh:
  - "回答之前先说清楚你需要看哪些文件"
  - "先把你需要的上下文列出来"
examples_ar:
  - "ما الملفات التي تحتاجها قبل الإجابة؟"
  - "اطلب السياق الذي تحتاجه أولًا"
author: GitHub
version: 1.0.0
tags:
  - what
  - context
  - needed
  - development
  - github
license: MIT
---

# What Context Do You Need?

Before answering my question, tell me what files you need to see.

## My Question

{{question}}

## Instructions

1. Based on my question, list the files you would need to examine
2. Explain why each file is relevant
3. Note any files you've already seen in this conversation
4. Identify what you're uncertain about

## Output Format

```markdown
## Files I Need

### Must See (required for accurate answer)
- `path/to/file.ts` — [why needed]

### Should See (helpful for complete answer)
- `path/to/file.ts` — [why helpful]

### Already Have
- `path/to/file.ts` — [from earlier in conversation]

### Uncertainties
- [What I'm not sure about without seeing the code]
```

After I provide these files, I'll ask my question again.
