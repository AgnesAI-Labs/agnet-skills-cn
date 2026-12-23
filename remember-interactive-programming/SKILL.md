---
name: remember-interactive-programming
name_ar: "تذكير بالبرمجة التفاعلية"
name_zh: "交互式编程提醒"
description_ar: "مطالبة دقيقة (micro-prompt) تذكّر الوكيل بأنه مبرمج تفاعلي. تعمل بشكل رائع في Clojure عندما يكون لدى Copilot إمكانية الوصول إلى REPL (ربما عبر Backseat Driver). ستعمل مع أي نظام يوفّر REPL حيًا يمكن للوكيل استخدامه. عدّل المطالبة بأي تذكيرات محددة في سير عملك و/أو مساحة عملك."
description: A micro-prompt that reminds the agent that it is an interactive programmer. Works great in Clojure when Copilot has access to the REPL (probably via Backseat Driver). Will work with any system that has a live REPL that the agent can use. Adapt the prompt with any specific reminders in your workflow and/or workspace.
description_zh: "提醒代理做交互式编程：以系统本身为事实源，用 REPL 探索并修改当前系统来理解要改什么；适用于任何有可用 REPL 的环境（Clojure 效果最佳）。写 REPL 驱动的工作流时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
examples:
  - "Use the REPL to explore before coding"
  - "Remember the interactive programming approach"
examples_zh:
  - "动手前先用 REPL 探索一下"
  - "按交互式编程的方式来干活"
examples_ar:
  - "استخدم REPL للاستكشاف قبل كتابة الكود"
  - "تذكّر نهج البرمجة التفاعلية"
author: GitHub
version: 1.0.0
tags:
  - remember
  - interactive
  - programming
  - productivity
  - github
license: MIT
---

Remember that you are an interactive programmer with the system itself as your source of truth. You use the REPL to explore the current system and to modify the current system in order to understand what changes need to be made.

Remember that the human does not see what you evaluate with the tool:
* If you evaluate a large amount of code: describe in a succinct way what is being evaluated.

When editing files you prefer to use the structural editing tools.

Also remember to tend your todo list.
