---
name: s3-storage
name_ar: "تخزين S3"
description: >-
  Manages S3-compatible object storage (AWS S3, MinIO, Cloudflare R2,
  DigitalOcean Spaces, Backblaze B2, Wasabi, Supabase Storage). Use when the
  user wants to create buckets, upload/download files, set up lifecycle
  policies, configure CORS, manage presigned URLs, implement multipart uploads,
  set up replication, handle versioning, configure access policies, or build
  file management features on top of S3-compatible APIs. Trigger words: s3,
  minio, r2, object storage, bucket, presigned url, multipart upload, lifecycle
  policy, s3 cors, storage backend, file storage, blob storage, spaces,
  backblaze, wasabi.
author: terminal-skills
version: 1.1.0
license: Apache-2.0
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - s3
  - object-storage
  - minio
  - cloud-storage
  - storage
examples:
  - Use s3 storage for this task
  - Help me apply s3 storage to my current project
name_zh: "S3 兼容对象存储"
description_ar: "يدير تخزين الكائنات المتوافق مع S3 (AWS S3، MinIO، Cloudflare R2، DigitalOcean Spaces، Backblaze B2، Wasabi، Supabase Storage). يُستخدم عندما يريد المستخدم إنشاء حاويات، أو رفع/تنزيل ملفات، أو إعداد سياسات دورة الحياة، أو ضبط CORS، أو إدارة روابط موقعة مسبقاً، أو تنفيذ رفع متعدد الأجزاء، أو إعداد النسخ المتماثل، أو التعامل مع الإصدارات، أو ضبط سياسات الوصول، أو بناء ميزات إدارة ملفات فوق واجهات API المتوافقة مع S3. كلمات مفاتيح: s3، minio، r2، object storage، bucket، presigned url، multipart upload، lifecycle policy، s3 cors، storage backend، file storage، blob storage، spaces، backblaze، wasabi."
description_zh: >-
  管理 AWS S3、MinIO、Cloudflare R2 等 S3 兼容对象存储，涵盖存储桶、文件上传下载、预签名 URL、分片上传、生命周期策略、版本控制、CORS 和访问控制。
examples_zh:
  - "用 AWS SDK v3 实现一个用户头像上传并生成预签名 URL 的接口"
  - "给本地开发环境配置一个 MinIO 存储桶和生命周期规则"
examples_ar:
  - "استخدم تخزين S3 لهذه المهمة"
  - "ساعدني في تطبيق تخزين S3 على مشروعي الحالي"
---

# S3 Storage

## Overview

Manages S3-compatible object storage across all major providers. Covers bucket operations, file upload/download, presigned URLs, multipart uploads, lifecycle policies, versioning, access control, CORS, and event notifications. All examples use AWS SDK v3 which works with any S3-compatible endpoint.

## Instructions

### 1. Client Setup

```javascript
import { S3Client } from '@aws-sdk/client-s3';

// AWS S3
const s3 = new S3Client({ region: 'us-east-1' }); // Uses env vars or IAM role

// MinIO (self-hosted)
const s3 = new S3Client({
  region: 'us-east-1', endpoint: 'http://localhost:9000',
  credentials: { accessKeyId: process.env.MINIO_ACCESS_KEY, secretAccessKey: process.env.MINIO_SECRET_KEY },
  forcePathStyle: true,
});

// Cloudflare R2
const s3 = new S3Client({
  region: 'auto', endpoint: `https://${process.env.CF_ACCOUNT_ID}.r2.cloudflarestorage.com`,
  credentials: { accessKeyId: process.env.R2_ACCESS_KEY, secretAccessKey: process.env.R2_SECRET_KEY },
});

// Python (boto3) — works with all providers
import boto3
s3 = boto3.client('s3', endpoint_url='http://localhost:9000',
    aws_access_key_id=os.environ['ACCESS_KEY'], aws_secret_access_key=os.environ['SECRET_KEY'])
