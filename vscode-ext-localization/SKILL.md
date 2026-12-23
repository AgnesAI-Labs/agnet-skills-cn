---
name: vscode-ext-localization
name_ar: "توطين إضافات VS Code"
name_zh: "VS Code 扩展本地化"
description_ar: "إرشادات للتوطين الصحيح لإضافات VS Code، وفق إرشادات تطوير إضافات VS Code ومكتباتها وأفضل ممارساتها."
description: Guidelines for proper localization of VS Code extensions, following VS Code extension development guidelines, libraries and good practices
description_zh: "VS Code 扩展的本地化规范指南：覆盖扩展各面的多语言支持。要把扩展做成多语言时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Localize our extension into Japanese"
  - "Set up the localization pipeline"
examples_zh:
  - "把我们的扩展本地化成日语"
  - "搭好本地化的流水线"
examples_ar:
  - "وطّن الإضافة الخاصة بنا إلى اليابانية"
  - "أعدّ خط أنابيب التوطين"
author: GitHub
version: 1.0.0
tags:
  - vscode
  - ext
  - localization
  - development
  - github
license: MIT
---

# VS Code extension localization

This skill helps you localize every aspect of VS Code extensions

## When to use this skill

Use this skill when you need to:
- Localize new or existing contributed configurations (settings), commands, menus, views or walkthroughs
- Localize new or existing messages or other string resources contained in extension source code that are displayed to the end user

# Instructions

VS Code localization is composed by three different approaches, depending on the resource that is being localized. When a new localizable resource is created or updated, the corresponding localization for all currently available languages must be created/updated.

1. Configurations like Settings, Commands, Menus, Views, ViewsWelcome, Walkthrough Titles and Descriptions, defined in `package.json`
  -> An exclusive `package.nls.LANGID.json` file, like `package.nls.pt-br.json` of Brazilian Portuguese (`pt-br`) localization
2. Walkthrough content (defined in its own `Markdown` files)
  -> An exclusive `Markdown` file like `walkthrough/someStep.pt-br.md` for Brazilian Portuguese localization
3. Messages and string located in extension source code (JavaScript or TypeScript files)
  -> An exclusive `bundle.l10n.pt-br.json` for Brazilian Portuguese localization
