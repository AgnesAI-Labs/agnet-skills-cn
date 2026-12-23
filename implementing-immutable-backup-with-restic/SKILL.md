---
name: "implementing-immutable-backup-with-restic"
name_ar: "النسخ الاحتياطي غير القابل للتغيير مع restic"
description: >-
  'Implements ransomware-resistant backups using restic with S3-compatible Object Lock (AWS S3, MinIO, Backblaze B2), automating backup creation, integrity checks via restic check --read-data, retention enforcement, and restore testing. Use when building immutable backup infrastructure, adding a WORM copy to a 3-2-1-1-0 strategy, or automating scheduled backup-verification workflows. '
author: "mahipal"
version: "1.0.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - immutable
  - backup
  - restic
examples:
  - Use implementing immutable backup with restic for this task
  - Help me apply implementing immutable backup with restic to my current project
name_zh: "Restic 不可变备份"
description_ar: "تنفيذ نسخ احتياطي مقاوم للفدية باستخدام restic مع قفل الكائنات المتوافق مع S3 (AWS S3، MinIO، Backblaze B2)، وأتمتة إنشاء النسخ الاحتياطية، وفحوص السلامة عبر restic check --read-data، وتطبيق الاحتفاظ، واختبار الاستعادة. يُستخدم عند بناء بنية نسخ احتياطي غير قابلة للتغيير، أو إضافة نسخة WORM إلى استراتيجية 3-2-1-1-0، أو أتمتة سير عمل التحقق المجدول من النسخ الاحتياطية."
description_zh: "用 restic 配合 S3 兼容的 Object Lock（AWS S3、MinIO、Backblaze B2）搭建防勒索备份，自动化创建备份、执行 restic check --read-data 完整性校验、落实保留策略并定期做恢复测试。"
examples_zh:
  - "用 restic 把服务器备份到开了 Object Lock 的 MinIO，确保勒索软件删不掉"
  - "写一个定时脚本跑 restic 备份、完整性校验和恢复测试，失败就告警"
examples_ar:
  - "استخدم النسخ الاحتياطي غير القابل للتغيير مع restic لهذه المهمة"
  - "ساعدني في تطبيق النسخ الاحتياطي غير القابل للتغيير مع restic على مشروعي الحالي"
---
# Implementing Immutable Backup with Restic

## When to Use

- Establishing ransomware-resistant backup infrastructure with cryptographic integrity verification
- Implementing 3-2-1-1-0 backup strategy where the extra 1 is an immutable copy
- Automating backup verification workflows that test restore capability on a schedule
- Protecting backup repositories from deletion or modification by compromised admin accounts
- Meeting compliance requirements for data retention with tamper-proof storage

**Do not use** as the sole backup solution without also maintaining offline/air-gapped copies. Object lock protects against logical deletion but not physical storage failure.

## Prerequisites

- restic binary installed (https://restic.readthedocs.io/)
- S3-compatible storage with Object Lock enabled (AWS S3, MinIO, Backblaze B2)
- Python 3.8+ with subprocess module
- AWS CLI or MinIO client (mc) configured for bucket access
- Sufficient storage for backup repository (typically 2-3x source data with deduplication)

## Workflow

### Step 1: Initialize Restic Repository with Encryption

Create an encrypted restic repository on S3-compatible storage with object lock enabled. Restic uses AES-256-CTR for encryption with Poly1305-AES for authentication, ensuring backup data is both confidential and tamper-evident.

### Step 2: Configure Object Lock Retention

Enable S3 Object Lock in Compliance mode on the backup bucket to prevent any principal (including root) from deleting or modifying objects during the retention period. Set retention to match your backup window requirements (typically 30-90 days).

### Step 3: Automate Backup and Verification

Schedule backup operations with post-backup integrity verification using `restic check --read-data` which downloads and verifies every data blob against its stored checksum. Log results and alert on any integrity failures.

### Step 4: Test Restore Procedures

Periodically restore random files from backup snapshots to a temporary location and compare checksums against the original to validate end-to-end backup integrity. Document restore times for RTO planning.

## Key Concepts

| Term | Definition |
|------|------------|
| **Object Lock** | S3 feature that prevents object deletion or overwrite for a specified retention period |
| **Compliance Mode** | Object Lock mode where even the root account cannot delete objects before retention expires |
| **Deduplication** | Restic stores data in content-addressable chunks, deduplicating across all snapshots |
| **3-2-1-1-0** | 3 copies, 2 media types, 1 offsite, 1 immutable, 0 errors in verification |

## Tools & Systems

- **restic**: Fast, secure, cross-platform backup tool with built-in encryption and deduplication
- **resticpy**: Python wrapper for restic CLI operations
- **AWS S3 Object Lock**: WORM storage for tamper-proof backup retention
- **MinIO**: Self-hosted S3-compatible storage with Object Lock support

## Output Format

```
BACKUP VERIFICATION REPORT
===========================
Repository: s3:s3.amazonaws.com/company-backups-immutable
Snapshots: 45
Total Size: 2.3 TiB (deduplicated from 8.7 TiB)
Last Backup: 2026-03-11T02:00:00Z
Integrity Check: PASSED (all packs verified)
Object Lock: Compliance mode, 90-day retention
Restore Test: PASSED (15 files verified)
```
