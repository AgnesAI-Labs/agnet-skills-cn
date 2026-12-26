---
name: "obsidian-clipper-template-creator"
name_zh: "《Obsidian Web Clipper》模板创建"
description: "Guide for creating templates for the Obsidian Web Clipper. Use when you want to create a new clipping template, understand available variables, or format clipped content."
description_zh: "创建 Obsidian Web Clipper 模板的指南。适用于想创建新的剪藏模板、了解可用变量，或格式化剪藏内容时。"
author: "davila7"
version: "1.0.0"
license: MIT
category: productivity
category_name: "Office Productivity"
category_name_zh: "办公效率"
tags:
  - "obsidian"
  - "clipper"
  - "template"
  - "creator"
  - "productivity"
examples:
  - "Use obsidian clipper template creator for this task"
  - "Help me apply obsidian clipper template creator to my current project"
examples_zh:
  - "使用Obsidian 快船模板创建器处理此任务"
  - "帮助我将Obsidian 快船模板创建器应用到当前项目中"
---

# Obsidian Web Clipper Template Creator

This skill helps you create importable JSON templates for the Obsidian Web Clipper.

## Workflow

1.  **Identify User Intent:** specific site (YouTube), specific type (Recipe), or general clipping?
2.  **Check Existing Bases:** The user likely has a "Base" schema defined in `Templates/Bases/`.
    *   **Action:** Read `Templates/Bases/*.base` to find a matching category (e.g., `Recipes.base`).
    *   **Action:** Use the properties defined in the Base to structure the Clipper template properties.
    *   See [references/bases-workflow.md](references/bases-workflow.md) for details.
3.  **Fetch & Analyze Reference URL:** Validate variables against a real page.
    *   **Action:** Ask the user for a sample URL of the content they want to clip (if not provided).
    *   **Action:** Use `WebFetch` to retrieve the page HTML.
    *   **Action:** Analyze the HTML for Schema.org JSON, Meta tags, and CSS selectors.
    *   See [references/analysis-workflow.md](references/analysis-workflow.md) for analysis techniques.
4.  **Draft the JSON:** Create a valid JSON object following the schema.
    *   See [references/json-schema.md](references/json-schema.md).
5.  **Verify Variables:** Ensure the chosen variables (Preset, Schema, Selector) exist in your analysis.
    *   See [references/variables.md](references/variables.md).

## Output Format

**ALWAYS** output the final result as a JSON code block that the user can copy and import.

```json
{
  "schemaVersion": "0.1.0",
  "name": "My Template",
  ...
}
```

## Resources

*   [references/variables.md](references/variables.md) - Available data variables.
*   [references/filters.md](references/filters.md) - Formatting filters.
*   [references/json-schema.md](references/json-schema.md) - JSON structure documentation.
*   [references/bases-workflow.md](references/bases-workflow.md) - How to map Bases to Templates.
*   [references/analysis-workflow.md](references/analysis-workflow.md) - How to validate page data.

### Official Documentation
*   [Variables](https://help.obsidian.md/web-clipper/variables)
*   [Filters](https://help.obsidian.md/web-clipper/filters)
*   [Templates](https://help.obsidian.md/web-clipper/templates)

## Examples

See [assets/](assets/) for JSON examples.
