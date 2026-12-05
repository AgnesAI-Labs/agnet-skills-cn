---
name: playwright-explore-website
name_zh: "网站探索测试"
description: Website exploration for testing using Playwright MCP
description_zh: "用 Playwright MCP 探索网站并识别关键功能，为后续测试建立场景清单。要摸清一个网站有哪些可测点时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Explore this site and map the key flows"
  - "List testable features before writing tests"
examples_zh:
  - "逛一下这个站，梳理出核心流程"
  - "写测试前先列出可测的功能点"
author: GitHub
version: 1.0.0
tags:
  - playwright
  - explore
  - website
  - development
  - github
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/playwright-explore-website"
license: MIT
---

# Website Exploration for Testing

Your goal is to explore the website and identify key functionalities.

## Specific Instructions

1. Navigate to the provided URL using the Playwright MCP Server. If no URL is provided, ask the user to provide one.
2. Identify and interact with 3-5 core features or user flows.
3. Document the user interactions, relevant UI elements (and their locators), and the expected outcomes.
4. Close the browser context upon completion.
5. Provide a concise summary of your findings.
6. Propose and generate test cases based on the exploration.