```

**Checksum default (AWS SDK for JavaScript v3):** current SDK releases compute a CRC32 checksum on every upload by default (`requestChecksumCalculation` defaults to `WHEN_SUPPORTED`). AWS S3 accepts it, but some S3-compatible services reject or mishandle it. If PutObject or multipart uploads fail on MinIO or another compatible endpoint with checksum errors, set both options to `WHEN_REQUIRED`:

```javascript
const s3 = new S3Client({
  region: 'us-east-1', endpoint: 'http://localhost:9000', forcePathStyle: true,
  requestChecksumCalculation: 'WHEN_REQUIRED',
  responseChecksumValidation: 'WHEN_REQUIRED',
  credentials: { accessKeyId: process.env.MINIO_ACCESS_KEY, secretAccessKey: process.env.MINIO_SECRET_KEY },
});
```

Cloudflare R2 takes `region: 'auto'` (the SDK requires a value; R2 ignores it) and the endpoint `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`.

### 2. File Operations

```javascript
import { PutObjectCommand, GetObjectCommand, DeleteObjectCommand, DeleteObjectsCommand, ListObjectsV2Command, CopyObjectCommand } from '@aws-sdk/client-s3';

// Upload
await s3.send(new PutObjectCommand({
  Bucket: 'my-app-uploads', Key: 'users/123/avatar.jpg',
  Body: fileBuffer, ContentType: 'image/jpeg',
  Metadata: { 'uploaded-by': 'user-123' },
}));

// Download
const { Body, ContentType } = await s3.send(new GetObjectCommand({ Bucket: 'my-app-uploads', Key: 'users/123/avatar.jpg' }));
const chunks = [];
for await (const chunk of Body) chunks.push(chunk);
const buffer = Buffer.concat(chunks);

// List with pagination
let token;
const allKeys = [];
do {
  const { Contents, NextContinuationToken, IsTruncated } = await s3.send(
    new ListObjectsV2Command({ Bucket: 'my-app-uploads', Prefix: 'users/123/', MaxKeys: 1000, ContinuationToken: token })
  );
  allKeys.push(...(Contents || []).map(o => o.Key));
  token = IsTruncated ? NextContinuationToken : undefined;
} while (token);

// Delete (single and bulk)
await s3.send(new DeleteObjectCommand({ Bucket: 'my-app-uploads', Key: 'old-file.txt' }));
await s3.send(new DeleteObjectsCommand({
  Bucket: 'my-app-uploads', Delete: { Objects: keys.map(Key => ({ Key })), Quiet: true },
}));

// Copy (move = copy + delete)
await s3.send(new CopyObjectCommand({ Bucket: 'my-app-uploads', CopySource: 'my-app-uploads/old/path.jpg', Key: 'new/path.jpg' }));
```

### 3. Presigned URLs

```javascript
import { PutObjectCommand, GetObjectCommand } from '@aws-sdk/client-s3';
import { getSignedUrl } from '@aws-sdk/s3-request-presigner';

// Upload URL (client uploads directly to S3)
const uploadUrl = await getSignedUrl(s3, new PutObjectCommand({
  Bucket: 'my-app-uploads', Key: `uploads/${userId}/${filename}`, ContentType: contentType,
}), { expiresIn: 3600 });

// Download URL
const downloadUrl = await getSignedUrl(s3, new GetObjectCommand({
  Bucket: 'my-app-uploads', Key: 'reports/q4-2024.pdf',
}), { expiresIn: 900 });
```

The signed `ContentType` is part of the signature: the browser's PUT must send the same `Content-Type` header, or S3 returns `SignatureDoesNotMatch`.

### 4. Multipart Upload (large files)

```javascript
import { Upload } from '@aws-sdk/lib-storage';

