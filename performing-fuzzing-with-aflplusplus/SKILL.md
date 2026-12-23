---
name: "performing-fuzzing-with-aflplusplus"
name_ar: "التشويش باستخدام AFL++"
description: >-
  'Performs coverage-guided fuzzing of compiled binaries with AFL++, instrumenting targets via afl-cc/afl-clang-fast, minimizing corpora with afl-cmin and afl-tmin, running parallel campaigns with afl-fuzz, and triaging crashes with CASR or GDB scripts. Use for binary fuzzing, crash and memory-corruption discovery, coverage-guided testing, or running AFL++ fuzzing campaigns. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - fuzzing
  - aflplusplus
examples:
  - Use performing fuzzing with aflplusplus for this task
  - Help me apply performing fuzzing with aflplusplus to my current project
name_zh: "AFL++ 覆盖率导向模糊测试"
description_ar: "ينفّذ تشويشًا موجّهًا بالتغطية للثنائيات المترجمة باستخدام AFL++، بأدوات الهدف عبر afl-cc/afl-clang-fast، وتقليل المدونات بـ afl-cmin وafl-tmin، وتشغيل حملات متوازية بـ afl-fuzz، وفرز الانهيارات بـ CASR أو سكربتات GDB. استخدمه لتشويش الثنائيات، أو اكتشاف الانهيارات وتلف الذاكرة، أو الاختبار الموجّه بالتغطية، أو تشغيل حملات تشويش AFL++."
description_zh: "使用 AFL++ 对编译后的二进制进行覆盖率导向模糊测试，包括 afl-cc/afl-clang-fast 插桩、afl-cmin 与 afl-tmin 语料最小化、afl-fuzz 并行测试以及用 CASR 或 GDB 脚本对崩溃进行分类。"
examples_zh:
  - "用 AFL++ 对这个解析器二进制做模糊测试，帮我最小化初始语料并跑并行任务"
  - "把 afl-fuzz 跑出来的崩溃样本用 CASR 分个类，看哪些是真实内存破坏"
examples_ar:
  - "استخدم التشويش باستخدام AFL++ لهذه المهمة"
  - "ساعدني في تطبيق التشويش باستخدام AFL++ على مشروعي الحالي"
---
# Performing Fuzzing with AFL++

## Overview

AFL++ is a community-maintained fork of American Fuzzy Lop (AFL) that provides coverage-guided
fuzzing for compiled binaries. It instruments targets at compile time or via QEMU/Unicorn mode
for binary-only fuzzing, then mutates input corpora to discover new code paths. AFL++ includes
advanced scheduling (MOpt, rare), custom mutators, CMPLOG for input-to-state comparison solving,
and persistent mode for high-throughput fuzzing.


## When to Use

- When conducting security assessments that involve performing fuzzing with aflplusplus
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- AFL++ installed (`apt install afl++` or build from source)
- Target binary source code (for compile-time instrumentation) or QEMU mode for binary-only
- Initial seed corpus of valid inputs for the target format
- Linux system with /proc/sys/kernel/core_pattern configured

## Steps

1. Instrument the target binary with `afl-cc` or `afl-clang-fast`
2. Prepare seed corpus directory with minimal valid inputs
3. Minimize corpus with `afl-cmin` to remove redundant seeds
4. Run `afl-fuzz` with appropriate flags (-i input -o output)
5. Monitor fuzzing progress via afl-whatsup and UI stats
6. Triage crashes with `afl-tmin` minimization and CASR/GDB analysis
7. Report unique crashes with reproduction steps

## Expected Output

```
+++ Findings +++
  unique crashes: 12
  unique hangs: 3
  last crash: 00:02:15 ago
+++ Coverage +++
  map density: 4.23% / 8.41%
  paths found: 1847
  exec speed: 2145/sec
```
