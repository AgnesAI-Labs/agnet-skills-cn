---
name: web-artifacts-builder
description_ar: "مجموعة أدوات لإنشاء عناصر HTML معقدة ومتعددة المكوّنات في claude.ai باستخدام تقنيات الويب الحديثة للواجهة الأمامية (React وTailwind CSS وshadcn/ui). يُستخدم للعناصر المعقدة التي تتطلب إدارة حالة أو توجيهًا أو مكوّنات shadcn/ui — وليس لعناصر HTML/JSX البسيطة ذات الملف الواحد."
name_ar: "بناء عناصر الويب"
description: >-
  Suite of tools for creating elaborate, multi-component claude.ai HTML
  artifacts using modern frontend web technologies (React, Tailwind CSS,
  shadcn/ui). Use for complex artifacts requiring state management, routing, or
  shadcn/ui components - not for simple single-file HTML/JSX artifacts.
description_zh: 用 React 和 Tailwind 做可交互网页产物
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples_zh:
  - 做一个能在浏览器里交互的页面
  - 把这个想法做成可点击的原型
  - 生成一个能直接打开的网页小工具
examples_ar:
  - "ابنِ صفحة تفاعلية في المتصفح"
  - "حوّل هذه الفكرة إلى نموذج أولي قابل للنقر"
  - "أنشئ أداة ويب مستقلة"
examples:
  - Build an interactive page in the browser
  - Turn this idea into a clickable prototype
  - Create a standalone web tool
author: anthropics
version: '1.0'
tags:
  - web
  - artifact
---

# Web Artifacts Builder

To build powerful frontend claude.ai artifacts, follow these steps:
1. Initialize the frontend repo using `scripts/init-artifact.sh`
2. Develop your artifact by editing the generated code
3. Bundle all code into a single HTML file using `scripts/bundle-artifact.sh`
4. Display artifact to user
5. (Optional) Test the artifact

**Stack**: React 18 + TypeScript + Vite + Parcel (bundling) + Tailwind CSS + shadcn/ui

## Design & Style Guidelines

VERY IMPORTANT: To avoid what is often referred to as "AI slop", avoid using excessive centered layouts, purple gradients, uniform rounded corners, and Inter font.

## Quick Start

### Step 1: Initialize Project

Run the initialization script to create a new React project:
```bash
bash scripts/init-artifact.sh <project-name>
cd <project-name>
```

This creates a fully configured project with:
- ✅ React + TypeScript (via Vite)
- ✅ Tailwind CSS 3.4.1 with shadcn/ui theming system
- ✅ Path aliases (`@/`) configured
- ✅ 40+ shadcn/ui components pre-installed
- ✅ All Radix UI dependencies included
- ✅ Parcel configured for bundling (via .parcelrc)
- ✅ Node 18+ compatibility (auto-detects and pins Vite version)

### Step 2: Develop Your Artifact

To build the artifact, edit the generated files. See **Common Development Tasks** below for guidance.

### Step 3: Bundle to Single HTML File

To bundle the React app into a single HTML artifact:
```bash
bash scripts/bundle-artifact.sh
```

This creates `bundle.html` - a self-contained artifact with all JavaScript, CSS, and dependencies inlined. This file can be directly shared in Claude conversations as an artifact.

**Requirements**: Your project must have an `index.html` in the root directory.

**What the script does**:
- Installs bundling dependencies (parcel, @parcel/config-default, parcel-resolver-tspaths, html-inline)
- Creates `.parcelrc` config with path alias support
- Builds with Parcel (no source maps)
- Inlines all assets into single HTML using html-inline

### Step 4: Share Artifact with User

Finally, share the bundled HTML file in conversation with the user so they can view it as an artifact.

### Step 5: Testing/Visualizing the Artifact (Optional)

Note: This is a completely optional step. Only perform if necessary or requested.

To test/visualize the artifact, use available tools (including other Skills or built-in tools like Playwright or Puppeteer). In general, avoid testing the artifact upfront as it adds latency between the request and when the finished artifact can be seen. Test later, after presenting the artifact, if requested or if issues arise.

## Reference

- **shadcn/ui components**: https://ui.shadcn.com/docs/components
