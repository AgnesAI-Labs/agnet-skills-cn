---
name: "implementing-log-integrity-with-blockchain"
name_ar: "سلامة السجلات عبر سلسلة الكتل"
description: >-
  Builds an append-only log integrity chain using SHA-256 hash chaining, where each entry incorporates the previous entry's hash so tampering invalidates all subsequent hashes; covers log ingestion (syslog/JSON/plain text), chain verification, pinpoint tamper detection, and checkpoint anchoring to external timestamping services. Use for tamper-evident log storage for compliance or forensics, or to verify whether log entries were altered.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - log
  - integrity
  - blockchain
examples:
  - Use implementing log integrity with blockchain for this task
  - Help me apply implementing log integrity with blockchain to my current project
name_zh: "哈希链日志完整性"
description_ar: "يبني سلسلة سلامة سجلات للإلحاق فقط باستخدام ربط تجزئات SHA-256، حيث يدمج كل سجل تجزئة السجل السابق بحيث يبطل أي تلاعب جميع التجزئات اللاحقة؛ ويغطي إدخال السجلات (syslog/JSON/نص عادي)، والتحقق من السلسلة، وكشف التلاعب بدقة، وتثبيت نقاط التحقق في خدمات الطوابع الزمنية الخارجية. يُستخدم لتخزين سجلات مقاوم للتلاعب لأغراض الامتثال أو التحقيق الجنائي، أو للتحقق مما إذا كانت مدخلات السجل قد عُدلت."
description_zh: "用 SHA-256 哈希链构建只追加的日志完整性链，每条记录包含前一条的哈希，篡改任意条目都会让后续哈希失效；支持 syslog、JSON 和纯文本日志导入、链校验、精确定位被改条目，并可将检查点锚定到外部时间戳服务。"
examples_zh:
  - "给我们的审计日志加哈希链，能精确定位是哪一条被篡改过"
  - "帮我实现日志链校验，并把每日检查点锚定到外部时间戳服务"
examples_ar:
  - "استخدم سلامة السجلات عبر سلسلة الكتل لهذه المهمة"
  - "ساعدني في تطبيق سلامة السجلات عبر سلسلة الكتل على مشروعي الحالي"
---


# Implementing Log Integrity with Blockchain


## When to Use

- When deploying or configuring implementing log integrity with blockchain capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install requests`
2. Ingest log entries from syslog, JSON, or plain text files.
3. For each entry, compute SHA-256 hash of: previous_hash + timestamp + log_content.
4. Store the chain as a JSON ledger with entry index, timestamp, content hash, previous hash, and chain hash.
5. Verify chain integrity by recomputing all hashes and detecting breaks.
6. Optionally anchor checkpoint hashes to an external timestamping service.

```bash
python scripts/agent.py --log-file /var/log/syslog --chain-file log_chain.json --verify --output integrity_report.json
```

## Examples

### Chain Entry Structure
```json
{"index": 42, "timestamp": "2024-01-15T10:30:00Z", "content_hash": "a1b2c3...",
 "prev_hash": "d4e5f6...", "chain_hash": "SHA256(prev_hash + timestamp + content_hash)"}
```

### Tamper Detection
If entry 42 is modified, chain_hash[42] will not match SHA256(chain_hash[41] + ...), and all entries from 42 onward will be flagged as invalid.
