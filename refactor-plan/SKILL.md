---
name: refactor-plan
name_ar: "خطة إعادة الهيكلة"
name_zh: "重构计划"
description_ar: "أنشئ خطة ملموسة قبل بدء إعادة هيكلة متعددة الملفات. استخدمه عندما يطلب المستخدم التخطيط لإعادة هيكلة عبر عدة ملفات أو ترتيبها أو تحديد نطاقها أو تنفيذها بأمان؛ افحص أولًا دائمًا، وأخرج الخطة، وانتظر التأكيد قبل إجراء تغييرات في الكود."
description: Create a concrete plan before starting a multi-file refactor. Use when the user asks to plan, sequence, scope, or safely execute a refactor across multiple files; always investigate first, output the plan, and wait for confirmation before making code changes.
description_zh: "跨多文件重构动工前的具体计划：先调查、输出计划、等待确认后才改代码。要安全地规划大重构时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Plan this multi-file refactor first"
  - "Sequence the refactor safely"
examples_zh:
  - "先给这个跨文件重构出个计划"
  - "把重构的顺序安全排好"
examples_ar:
  - "خطط لإعادة هيكلة هذه الملفات المتعددة أولًا"
  - "رتّب إعادة الهيكلة بأمان"
author: GitHub
version: 1.0.0
tags:
  - refactor
  - plan
  - development
  - github
license: MIT
---

# Refactor Plan

Create a detailed plan before making any code changes.

## Instructions

1. Do not edit files while preparing the plan.
2. Search the codebase to understand the current state. Read enough implementation, tests, configuration, and docs to make the plan specific to the repository.
3. Identify affected files, ownership boundaries, dependencies, and likely hidden coupling.
4. Plan changes in a safe sequence. Prefer contracts and types first, then implementations, then callers, then tests, then cleanup.
5. Include verification steps between phases and a final validation command.
6. Include rollback or recovery steps for the riskiest phases.
7. Output the complete plan using the format below.
8. Stop after the plan and ask for confirmation before implementing. If the user already asked you to implement, still produce the plan first and wait for confirmation unless they explicitly said to continue without review after the plan.

If the request is too ambiguous to plan safely, ask concise clarifying questions instead of editing files.

## Output Format

```markdown
## Refactor Plan: [title]

### Current State
[Brief description of how things work now]

### Target State
[Brief description of how things will work after]

### Affected Files
| File | Change Type | Dependencies |
|------|-------------|--------------|
| path | modify/create/delete | blocks X, blocked by Y |

### Execution Plan

#### Phase 1: Types and Interfaces
- [ ] Step 1.1: [action] in `file.ts`
- [ ] Verify: [how to check it worked]

#### Phase 2: Implementation
- [ ] Step 2.1: [action] in `file.ts`
- [ ] Verify: [how to check]

#### Phase 3: Tests
- [ ] Step 3.1: Update tests in `file.test.ts`
- [ ] Verify: Run `npm test`

#### Phase 4: Cleanup
- [ ] Remove deprecated code
- [ ] Update documentation

### Rollback Plan
If something fails:
1. [Step to undo]
2. [Step to undo]

### Risks
- [Potential issue and mitigation]
```

After the plan, ask: "Shall I proceed with Phase 1?"
