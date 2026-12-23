---
name: "extracting-memory-artifacts-with-rekall"
name_ar: "استخراج آثار الذاكرة باستخدام Rekall"
description: >-
  'Uses Rekall memory forensics framework to analyze memory dumps for process hollowing, injected code via VAD anomalies, hidden processes, and rootkit detection. Applies plugins like pslist, psscan, vadinfo, malfind, and dlllist to extract forensic artifacts from Windows memory images. Use during incident response memory analysis. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - memory
  - artifacts
  - rekall
examples:
  - Use extracting memory artifacts with rekall for this task
  - Help me apply extracting memory artifacts with rekall to my current project
name_zh: "Rekall 内存取证分析"
description_ar: "يستخدم إطار التحليل الجنائي للذاكرة Rekall لتحليل تفريغات الذاكرة بحثًا عن تجويف العمليات والكود المحقون عبر شذوذات VAD والعمليات المخفية وكشف rootkit. يطبق إضافات مثل pslist وpsscan وvadinfo وmalfind وdlllist لاستخراج الآثار الجنائية من صور ذاكرة Windows. يُستخدم أثناء تحليل ذاكرة الاستجابة للحوادث."
description_zh: "使用 Rekall 内存取证框架分析内存镜像，通过 pslist、psscan、vadinfo、malfind、dlllist 等插件检测进程镂空、VAD 异常注入代码、隐藏进程与 Rootkit，提取 Windows 内存取证产物。"
examples_zh:
  - "用 Rekall 的 malfind 和 pslist 对比这台机器的内存镜像，找被镂空或注入的进程"
  - "分析这个内存转储，看有没有隐藏进程和可疑的 DLL 加载"
examples_ar:
  - "استخدم استخراج آثار الذاكرة باستخدام Rekall لهذه المهمة"
  - "ساعدني في تطبيق استخراج آثار الذاكرة باستخدام Rekall على مشروعي الحالي"
---

# Extracting Memory Artifacts with Rekall


## When to Use

- When performing authorized security testing that involves extracting memory artifacts with rekall
- When analyzing malware samples or attack artifacts in a controlled environment
- When conducting red team exercises or penetration testing engagements
- When building detection capabilities based on offensive technique understanding

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Use Rekall to analyze memory dumps for signs of compromise including process
injection, hidden processes, and suspicious network connections.

```python
from rekall import session
from rekall import plugins

# Create a Rekall session with a memory image
s = session.Session(
    filename="/path/to/memory.raw",
    autodetect=["rsds"],
    profile_path=["https://github.com/google/rekall-profiles/raw/master"]
)

# List processes
for proc in s.plugins.pslist():
    print(proc)

# Detect injected code
for result in s.plugins.malfind():
    print(result)
```

Key analysis steps:
1. Load memory image and auto-detect profile
2. Run pslist and psscan to find hidden processes
3. Use malfind to detect injected/hollowed code in process VADs
4. Examine network connections with netscan
5. Extract suspicious DLLs and drivers with dlllist/modules

## Examples

```python
from rekall import session
s = session.Session(filename="memory.raw")
# Compare pslist vs psscan for hidden processes
pslist_pids = set(p.pid for p in s.plugins.pslist())
psscan_pids = set(p.pid for p in s.plugins.psscan())
hidden = psscan_pids - pslist_pids
print(f"Hidden PIDs: {hidden}")
```
