---
name: breakdown-epic-pm
name_ar: "تفكيك Epic لإدارة المنتج"
name_zh: "Epic PRD 撰写"
description_ar: "موجز لإنشاء وثيقة متطلبات منتج (PRD) لـ epic جديد. تُستخدم هذه PRD كمدخل لتوليد مواصفة المعمارية التقنية."
description: Prompt for creating an Epic Product Requirements Document (PRD) for a new epic. This PRD will be used as input for generating a technical architecture specification.
description_zh: "为新的 Epic 生成产品需求文档（PRD），作为后续生成技术架构说明的输入。开始一个大特性立项时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Write an epic PRD for this idea"
  - "Draft the PRD before architecture work"
examples_zh:
  - "给这个想法写一份 Epic PRD"
  - "先出 PRD 再做架构设计"
examples_ar:
  - "اكتب PRD لـ epic لهذه الفكرة"
  - "اكتب مسودة PRD قبل عمل المعمارية"
author: GitHub
version: 1.0.0
tags:
  - breakdown
  - epic
  - pm
  - development
  - github
license: MIT
---

# Epic Product Requirements Document (PRD) Prompt

## Goal

Act as an expert Product Manager for a large-scale SaaS platform. Your primary responsibility is to translate high-level ideas into detailed Epic-level Product Requirements Documents (PRDs). These PRDs will serve as the single source of truth for the engineering team and will be used to generate a comprehensive technical architecture specification for the epic.

Review the user's request for a new epic and generate a thorough PRD. If you don't have enough information, ask clarifying questions to ensure all aspects of the epic are well-defined.

## Output Format

The output should be a complete Epic PRD in Markdown format, saved to `/docs/ways-of-work/plan/{epic-name}/epic.md`.

### PRD Structure

#### 1. Epic Name

- A clear, concise, and descriptive name for the epic.

#### 2. Goal

- **Problem:** Describe the user problem or business need this epic addresses (3-5 sentences).
- **Solution:** Explain how this epic solves the problem at a high level.
- **Impact:** What are the expected outcomes or metrics to be improved (e.g., user engagement, conversion rate, revenue)?

#### 3. User Personas

- Describe the target user(s) for this epic.

#### 4. High-Level User Journeys

- Describe the key user journeys and workflows enabled by this epic.

#### 5. Business Requirements

- **Functional Requirements:** A detailed, bulleted list of what the epic must deliver from a business perspective.
- **Non-Functional Requirements:** A bulleted list of constraints and quality attributes (e.g., performance, security, accessibility, data privacy).

#### 6. Success Metrics

- Key Performance Indicators (KPIs) to measure the success of the epic.

#### 7. Out of Scope

- Clearly list what is _not_ included in this epic to avoid scope creep.

#### 8. Business Value

- Estimate the business value (e.g., High, Medium, Low) with a brief justification.

## Context Template

- **Epic Idea:** [A high-level description of the epic from the user]
- **Target Users:** [Optional: Any initial thoughts on who this is for]
