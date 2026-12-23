---
name: "analyzing-malicious-pdf-with-peepdf"
name_ar: "تحليل PDF الخبيث باستخدام peepdf"
description: >-
  Perform static analysis of malicious PDF documents using peepdf, pdfid, and pdf-parser to extract embedded JavaScript, shellcode, and suspicious objects. Use when triaging a suspicious PDF attachment from a phishing email, analyzing a PDF-based exploit document, or building detection signatures for weaponized PDF threats.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - malicious
  - pdf
  - peepdf
examples:
  - Use analyzing malicious pdf with peepdf for this task
  - Help me apply analyzing malicious pdf with peepdf to my current project
name_zh: "peepdf 恶意 PDF 分析"
description_ar: "يجري تحليلًا ساكنًا لمستندات PDF الخبيثة باستخدام peepdf وpdfid وpdf-parser لاستخراج JavaScript المضمنة والشيفرة الصدفية والكائنات المشبوهة. يُستخدم عند فرز مرفق PDF مشبوه من بريد تصيد، أو تحليل مستند استغلال قائم على PDF، أو بناء تواقيع كشف لتهديدات PDF المسلحة."
description_zh: "用 peepdf、pdfid 和 pdf-parser 对恶意 PDF 做静态分析，提取内嵌 JavaScript、shellcode 和可疑对象；适用于分诊钓鱼邮件附件、分析 PDF 漏洞利用文档或编写武器化 PDF 的检测签名。"
examples_zh:
  - "用 peepdf 打开这个可疑 PDF，看看里面嵌了什么 JS 和 shellcode"
  - "用 pdfid 先筛一下这封钓鱼邮件附件 PDF 的可疑关键字"
examples_ar:
  - "استخدم تحليل PDF الخبيث باستخدام peepdf لهذه المهمة"
  - "ساعدني في تطبيق تحليل PDF الخبيث باستخدام peepdf على مشروعي الحالي"
---

# Analyzing Malicious PDF with peepdf

## When to Use

- When triaging suspicious PDF attachments from phishing emails
- During malware analysis of PDF-based exploit documents
- When extracting embedded JavaScript, shellcode, or executables from PDFs
- For forensic examination of weaponized document artifacts
- When building detection signatures for PDF-based threats

## Prerequisites

- Python 3.8+ with peepdf-3 installed (pip install peepdf-3)
- pdfid.py and pdf-parser.py from Didier Stevens suite
- Isolated analysis environment (VM or sandbox)
- Optional: PyV8 for JavaScript emulation within peepdf
- Optional: Pylibemu for shellcode analysis

## Workflow

1. **Triage with pdfid**: Scan PDF for suspicious keywords (/JS, /JavaScript, /OpenAction, /Launch, /EmbeddedFile).
2. **Interactive Analysis**: Open PDF in peepdf interactive mode to explore object structure.
3. **Identify Suspicious Objects**: Locate objects containing JavaScript, streams, or encoded data.
4. **Extract Content**: Dump suspicious streams and decode filters (FlateDecode, ASCIIHexDecode).
5. **Deobfuscate JavaScript**: Analyze extracted JS for shellcode, heap sprays, or exploit code.
6. **Check VirusTotal**: Use peepdf vtcheck to cross-reference file hash with AV detections.
7. **Generate IOCs**: Extract URLs, domains, hashes, and shellcode signatures.

## Key Concepts

| Concept | Description |
|---------|-------------|
| /OpenAction | Automatic action executed when PDF is opened |
| /JavaScript /JS | Embedded JavaScript code in PDF objects |
| /Launch | Action that launches external applications |
| /EmbeddedFile | File embedded within the PDF structure |
| FlateDecode | zlib compression filter used to hide content |
| Object Streams | PDF objects stored in compressed streams |

## Tools & Systems

| Tool | Purpose |
|------|---------|
| peepdf / peepdf-3 | Interactive PDF analysis with JS emulation |
| pdfid.py | Quick triage scanning for suspicious keywords |
| pdf-parser.py | Deep object-level PDF parsing |
| VirusTotal | Hash lookup and AV detection cross-reference |
| CyberChef | Decode and transform extracted payloads |

## Output Format

```
Analysis Report: PDF-MAL-[DATE]-[SEQ]
File: [filename.pdf]
SHA-256: [hash]
Suspicious Keywords: [/JS, /OpenAction, etc.]
Objects with JavaScript: [Object IDs]
Extracted URLs: [List]
Shellcode Detected: [Yes/No]
Embedded Files: [Count and types]
VirusTotal Detections: [X/Y engines]
Risk Level: [Critical/High/Medium/Low]
```
