---
name: "analyzing-powershell-script-block-logging"
name_ar: "تحليل سجلات كتل أوامر PowerShell"
description: >-
  Parse Windows PowerShell Script Block Logs (Event ID 4104) from EVTX files to detect obfuscated commands, encoded payloads, and living-off-the-land techniques. Uses python-evtx to extract and reconstruct multi-block scripts, applies entropy analysis and pattern matching for Base64-encoded commands, Invoke-Expression abuse, download cradles, and AMSI bypass attempts.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - powershell
  - script
  - block
  - logging
examples:
  - Use analyzing powershell script block logging for this task
  - Help me apply analyzing powershell script block logging to my current project
name_zh: "PowerShell 脚本块日志分析"
description_ar: "يحلل Windows PowerShell Script Block Logs (معرّف الحدث 4104) من ملفات EVTX لاكتشاف الأوامر المشوشة والحمولات المشفرة وتقنيات living-off-the-land. يستخدم python-evtx لاستخراج النصوص متعددة الكتل وإعادة بنائها، ويطبق تحليل العشوائية ومطابقة الأنماط للأوامر المشفرة بـ Base64 وإساءة استخدام Invoke-Expression وdownload cradles ومحاولات تجاوز AMSI."
description_zh: "用 python-evtx 解析 EVTX 中的 PowerShell 脚本块日志（事件 ID 4104），重组多段脚本，并通过信息熵和模式匹配检测 Base64 编码命令、Invoke-Expression 滥用、下载执行和 AMSI 绕过尝试。"
examples_zh:
  - "用 python-evtx 解析这份 PowerShell 日志，把混淆的 Base64 命令还原出来"
  - "检查 4104 事件里有没有下载执行和 AMSI 绕过的脚本"
examples_ar:
  - "استخدم تحليل سجلات كتل أوامر PowerShell لهذه المهمة"
  - "ساعدني في تطبيق تحليل سجلات كتل أوامر PowerShell على مشروعي الحالي"
---


# Analyzing PowerShell Script Block Logging


## When to Use

- When investigating security incidents that require analyzing powershell script block logging
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install python-evtx lxml`
2. Collect PowerShell Operational logs: `Microsoft-Windows-PowerShell%4Operational.evtx`
3. Parse Event ID 4104 entries using python-evtx to extract ScriptBlockText, ScriptBlockId, and MessageNumber/MessageTotal for multi-part script reconstruction.
4. Apply detection heuristics:
   - Base64-encoded commands (`-EncodedCommand`, `FromBase64String`)
   - Download cradles (`DownloadString`, `DownloadFile`, `Invoke-WebRequest`, `Net.WebClient`)
   - AMSI bypass patterns (`AmsiUtils`, `amsiInitFailed`)
   - Obfuscation indicators (high entropy, tick-mark insertion, string concatenation)
5. Generate a report with reconstructed scripts, risk scores, and MITRE ATT&CK mappings.

```bash
python scripts/agent.py --evtx-file /path/to/PowerShell-Operational.evtx --output ps_analysis.json
```

## Examples

### Detect Encoded Command Execution
```python
import base64
if "-encodedcommand" in script_text.lower():
    encoded = script_text.split()[-1]
    decoded = base64.b64decode(encoded).decode("utf-16-le")
```

### Reconstruct Multi-Block Script
Scripts split across multiple 4104 events share a `ScriptBlockId`. Concatenate blocks ordered by `MessageNumber` to recover the full script.
