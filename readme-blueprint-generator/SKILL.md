---
name: readme-blueprint-generator
name_ar: "مولّد مخطط README"
name_zh: "README 蓝图生成"
description_ar: "مطالبة ذكية لتوليد README.md تحلل بنية توثيق المشروع وتنشئ توثيقًا شاملًا للمستودع. تفحص ملفات مجلد .github/copilot وملف copilot-instructions.md لاستخراج معلومات المشروع وحزمة التقنيات والبنية وسير عمل التطوير ومعايير الترميز وأساليب الاختبار، مع توليد توثيق Markdown منظم جيدًا بتنسيق صحيح ومراجع متقاطعة ومحتوى موجه للمطورين."
description: Intelligent README.md generation prompt that analyzes project documentation structure and creates comprehensive repository documentation. Scans .github/copilot directory files and copilot-instructions.md to extract project information, technology stack, architecture, development workflow, coding standards, and testing approaches while generating well-structured markdown documentation with proper formatting, cross-references, and developer-focused content.
description_zh: "分析 .github/copilot 目录与 copilot-instructions.md 提取项目信息，生成结构完整、格式规范、带交叉引用的 README：技术栈、架构、开发工作流、编码标准与测试方式。要补全仓库 README 时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Generate a comprehensive README from our docs"
  - "Document the stack and dev workflow"
examples_zh:
  - "根据我们的文档生成完整 README"
  - "把技术栈和开发流程写进 README"
examples_ar:
  - "أنشئ README شاملًا من وثائقنا"
  - "وثّق حزمة التقنيات وسير عمل التطوير"
author: GitHub
version: 1.0.0
tags:
  - readme
  - blueprint
  - generator
  - content
  - github
license: MIT
---

# README Generator Prompt

Generate a comprehensive README.md for this repository by analyzing the documentation files in the .github/copilot directory and the copilot-instructions.md file. Follow these steps:

1. Scan all the files in the .github/copilot folder, like:
   - Architecture
   - Code_Exemplars
   - Coding_Standards
   - Project_Folder_Structure
   - Technology_Stack
   - Unit_Tests
   - Workflow_Analysis

2. Also review the copilot-instructions.md file in the .github folder

3. Create a README.md with the following sections:

## Project Name and Description
- Extract the project name and primary purpose from the documentation
- Include a concise description of what the project does

## Technology Stack
- List the primary technologies, languages, and frameworks used
- Include version information when available
- Source this information primarily from the Technology_Stack file

## Project Architecture
- Provide a high-level overview of the architecture
- Consider including a simple diagram if described in the documentation
- Source from the Architecture file

## Getting Started
- Include installation instructions based on the technology stack
- Add setup and configuration steps
- Include any prerequisites

## Project Structure
- Brief overview of the folder organization
- Source from Project_Folder_Structure file

## Key Features
- List main functionality and features of the project
- Extract from various documentation files

## Development Workflow
- Summarize the development process
- Include information about branching strategy if available
- Source from Workflow_Analysis file

## Coding Standards
- Summarize key coding standards and conventions
- Source from the Coding_Standards file

## Testing
- Explain testing approach and tools
- Source from Unit_Tests file

## Contributing
- Guidelines for contributing to the project
- Reference any code exemplars for guidance
- Source from Code_Exemplars and copilot-instructions

## License
- Include license information if available

Format the README with proper Markdown, including:
- Clear headings and subheadings
- Code blocks where appropriate
- Lists for better readability
- Links to other documentation files
- Badges for build status, version, etc. if information is available

Keep the README concise yet informative, focusing on what new developers or users would need to know about the project.