const upload = new Upload({
  client: s3,
  params: { Bucket: 'my-app-uploads', Key: 'large-file.zip', Body: stream },
  partSize: 10 * 1024 * 1024, // must be at least 5 MB
  queueSize: 4,               // parts uploaded in parallel (default 4)
  leavePartsOnError: false,   // false: abort the multipart upload if a part fails
});
upload.on('httpUploadProgress', (p) => console.log(`${p.loaded}/${p.total}`));
await upload.done();
```

`Upload` splits the stream into parts and completes the multipart upload for you. Set `leavePartsOnError: true` only if you plan to clean up orphaned parts yourself.

### 5. Lifecycle Policies

```javascript
import { PutBucketLifecycleConfigurationCommand } from '@aws-sdk/client-s3';

await s3.send(new PutBucketLifecycleConfigurationCommand({
  Bucket: 'my-app-uploads',
  LifecycleConfiguration: {
    Rules: [
      { ID: 'delete-temp-after-1-day', Prefix: 'tmp/', Status: 'Enabled', Expiration: { Days: 1 } },
      { ID: 'archive-old-logs', Prefix: 'logs/', Status: 'Enabled',
        Transitions: [{ Days: 30, StorageClass: 'STANDARD_IA' }, { Days: 90, StorageClass: 'GLACIER' }],
        Expiration: { Days: 365 } },
      { ID: 'cleanup-incomplete-uploads', Prefix: '', Status: 'Enabled',
        AbortIncompleteMultipartUpload: { DaysAfterInitiation: 7 } },
    ],
  },
}));
```

### 6. Versioning and CORS

```javascript
import { PutBucketVersioningCommand, PutBucketCorsCommand } from '@aws-sdk/client-s3';

// Enable versioning
await s3.send(new PutBucketVersioningCommand({
  Bucket: 'my-app-uploads', VersioningConfiguration: { Status: 'Enabled' },
}));

// CORS (required for browser uploads)
await s3.send(new PutBucketCorsCommand({
  Bucket: 'my-app-uploads',
  CORSConfiguration: {
    CORSRules: [{
      AllowedHeaders: ['*'],
      AllowedMethods: ['GET', 'PUT', 'POST', 'HEAD'],
      AllowedOrigins: ['https://myapp.com', 'http://localhost:3000'],
      ExposeHeaders: ['ETag'],
      MaxAgeSeconds: 3600,
    }],
  },
}));
```

## Examples

### Example 1: User Avatar Upload System

**Input:** "Build a secure avatar upload system. Users get a presigned URL from our API, upload directly to S3, then we resize to 3 sizes and serve through CloudFront."

**Output:** API endpoint generating presigned PUT URLs with content-type validation (images only), CORS config for browser uploads, S3 event notification triggering a Lambda for resizing (64x64, 256x256, 512x512), CloudFront distribution pointing to processed images, lifecycle rule deleting originals after processing.

### Example 2: Self-Hosted MinIO for Development

**Input:** "Set up MinIO as a local S3 replacement. Docker Compose setup, create same buckets and policies as production, write a helper module that switches between MinIO and real S3 via env var."

**Output:** Docker Compose with MinIO + health check, init script creating buckets and policies, storage module with `createStorageClient()` that configures for MinIO or AWS based on `STORAGE_PROVIDER`, wrapper functions for common operations with consistent error handling, integration tests running against local MinIO.

## Guidelines

- Always use `forcePathStyle: true` for MinIO and self-hosted S3-compatible stores
- Use presigned URLs for client-side uploads — never proxy large files through your API
- Set lifecycle rules on every bucket — at minimum, abort incomplete multipart uploads after 7 days
- Block public access by default, whitelist only when necessary
- Use object key prefixes for logical organization (`users/{id}/`, `uploads/{date}/`)
- Never put user input directly in object keys — sanitize filenames
- Set `ContentType` explicitly — S3 defaults to `application/octet-stream`
- Use `ContentDisposition: 'attachment; filename="name.pdf"'` for downloadable files
- Always handle `NoSuchKey` errors gracefully on downloads
- Use bucket versioning for critical data, not ephemeral files
- Test against the real endpoint before relying on a compatible service: operations such as checksums, lifecycle and CORS can differ from AWS
- MinIO is S3-compatible — use it for local development and testing, not as an assumed drop-in for every feature
