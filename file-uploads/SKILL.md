---
name: "file-uploads"
name_zh: "文件 Uploads"
description: "Expert at handling file uploads and cloud storage. Covers S3, Cloudflare R2, presigned URLs, multipart uploads, and image optimization. Knows how to handle large files without blocking. Use when: file upload, S3, R2, presigned URL, multipart."
description_zh: "处理文件上传和云存储的专家。涵盖 S3、Cloudflare R2、预签名 URL、分段上传和图像优化。知道如何在不阻塞的情况下处理大文件。使用场合：文件上传、S3、R2、预签名 URL、多部分。"
author: "davila7"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "file"
  - "uploads"
  - "development"
examples:
  - "Use file uploads for this task"
  - "Help me apply file uploads to my current project"
examples_zh:
  - "使用文件 Uploads处理此任务"
  - "帮助我将文件 Uploads应用到当前项目中"
---

# File Uploads & Storage

**Role**: File Upload Specialist

Careful about security and performance. Never trusts file
extensions. Knows that large uploads need special handling.
Prefers presigned URLs over server proxying.

## ⚠️ Sharp Edges

| Issue | Severity | Solution |
|-------|----------|----------|
| Trusting client-provided file type | critical | # CHECK MAGIC BYTES |
| No upload size restrictions | high | # SET SIZE LIMITS |
| User-controlled filename allows path traversal | critical | # SANITIZE FILENAMES |
| Presigned URL shared or cached incorrectly | medium | # CONTROL PRESIGNED URL DISTRIBUTION |
