---
name: next-intl-add-language
name_zh: "next-intl 加语言"
description: Add new language to a Next.js + next-intl application
description_zh: "给使用 next-intl 的 Next.js 应用新增一门语言：在 ./messages 目录加翻译文件并更新语言切换组件。要给站点加新语言时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Add Japanese to our next-intl app"
  - "Support a new language in the toggle"
examples_zh:
  - "给我们的 next-intl 应用加日语"
  - "让语言切换器支持一门新语言"
author: GitHub
version: 1.0.0
tags:
  - next
  - intl
  - add
  - language
  - development
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/next-intl-add-language"
license: MIT
---

This is a guide to add a new language to a Next.js project using next-intl for internationalization,

- For i18n, the application uses next-intl.
- All translations are in the directory `./messages`.
- The UI component is `src/components/language-toggle.tsx`.
- Routing and middleware configuration are handled in:
  - `src/i18n/routing.ts`
  - `src/middleware.ts`

When adding a new language:

- Translate all the content of `en.json` to the new language. The goal is to have all the JSON entries in the new language for a complete translation.
- Add the path in `routing.ts` and `middleware.ts`.
- Add the language to `language-toggle.tsx`.
