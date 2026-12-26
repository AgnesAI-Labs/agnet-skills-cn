---
name: "pdf-fill-studio"
name_zh: "PDF 填写工作室"
description: "Fill any PDF locally and place each value precisely in a visual editor. Use when the user wants to fill out a PDF form, enter data into a PDF, complete a tax/insurance/bank form, or position text on a flat/scanned PDF. Handles flat (field-less) PDFs, per-character (comb) fields, and native AcroForm fields; leaves the signature blank for the user to sign."
description_zh: "本地填充任何 PDF 并将每个值精确地放置在可视化编辑器中。当用户想要填写 PDF 表单、在 PDF 中输入数据、填写税务/保险/银行表单或在平面/扫描 PDF 上放置文本时使用。处理平面（无字段）PDF、按字符（梳状）字段和本机 AcroForm 字段；将签名留空以供用户签名。"
author: "davila7"
version: "1.0.0"
license: MIT
category: productivity
category_name: "Office Productivity"
category_name_zh: "办公效率"
tags:
  - "pdf"
  - "fill"
  - "studio"
  - "productivity"
examples:
  - "Use pdf fill studio for this task"
  - "Help me apply pdf fill studio to my current project"
examples_zh:
  - "使用PDF 填写工作室处理此任务"
  - "帮助我将PDF 填写工作室应用到当前项目中"
---

# pdf-fill-studio

Fill a PDF locally, place the values precisely, then export. Flat PDFs use a browser editor;
AcroForm PDFs fill natively; the signature is always left blank for the user to sign.

## When to use
The user gives you a PDF to fill (form, claim, tax/bank/insurance document).

## Setup (once)
`pip install pdf-fill-studio` (provides the `pdf-fill-studio` command).
From source instead: `python3 -m venv .venv && .venv/bin/pip install -e .`, then use
`.venv/bin/pdf-fill-studio`.

## Flow
(Replace `form.pdf` and `profile.json` with the user's actual file paths.)
1. Start: `pdf-fill-studio form.pdf -o out/form_filled.pdf`. It detects the form type.
2. **AcroForm (native fields):** re-run with a profile of known facts:
   `pdf-fill-studio form.pdf -o out/form_filled.pdf --profile profile.json`.
   Matched fields fill automatically; it prints "Needs manual input: [...]" for the rest. Ask the
   user for each listed field, add them to the profile, re-run, then render to verify.
3. **Flat (no fields):** a local browser editor opens. Tell the user to type values, drag boxes
   onto the lines, nudge with arrow keys, and click "Export PDF". Comb fields (one box per
   character, e.g. postal code) are detected and filled one character per cell automatically.
4. **XFA:** tell the user this form type is not supported yet (open it in free Adobe Reader).
5. The filled PDF is written to `out/`. The user signs it themselves.

## Self-check (before declaring done)
Render and look: `python -m pdf_fill_studio.render_page out/form_filled.pdf out/preview`.
Check each value sits on its line / inside its cell, not too low or spilling outside. Apply
minimal coordinate corrections and re-bake if needed.

## Rules
- Never fill a signature field.
- Never store or hard-code a SIN, bank account, or card number (the profile matcher skips them).
- Everything runs locally; no document is uploaded.
