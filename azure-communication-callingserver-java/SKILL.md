---
name: azure-communication-callingserver-java
name_ar: "Azure CallingServer (Java)"
name_zh: "Azure CallingServer Java"
description_ar: "Azure Communication Services CallingServer (قديم) Java SDK. ملاحظة - هذا SDK مهجور. استخدم azure-communication-callautomation بدلًا منه للمشاريع الجديدة. استخدم هذه المهارة فقط عند صيانة كود قديم."
description: Azure Communication Services CallingServer (legacy) Java SDK. Note - This SDK is deprecated. Use azure-communication-callautomation instead for new projects. Only use this skill when maintaining legacy code.
description_zh: "Azure Communication Services CallingServer（旧版）Java SDK，已弃用：新项目请使用 azure-communication-callautomation，仅维护遗留代码时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
examples:
  - "Maintain this legacy CallingServer integration"
  - "Plan migration to Call Automation"
examples_zh:
  - "维护这段旧的 CallingServer 集成"
  - "规划一下迁移到 Call Automation"
examples_ar:
  - "صِن هذا التكامل القديم CallingServer"
  - "خطّط للترحيل إلى Call Automation"
author: Microsoft
version: 1.0.0
tags:
  - azure
  - communication
  - callingserver
  - java
  - productivity
license: MIT
---

# Azure Communication CallingServer (Java) - DEPRECATED

> **⚠️ DEPRECATED**: This SDK has been renamed to **Call Automation**. For new projects, use `azure-communication-callautomation` instead. This skill is for maintaining legacy code only.

## Migration to Call Automation

```xml
<!-- OLD (deprecated) -->
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-communication-callingserver</artifactId>
    <version>1.0.0-beta.5</version>
</dependency>

<!-- NEW (use this instead) -->
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-communication-callautomation</artifactId>
    <version>1.6.0</version>
</dependency>
```

## Class Name Changes

| CallingServer (Old) | Call Automation (New) |
|---------------------|----------------------|
| `CallingServerClient` | `CallAutomationClient` |
| `CallingServerClientBuilder` | `CallAutomationClientBuilder` |
| `CallConnection` | `CallConnection` (same) |
| `ServerCall` | Removed - use `CallConnection` |

## Legacy Client Creation

```java
// OLD WAY (deprecated)
import com.azure.communication.callingserver.CallingServerClient;
import com.azure.communication.callingserver.CallingServerClientBuilder;

CallingServerClient client = new CallingServerClientBuilder()
    .connectionString("<connection-string>")
    .buildClient();

// NEW WAY
import com.azure.communication.callautomation.CallAutomationClient;
import com.azure.communication.callautomation.CallAutomationClientBuilder;

CallAutomationClient client = new CallAutomationClientBuilder()
    .connectionString("<connection-string>")
    .buildClient();
```

## Legacy Recording

```java
// OLD WAY
StartRecordingOptions options = new StartRecordingOptions(serverCallId)
    .setRecordingStateCallbackUri(callbackUri);

StartCallRecordingResult result = client.startRecording(options);
String recordingId = result.getRecordingId();

client.pauseRecording(recordingId);
client.resumeRecording(recordingId);
client.stopRecording(recordingId);

// NEW WAY - see azure-communication-callautomation skill
```

## For New Development

**Do not use this SDK for new projects.** 

See the `azure-communication-callautomation-java` skill for:
- Making outbound calls
- Answering incoming calls
- Call recording
- DTMF recognition
- Text-to-speech / speech-to-text
- Adding/removing participants
- Call transfer

## Trigger Phrases

- "callingserver legacy", "deprecated calling SDK"
- "migrate callingserver to callautomation"
