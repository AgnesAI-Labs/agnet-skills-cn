---
name: "push-notification-tester"
name_ar: "اختبار إشعارات الدفع"
description: >-
  Test VoIP push notifications for Telnyx WebRTC iOS (APNs) and Android (FCM) apps. Use when debugging push notification delivery, validating certificate/credential setup, or testing that a device receives VoIP pushes correctly.
author: "telnyx"
version: "1.0.0"
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - push
  - notification
  - tester
examples:
  - Use push notification tester for this task
  - Help me apply push notification tester to my current project
name_zh: "Telnyx WebRTC 推送测试"
description_ar: "اختبر إشعارات الدفع عبر VoIP لتطبيقات Telnyx WebRTC على iOS (APNs) وAndroid (FCM). استخدمه عند تنقيح وصول إشعارات الدفع، أو التحقق من إعداد الشهادة/بيانات الاعتماد، أو اختبار استقبال الجهاز لإشعارات VoIP بشكل صحيح."
description_zh: "向 iOS（APNs）和 Android（FCM）设备发送测试 VoIP 推送通知，用于调试 Telnyx WebRTC 应用的推送投递、验证证书或 Firebase 凭据配置，以及确认设备能否正确收到 VoIP 推送。"
examples_zh:
  - "用测试脚本给这台 iPhone 发一条 APNs VoIP 推送，验证证书配置是否正确"
  - "Android 设备收不到 Telnyx 来电推送，用 FCM 脚本测一下投递"
examples_ar:
  - "استخدم اختبار إشعارات الدفع لهذه المهمة"
  - "ساعدني في تطبيق اختبار إشعارات الدفع على مشروعي الحالي"
---

# Push Notification Tester

Send test VoIP push notifications to iOS (APNs) and Android (FCM) devices.

## iOS (APNs)

```bash
node {baseDir}/scripts/send-ios-push.js \
  --token=<device_token> \
  --bundle-id=<bundle_id> \
  --cert=<path/to/cert.pem> \
  --key=<path/to/key.pem> \
  [--env=sandbox|production] \
  [--caller-name="Test Caller"] \
  [--caller-number="+1234567890"]
```

### Required args
- `--token` — 64-char hex APNs device token
- `--bundle-id` — App bundle ID (e.g. `com.telnyx.webrtc`)
- `--cert` — Path to certificate PEM file
- `--key` — Path to private key PEM file

### Optional args
- `--env` — `sandbox` (default) or `production`
- `--caller-name` — Display name (default: "Test Caller")
- `--caller-number` — Phone number (default: "+1234567890")

## Android (FCM)

```bash
node {baseDir}/scripts/send-android-push.js \
  --token=<fcm_token> \
  --project-id=<firebase_project_id> \
  --service-account=<path/to/service-account.json> \
  [--caller-name="Test Caller"] \
  [--caller-number="+1234567890"]
```

### Required args
- `--token` — FCM device token
- `--project-id` — Firebase project ID
- `--service-account` — Path to service account JSON file

### Optional args
- `--caller-name` — Display name (default: "Test Caller")
- `--caller-number` — Phone number (default: "+1234567890")

## Output

Both scripts output JSON to stdout:
```json
{"success": true, "message": "Push notification sent successfully", "details": {...}}
```
```json
{"success": false, "error": "Description of what went wrong"}
```

Exit code 0 on success, 1 on failure.

## Dependencies

Run `npm install` in the `scripts/` directory, or the scripts will auto-install on first run.

- `@parse/node-apn` — APNs client for iOS
- `google-auth-library` — Google OAuth for FCM
- `axios` — HTTP client for FCM API
