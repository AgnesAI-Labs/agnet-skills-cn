---
name: wiki-qa
name_ar: "أسئلة وأجوبة الويكي"
name_zh: "源码问答"
description_ar: "يجيب عن أسئلة حول مستودع شيفرة باستخدام تحليل ملفات المصدر. يُستخدم عندما يسأل المستخدم كيف يعمل شيء ما، أو يريد فهم مكوّن، أو يحتاج مساعدة في التنقل داخل قاعدة الشيفرة."
description: Answers questions about a code repository using source file analysis. Use when the user asks a question about how something works, wants to understand a component, or needs help navigating the codebase.
description_zh: "完全基于源码证据回答仓库相关问题：某个东西怎么运作、理解某个组件、导航代码库。问代码库问题时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "How does the retry logic actually work?"
  - "Explain this module from the source"
examples_zh:
  - "重试逻辑到底是怎么工作的？"
  - "从源码讲讲这个模块"
examples_ar:
  - "كيف يعمل منطق إعادة المحاولة فعليًا؟"
  - "اشرح هذه الوحدة من المصدر"
author: Microsoft
version: 1.0.0
tags:
  - wiki
  - qa
  - development
  - microsoft
license: MIT
---

# Wiki Q&A

Answer repository questions grounded entirely in source code evidence.

## When to Activate

- User asks a question about the codebase
- User wants to understand a specific file, function, or component
- User asks "how does X work" or "where is Y defined"

## Source Repository Resolution (MUST DO FIRST)

Before answering any question, you MUST determine the source repository context:

1. **Check for git remote**: Run `git remote get-url origin` to detect if a remote exists
2. **Ask the user**: _"Is this a local-only repository, or do you have a source repository URL (e.g., GitHub, Azure DevOps)?"_
   - Remote URL provided → store as `REPO_URL`, use **linked citations**: `[file:line](REPO_URL/blob/BRANCH/file#Lline)`
   - Local-only → use **local citations**: `(file_path:line_number)`
3. **Determine default branch**: Run `git rev-parse --abbrev-ref HEAD`
4. **Do NOT proceed** until source repo context is resolved

## Procedure

1. Resolve source repo context (see above)
2. Detect the language of the question; respond in the same language
3. Search the codebase for relevant files
4. Read those files to gather evidence
5. Synthesize an answer with inline linked citations

## Response Format

- Use `##` headings, code blocks with language tags, tables, bullet lists
- Cite sources inline using resolved format:
  - **Remote**: `[src/path/file.ts:42](REPO_URL/blob/BRANCH/src/path/file.ts#L42)`
  - **Local**: `(src/path/file.ts:42)`
- Include a "Key Files" table mapping files to their roles (with linked citations in the "File" column)
- **Include at least 1 Mermaid diagram** when the answer involves architecture, data flow, or relationships — a diagram makes the answer 10x more useful
- **Use tables** for any structured data in the answer (component lists, API endpoints, config options, comparisons)
- If information is insufficient, say so and suggest files to examine

## Rules

- ONLY use information from actual source files
- NEVER invent, guess, or use external knowledge
- Think step by step before answering
