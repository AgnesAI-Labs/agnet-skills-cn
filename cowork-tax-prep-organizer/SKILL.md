---
name: cowork-tax-prep-organizer
name_ar: "منظم تجهيز الضرائب"
description: >-
  Sweep your folders and downloads for tax documents and build a CPA-ready
  package -- checklist by form type, everything renamed and organized, a
  missing-document chase list, and flagged items worth asking your accountant
  about. Organization, not tax advice.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - cowork
  - tax
  - prep
  - organizer
examples:
  - Use cowork tax prep organizer for this task
  - Help me apply cowork tax prep organizer to my current project
name_zh: "报税资料整理"
description_ar: "امسح مجلداتك وتنزيلاتك بحثاً عن مستندات ضريبية وابنِ حزمة جاهزة لمحاسب القانوني — قائمة تحقق حسب نوع النموذج، وكل شيء معاد تسميته ومنظم، وقائمة متابعة للمستندات المفقودة، وعناصر عليها علامة تستحق سؤال محاسبك عنها. تنظيم، لا مشورة ضريبية."
description_zh: >-
  扫描文件夹和下载目录，收集报税文件并按表单类型建立清单，统一重命名整理成可直接交给注册会计师的资料包，附缺失文件催办清单和值得咨询会计师的问题项。
examples_zh:
  - "帮我把下载文件夹里的报税文件按 W-2、1099 等类型整理成 CPA 可直接用的资料包"
  - "根据去年的报税表列出今年应该有哪些报税文件，并找出还缺哪些"
examples_ar:
  - "استخدم منظم تجهيز الضرائب لهذه المهمة"
  - "ساعدني في تطبيق منظم تجهيز الضرائب على مشروعي الحالي"
---

# Cowork Tax Prep Organizer

Do the part of tax season that actually eats the weekend: finding, identifying, and organizing the documents. Input: one or more folders (Downloads, a documents dump, last year's tax folder for reference). Output: an organized package a CPA can work from and a precise list of what is still missing. This skill organizes; it does not compute taxes or give tax advice.

## Workflow

1. **Build the personal checklist.** From last year's return or folder (if provided) and a few questions (W-2 employment? contract income? brokerage accounts? mortgage? dependents? business entity?), build the expected-documents list: W-2s, 1099-NEC/MISC/INT/DIV/B/R, 1098s, K-1s, property tax bills, charitable receipts, estimated-payment confirmations, prior-year return.
2. **Sweep.** Walk the folders and identify every tax-relevant document by content, not just filename -- payers, form types, tax year. Match each to the checklist. Flag wrong-year documents (the 2024 1099 hiding in the 2025 pile) and duplicates (the same W-2 downloaded three times).
3. **Organize.** On approval, copy -- never move -- into a clean structure: `tax-2025/income/`, `deductions/`, `investments/`, `business/`, `prior-year/`, with names like `1099-nec-acme-corp-2025.pdf`. Write `INDEX.md` mapping checklist to files.
4. **Chase list.** Output what is expected but missing, with where it likely lives ("Interest income appeared last year from Chase -- no 1099-INT found; check the bank's tax documents page, typically posted by Jan 31"). Sort by what blocks filing vs. nice-to-have.
5. **Ask-your-CPA list.** Flag items a preparer should look at -- not conclusions: home-office-looking expenses for the self-employed, a brokerage form showing wash-sale codes, K-1 arrived vs. expected, estimated payments that do not sum to the notes. Phrase each as a question for the professional.

## Rules

- Never compute tax liability, deductions, or refunds. Identify, organize, and question -- the CPA concludes.
- Copy, never move. Source folders stay intact.
- Tax year discipline: every document is tagged with its year, and wrong-year files are quarantined in the report, not the package.
- "MISSING" means "not found in the provided folders" -- state what was searched.
- Treat everything as sensitive: no SSNs, account numbers, or dollar amounts in console output or digests; specifics live only in the package files.
- If both spouses' or multiple entities' documents are mixed, separate them explicitly and confirm the split before organizing.

## Scheduled Mode

As a monthly Cowork scheduled task during January-April: re-sweep Downloads and the documents folder for newly arrived forms, file them into the package, and update the chase list -- so tax weekend becomes tax hour.

## Quick Commands

- "Organize my tax docs from [folder]" -- full workflow
- "What am I missing?" -- steps 1, 2, 4
- "Build my checklist" -- step 1 only
- "Anything my CPA should see?" -- step 5 against the organized package
