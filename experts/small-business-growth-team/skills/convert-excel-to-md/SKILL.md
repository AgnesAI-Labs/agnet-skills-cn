---
name: convert-excel-to-md
name_zh: Excel 转 Markdown
description: >-
  Convert .xlsx workbooks into Markdown for reading, analysis and extraction.
  Supports single files and batches. Use the bundled script with MarkItDown
  when available or the standard-library fallback when it is missing.
description_zh: >-
  将 .xlsx 工作簿转成 Markdown，供读取、汇总、比对和分析。
  支持单文件与批量转换，缺少 MarkItDown 时可使用内置基础转换。
category: data
category_name: Data Analysis
category_name_zh: 数据分析
examples_zh:
  - 把这个表格转成 Markdown
  - 看看这份 xlsx 里有什么
  - 分析一下这个工作簿
examples:
  - Convert this spreadsheet to markdown
  - Summarize this xlsx file
author: github
version: '1.1'
tags:
  - excel
  - xlsx
  - markdown
  - conversion
installation_notes: Python 3.9+ is sufficient for basic conversion. MarkItDown with xlsx support is optional.
installation_notes_zh: Python 3.9 及以上可进行基础转换。MarkItDown 的 xlsx 支持为可选依赖。
license: Complete terms in LICENSE.txt
---

# Excel 转 Markdown

## 适用范围

处理 .xlsx 文件的读取、提取、汇总和分析。单个工作簿或包含多个工作簿的目录均可使用。旧版 .xls 请先转换为 .xlsx。遇到混合文件夹时处理 Excel 文件，其他文件按当前任务和可用工具处理，并说明未处理的类型。无需调用未提供的配套 Skill，也无需创建子 Agent。

## 执行步骤

1. 确认输入路径和用户所需成果。路径可从附件或工作空间确定时直接使用，无法确定时询问。
2. 运行本目录的 scripts/convert_excel_to_md.py。已安装 MarkItDown 时优先使用，缺少依赖或该转换失败时自动使用内置基础转换。
3. 检查退出状态和生成的 Markdown。基础转换保留工作表名称、单元格值及行号，日期可能以序列号显示，公式使用缓存值，没有缓存时保留公式。不会重新计算公式或完整还原格式。
4. 如果任务还要求分析数据，继续核对单位、口径和缺失值，完成分析。涉及日期、公式或复杂格式时核对原工作簿，必要时使用可用的表格工具。
5. 输出实际文件路径，说明失败的文件和影响结果的限制。

## 使用命令

在 Skill 目录下运行，或将脚本路径换成实际绝对路径。

```sh
python3 scripts/convert_excel_to_md.py "/path/to/workbook.xlsx"
python3 scripts/convert_excel_to_md.py "/path/to/folder" --recursive
```

默认在原文件旁生成同名目录。用户指定输出位置时使用 -o，单文件时为输出目录，批量时为输出父目录。已有同名 Markdown 时先确认是否允许覆盖，或选择新目录。

## 输出与限制

每个工作簿输出 Markdown，能够识别的嵌入图片放入 img/ 并关联到对应工作表。图表对象不会渲染为图片。基础转换适合读取单元格数据，复杂格式、日期显示和公式缓存可能与 Excel 显示不同。详细依赖说明见 references/setup.md。
