---
name: "analyzing-memory-forensics-with-lime-and-volatility"
name_ar: "التحليل الجنائي لذاكرة Linux بـ LiME"
description: >-
  'Performs Linux memory acquisition using LiME (Linux Memory Extractor) kernel module and analysis with Volatility 3 framework. Extracts process lists, network connections, bash history, loaded kernel modules, and injected code from Linux memory images. Use when performing incident response on compromised Linux systems. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - memory
  - forensics
  - lime
  - volatility
examples:
  - Use analyzing memory forensics with lime and volatility for this task
  - Help me apply analyzing memory forensics with lime and volatility to my current project
name_zh: "LiME 与 Volatility 内存取证"
description_ar: "يجري اقتناء ذاكرة Linux باستخدام وحدة نواة LiME (Linux Memory Extractor) ويحللها بإطار Volatility 3. يستخرج قوائم العمليات واتصالات الشبكة وسجل bash ووحدات النواة المحمّلة والشيفرة المحقونة من صور ذاكرة Linux. يُستخدم عند تنفيذ الاستجابة للحوادث على أنظمة Linux مخترقة."
description_zh: "用 LiME 内核模块采集 Linux 内存，再用 Volatility 3 分析内存镜像中的进程列表、网络连接、bash 历史、已加载内核模块和注入代码；适用于对失陷 Linux 系统做应急响应取证。"
examples_zh:
  - "用 LiME 采这台 Linux 主机的内存，然后用 Volatility 3 分析"
  - "分析这个 Linux 内存镜像，提取进程列表、网络连接和被注入的代码"
examples_ar:
  - "استخدم التحليل الجنائي لذاكرة Linux بـ LiME لهذه المهمة"
  - "ساعدني في تطبيق التحليل الجنائي لذاكرة Linux بـ LiME على مشروعي الحالي"
---

# Analyzing Memory Forensics with LiME and Volatility


## When to Use

- When investigating security incidents that require analyzing memory forensics with lime and volatility
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Acquire Linux memory using LiME kernel module, then analyze with Volatility 3
to extract forensic artifacts from the memory image.

```bash
# LiME acquisition
insmod lime-$(uname -r).ko "path=/evidence/memory.lime format=lime"

# Volatility 3 analysis
vol3 -f /evidence/memory.lime linux.pslist
vol3 -f /evidence/memory.lime linux.bash
vol3 -f /evidence/memory.lime linux.sockstat
```

```python
import volatility3
from volatility3.framework import contexts, automagic
from volatility3.plugins.linux import pslist, bash, sockstat

# Programmatic Volatility 3 usage
context = contexts.Context()
automagics = automagic.available(context)
```

Key analysis steps:
1. Acquire memory with LiME (format=lime or format=raw)
2. List processes with linux.pslist, compare with linux.psscan
3. Extract bash command history with linux.bash
4. List network connections with linux.sockstat
5. Check loaded kernel modules with linux.lsmod for rootkits

## Examples

```bash
# Full forensic workflow
vol3 -f memory.lime linux.pslist | grep -v "\[kthread\]"
vol3 -f memory.lime linux.bash
vol3 -f memory.lime linux.malfind
vol3 -f memory.lime linux.lsmod
```
